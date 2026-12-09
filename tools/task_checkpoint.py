#!/usr/bin/env python3
"""Shared TASK/RESULT checkpoint and explicit Main-only revision writer, promoted from the accepted A-11 recipe.

Uses the fixed checker/owners beside this file, never executes project Markdown.
Matching bytes/binding is not a grant, semantic review, host state or user acceptance.
Checkpoint reads named local files only. Cooperative point-in-time checks retain TOCTOU limits.
"""
import hashlib
import importlib
import importlib.util
import json
import os
import posixpath
import sys
from pathlib import Path

def sha(data):
    return 'sha256:' + hashlib.sha256(data).hexdigest()


def read_file(project, rel):
    """(bytes, None) hoặc (None, lý do). Đọc một lần; thiếu, đi qua liên kết hay lỗi đọc không bao giờ được coi là 'không đổi'."""
    import office
    return office.read_rel(project, rel, limit=2 * 1024 * 1024)


def file_digest(project, rel, limit=None):
    """(digest, bytes read, error) for a named binary input, in bounded chunks.

    Uses the same path/link boundary as read_file; limit optionally bounds a
    caller's aggregate I/O budget. This does not parse records or load candidates.
    """
    import publish_new
    import transaction
    if publish_new.path_form_problem(rel):
        return None, 0, 'PATH_UNSUPPORTED_FORM'
    path = os.path.join(project, *rel.split('/'))
    count, digest = 0, hashlib.sha256()
    try:
        if not transaction.link_free(path, project) or os.path.islink(path) or not os.path.isfile(path):
            return None, 0, 'MISSING_OR_NOT_REGULAR'
        with open(path, 'rb') as fh:
            while True:
                chunk = fh.read(65536 if limit is None else min(65536, limit - count + 1))
                if not chunk:
                    break
                count += len(chunk)
                if limit is not None and count > limit:
                    return None, count, 'TOO_LARGE'
                digest.update(chunk)
    except OSError:
        return None, count, 'UNREADABLE'
    return 'sha256:' + digest.hexdigest(), count, None


def load_v3(law=None):
    """Nạp package v3 từ cây LAW cố định `law` (có .cvf và tools). Không import gì từ data root hay tests."""
    trusted = Path(__file__).resolve().parents[1]
    law = trusted if law is None else Path(law).resolve()
    if law != trusted:
        raise RuntimeError("checker code must come from the fixed LAW tree")
    spec = importlib.util.spec_from_file_location('law_cvf_entry_v3', str(law / '.cvf' / 'checks' / 'control_check_v3.py'))
    entry = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(entry)
    entry._load_package()
    name = entry.PACKAGE_NAME
    mod = lambda leaf: importlib.import_module(name + '.' + leaf)
    tools_dir = str(law / 'tools')
    sys.path[:] = [tools_dir] + [p for p in sys.path if p != tools_dir]
    library = importlib.import_module('library')
    office = importlib.import_module('office')
    for owner in (library, importlib.import_module('transaction'), importlib.import_module('publish_new'), office):
        if Path(owner.__file__).resolve().parent != law / 'tools':
            raise RuntimeError('owner không nạp từ cây LAW cố định')
    owners = mod('loader').load_owners()
    return {'pkg': importlib.import_module(name), 'loader': mod('loader'), 'refs': mod('refs'), 'binding': mod('binding'),
            'canon': mod('canon'), 'owners': owners, 'library': library, 'office': office,
            'policy_ctx': mod('binding').make_policy_context(owners.policy_bytes)}


def binding_stub(v3, task):
    """Main tính khi giao việc; vai nhận chép nguyên văn vào RESULT.binding rồi thêm `outputs`."""
    d = v3['canon'].binding_digests(task, v3['owners'].policy)
    pkg = v3['pkg']
    return {'bind_version': pkg.BIND_VERSION, 'evaluation_basis': pkg.EVALUATION_BASIS, 'task_id': task['task_id'],
            'task_revision': task['task_revision'], 'intent_digest': d['intent_digest'],
            'accepted_task_digest': d['accepted_task_digest'], 'context_digest': d['context_digest'],
            'policy_version': pkg.POLICY_VERSION, 'policy_digest': d['policy_digest'],
            'inputs': json.loads(json.dumps(task['inputs']))}


def read_record(v3, project, rel, want, reader=None):
    """(record, digest bytes thô, None) hoặc (None, None, lý do): strict parse, literal, schema và miền canonical của owner."""
    data, why = (reader or read_file)(project, rel)
    if data is None:
        return None, None, 'RECORD_%s %s' % (want.upper(), why)
    bundle, out = v3['loader'].inspect_structure(data, v3['owners'])
    if bundle is None or bundle.get('record_type') != want:
        return None, None, 'RECORD_REJECTED %s %s' % (want, ','.join(sorted(out.reasons)) or 'WRONG_TYPE')
    return bundle, sha(data), None


def _slot_paths(task):
    effects = task['effects']
    for action in effects['actions']:
        yield action['targets']
    yield effects.get('expected_outputs', [])


def _assignment_revision(old, proposed, parent):
    """Construct the only allowed delta from the old record, then compare the entire record."""
    import copy
    import publish_new
    revised = copy.deepcopy(old)
    revised['task_revision'] += 1
    prefix = parent + '/assignments/'
    slots = set()
    for paths, replacements in zip(_slot_paths(revised), _slot_paths(proposed)):
        for i, (before, after) in enumerate(zip(paths, replacements)):
            if any(publish_new.path_form_problem(p) or not p.startswith(prefix) for p in (before, after)):
                return False
            source, sep, tail = before[len(prefix):].partition('/')
            dest, sep2, new_tail = after[len(prefix):].partition('/')
            if not sep or not sep2 or tail != new_tail:
                return False
            slots.add((source, dest))
            paths[i] = after
    return len(slots) == 1 and json.dumps(revised, sort_keys=True) == json.dumps(proposed, sort_keys=True)

def _previous_result(task_rel, task):
    parent = task_rel.rsplit('/', 1)[0]
    prefix = parent + '/assignments/'
    first_target = next(path for paths in _slot_paths(task) for path in paths)
    slot = first_target[len(prefix):].split('/')[0]
    return prefix + slot + '/RESULT.json'

def verify_task_revision(v3, project, op, backup):
    """Read back the validated delta and check the previous slot while backup still exists."""
    import transaction
    task_rel = op['path']
    backup_rel = os.path.relpath(backup, project).replace(os.sep, '/')
    old, old_digest, why = read_record(v3, project, backup_rel, 'task')
    if why or old_digest != 'sha256:' + op['before']:
        return 'TASK_BACKUP_MISMATCH'
    now, digest, why = read_record(v3, project, task_rel, 'task')
    parent = task_rel.rsplit('/', 1)[0]
    if why or digest != 'sha256:' + op['after'] or not _assignment_revision(old, now, parent):
        return 'TASK_READBACK_MISMATCH'
    result_rel = _previous_result(task_rel, old)
    result_path = os.path.join(project, *result_rel.split('/'))
    if not transaction.link_free(result_path, project):
        return 'RESULT_PATH_LINKED'
    try:
        os.lstat(result_path)
    except FileNotFoundError:
        return None
    result, _, why = read_record(v3, project, result_rel, 'result')
    if why or result['binding']['task_revision'] == now['task_revision']:
        return why or 'OLD_RESULT_NOT_PROVEN_STALE'
    return None


def task_revision_update(v3, project, task_rel, new_task, *, expected_before, old_result_rel=None, reason=None):
    """Revise the bound working TASK on local Windows NTFS. Caller checks the grant before calling."""
    import publish_new as pn
    import transaction
    out = {'voided': False, 'problems': [], 'host_stop': 'UNCONFIRMED'}

    def refuse(problem):
        out['problems'].append(problem)
        return out

    if pn.path_form_problem(task_rel):
        return refuse('TASK_PATH_UNSUPPORTED')
    parts = task_rel.split('/')
    if len(parts) != 4 or parts[0] != 'working' or parts[-1] != 'TASK.json':
        return refuse('TASK_PATH_UNSUPPORTED')
    project = os.path.abspath(project)
    if os.name != 'nt' or pn._root_problem(project) or not pn.volume_supported(project)[0]:
        return refuse('PROJECT_UNSUPPORTED')
    if reason is not None and (not isinstance(reason, str) or not reason.strip() or len(reason) > 1024):
        return refuse('REASON_INVALID')
    with transaction.Pins() as pins:
        held = pn._PinSet(pins)
        for chain in (parts[:-1], pn.RUNTIME_PARENTS):
            if pn._walk(project, chain, held, [], 'task_revision_update', False, required=len(chain)):
                return refuse('PARENT_UNSAFE_OR_MISSING')
        old, before, why = read_record(v3, project, task_rel, 'task')
        if why:
            return refuse(why)
        if [old['work_id'], old['task_id']] != parts[1:3] or before != expected_before:
            return refuse('EXPECTED_TASK_MISMATCH')
        try:
            payload = json.dumps(new_task, ensure_ascii=False, indent=2, allow_nan=False).encode('utf-8')
            if len(payload) > 2 * 1024 * 1024:
                return refuse('NEW_TASK_REJECTED')
            proposed, _ = v3['loader'].inspect_structure(payload, v3['owners'])
        except (ValueError, TypeError, UnicodeError):
            proposed = None
        if proposed is None or proposed.get('record_type') != 'task':
            return refuse('NEW_TASK_REJECTED')
        if proposed['task_revision'] != old['task_revision'] + 1:
            return refuse('REVISION_NOT_RAISED')
        parent = '/'.join(parts[:-1])
        if not _assignment_revision(old, proposed, parent):
            return refuse('TASK_SCOPE_CHANGED')
        result_rel = _previous_result(task_rel, old)
        if old_result_rel is not None and old_result_rel != result_rel:
            return refuse('RESULT_PATH_MISMATCH')
        # The future assignment must not point outside the task through an existing junction.
        for record in (old, proposed):
            for paths in _slot_paths(record):
                for rel in paths:
                    if not transaction.link_free(os.path.join(project, *rel.split('/')), project):
                        return refuse('ASSIGNMENT_PATH_LINKED')
        tx = transaction.Transaction(project, transaction.TASK_REVISION, prune=False)
        try:
            if transaction.incomplete(project, strict=True):
                return refuse('TRANSACTION_UNFINISHED')
            if reason is not None:
                tx.journal['reason'] = reason
            tx.add(task_rel, payload, expected_before=before[7:])
            tx.run()
            why = transaction.confirm_task_revision(project, tx.txid, tx.journal, v3)
        except (OSError, ValueError, TypeError, AttributeError, transaction.TransactionError):
            out['txid'] = tx.txid
            return refuse('TASK_WRITE_FAILED')
        finally:
            tx.close()
        if why:
            out['txid'] = tx.txid
            return refuse(why)
        out['voided'] = True
        return out


def checkpoint(v3, project, task_rel, result_rel, staged=None, reader=None, digest_reader=None):
    """Danh sách `problems` rỗng nghĩa là các quan hệ ĐÃ KIỂM khớp; không phải PASS, quyền hay nghiệm thu của người dùng."""
    # A custom byte reader remains authoritative unless its caller explicitly
    # supplies an input digest reader with the same scope/snapshot contract.
    if reader is None and digest_reader is None:
        digest_reader = file_digest
    reader = reader or read_file
    problems, cp = [], {'problems': [], 'candidate': None, 'ledger_snapshot': None}
    cp['problems'] = problems
    task, task_raw, why_t = read_record(v3, project, task_rel, 'task', reader)
    result, result_raw, why_r = read_record(v3, project, result_rel, 'result', reader)
    problems.extend(w for w in (why_t, why_r) if w)
    if problems:
        return cp
    cp.update(task=task, result=result, raw={'task': task_raw, 'result': result_raw})
    # 0. marker OFFICE-METHOD: hoặc context roles/office/: kiểm cả hai phía (TASK không có cả hai là legacy, không kiểm gì thêm)
    problems.extend(v3['office'].guard_task(task, lambda rel: reader(project, rel)))
    # 1. binding RESULT <-> TASK hiện hành
    index = v3['refs'].build_index([task, result])
    report = v3['binding'].compare_binding(index, 1, v3['policy_ctx'])
    states = {r.name: r.state for r in report.relations}
    if not report.applicable:
        problems.append('BINDING_NOT_APPLICABLE')
    problems.extend('BINDING %s=%s' % (n, s) for n, s in states.items() if s not in ('MATCH', 'NOT_BOUND', 'NOT_APPLICABLE'))
    if states.get('B-OUT-RESULT') != 'MATCH':
        problems.append('BINDING B-OUT-RESULT=%s' % states.get('B-OUT-RESULT'))
    # 2. bytes hiện tại của input và context_refs đúng digest đã bound
    for obj in task['inputs'] + task.get('context_refs', []):
        if digest_reader is None:
            data, why = reader(project, obj['path'])
            digest = sha(data) if data is not None else None
        else:
            digest, _, why = digest_reader(project, obj['path'])
        if digest is None:
            problems.append('INPUT %s %s' % (obj['path'], why))
        elif digest != obj['digest']:
            problems.append('INPUT_CHANGED %s' % obj['path'])
    # 3. metadata sổ cho input có source_id
    library, wanted = v3['library'], [o for o in task['inputs'] + task.get('context_refs', []) if 'source_id' in o]
    if wanted:
        import transaction
        ledger_path = os.path.join(project, 'references', '_INDEX.xlsx')
        if not transaction.link_free(ledger_path, project) or os.path.islink(ledger_path):
            book = {'ok': False, 'kind': 'unsafe_path'}
        else:
            ledger, why = reader(project, 'references/_INDEX.xlsx')
            book = library.parse_book(ledger) if ledger is not None else {'ok': False, 'kind': why}
        if not book['ok']:
            problems.append('LEDGER_UNREADABLE %s' % book['kind'])
        else:
            cp['ledger_snapshot'] = book['snapshot']
            counts = library.id_counts(book['data'])
            records = [library.record(r, counts) for r in book['data']]
            for obj in wanted:
                hits = [x for x in records if x['id'] == obj['source_id']]
                if len(hits) != 1:
                    problems.append('LEDGER_ID_COUNT %s=%d' % (obj['source_id'], len(hits)))
                elif hits[0]['identity'] != 'ok' or str(hits[0]['revision']) != obj.get('revision') or hits[0]['file'] != obj['path']:
                    problems.append('LEDGER_METADATA_CHANGED %s' % obj['source_id'])
    # 4. candidate: đọc một lần, so SHA đầy đủ với RESULT.artifacts; staged phải là chính bytes đó
    slot, arts = posixpath.dirname(result_rel), result['artifacts']
    targets = [t for a in task['effects']['actions'] for t in a['targets']] + [a['path'] for a in arts]
    import publish_new  # owner cú pháp đường dẫn đã có, không tự chuẩn hóa alias
    if any(publish_new.path_form_problem(t) for t in targets):
        problems.append('TARGET_UNSUPPORTED_FORM')
    if any(not t.startswith(slot + '/') for t in targets):
        problems.append('TARGET_OUTSIDE_SLOT')
    if len(arts) != 1:
        problems.append('ARTIFACTS_COUNT')  # ví dụ này nhận đúng một candidate; nhiều candidate thì lặp theo từng artifact
    else:
        data, why = reader(project, arts[0]['path'])
        if data is None:
            problems.append('CANDIDATE %s' % why)
        elif sha(data) != arts[0]['digest']:
            problems.append('CANDIDATE_CHANGED')
        else:
            cp['candidate'] = data
        if staged is not None and (cp['candidate'] is None or sha(bytes(staged)) != arts[0]['digest']):
            problems.append('STAGED_NOT_CANDIDATE')
    return cp


