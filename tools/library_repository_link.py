"""Retarget existing catalog rows to accepted copies with exactly the same bytes."""

import argparse
import json

import library
import library_repository
import library_sync


def _requests(mappings):
    pairs = {}
    for mapping in mappings:
        source_id, sep, locator = mapping.partition('=')
        if not sep or not source_id.strip() or not library_repository.parse(locator):
            raise library_sync.SyncError('Use SOURCE_ID=kho://NAME/DOC_ID/KIND/SHA256')
        source_id = source_id.strip()
        if source_id in pairs or locator in pairs.values():
            raise library_sync.SyncError('Duplicate project source ID or repository reference in the batch')
        pairs[source_id] = locator
    if not pairs:
        raise library_sync.SyncError('At least one source mapping is required')
    return pairs


def _items(root, ws, cols, pairs):
    by_path = {}
    for row in range(library.HEADER_ROW + 1, ws.max_row + 1):
        path = library.norm_path(ws.cell(row, cols['file']).value)
        if path:
            if path in by_path:
                raise library_sync.SyncError('Duplicate source path: ' + path)
            by_path[path] = row
    for source_id, new in sorted(pairs.items()):
        row = library_sync.catalog_row(ws, cols, source_id)
        old = library.norm_path(ws.cell(row, cols['file']).value)
        revision = library.revision_of(ws.cell(row, cols['LAW revision']).value)
        sha = str(ws.cell(row, cols['LAW SHA-256']).value or '').strip().lower()
        if (not isinstance(revision, int) or revision < 1 or library_repository.parse(new)[3] != sha):
            raise library_sync.SyncError('Repository reference must match an existing project revision and SHA: ' + source_id)
        if new in by_path and by_path[new] != row:
            raise library_sync.SyncError('Repository reference already belongs to a different row: ' + new)
        if old != new:
            if not old or library_repository.is_reference(old):
                raise library_sync.SyncError('An existing local source is required: ' + source_id)
            full, why = library.locate_source(root, old)
            actual = None if why else library_sync.digest(full)
            if why or actual != sha:
                raise library_sync.SyncError('Local file no longer matches the project revision: %s [expected SHA-256 %s; actual %s]'
                                             % (source_id, sha, actual or 'unread:%s' % why))
        _, why = library_repository.locate(root, new)
        if why:
            raise library_sync.SyncError('Repository source unverified (%s): %s' % (library_repository.explain(why), new))
        yield {'id': source_id, 'row': row, 'from': old, 'to': new, 'revision': revision, 'changed': old != new}


def plan(root, mappings, *, build=True):
    pairs = _requests(mappings)
    original, snapshot, wb = library_sync.open_index(root)
    try:
        library_sync.history_state(wb['LAW history'] if 'LAW history' in wb.sheetnames else None)
        library_sync.check_registry(wb)
        if library.CONTENT_SHEET in wb.sheetnames:
            library.parse_content(wb[library.CONTENT_SHEET])
        ws = wb[library.SHEET]
        old_columns = ws.max_column
        cols = library_sync.columns(ws)
        items = list(_items(root, ws, cols, pairs))
        token = library_sync.plan_token('repository-link', pairs, snapshot, items)
        result = {'snapshot': snapshot, 'plan_token': token, 'items': items, 'bytes': None, 'notices': []}
        if not build or not any(item['changed'] for item in items):
            return result
        prior = cols.get('prior_local')
        if prior is None:
            prior = ws.max_column + 1
            ws.cell(library.HEADER_ROW, prior, library.KEYS['prior_local'])
        allowed = set()
        for item in items:
            if item['changed']:
                row = item['row']
                library_sync.put(ws, row, prior, item['from'])
                library_sync.put(ws, row, cols['file'], item['to'])
                allowed.update(((row, prior), (row, cols['file'])))
        staged = library_sync.save_workbook(wb)
        library_sync.verify_staged(library.need_openpyxl(), original, staged, lambda name, key: name == library.SHEET
                                   and (key in allowed or (key[0] == library.HEADER_ROW and key[1] > old_columns)))
        return dict(result, bytes=staged, notices=library_sync.lossy_notices(original))
    finally:
        wb.close()


def apply(root, mappings, token):
    token = library_sync.check_plan_token(token)

    def check(result):
        if token != result['plan_token']:
            raise library_sync.SyncError('Repository link plan changed; preview again')

    def recheck(result):
        check(plan(root, mappings, build=False))

    return library_sync.locked_commit(root, lambda: plan(root, mappings), check=check, recheck=recheck,
                                      operation='library-sync')


def command(root, arguments, cli_library=library):
    cli = argparse.ArgumentParser(prog='library.py repository-link')
    cli.add_argument('mapping', metavar='SOURCE_ID=kho://NAME/DOC_ID/KIND/SHA256', nargs='+')
    cli.add_argument('--apply', action='store_true')
    cli.add_argument('--expect-plan')
    req = cli.parse_args(arguments)
    if req.apply != bool(req.expect_plan):
        cli.error('--apply and --expect-plan TOKEN must be provided together')
    try:
        result = apply(root, req.mapping, req.expect_plan) if req.apply else plan(root, req.mapping)
    except (library_sync.SyncError, library.ContentError, OSError) as exc:
        cli_library.stop(str(exc))
    out = {key: result[key] for key in ('plan_token', 'snapshot', 'items', 'notices')}
    out['applied'] = req.apply and result['bytes'] is not None
    cli_library.set_result('success' if req.apply else 'preview', 0, 'Repository link plan', changes=out['applied'],
                           planned=sum(item['changed'] for item in out['items']), plan_token=out['plan_token'], rows=out['items'])
    print(json.dumps(out, ensure_ascii=False))
    return 0
