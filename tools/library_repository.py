from contextlib import closing
import hashlib
import os
from pathlib import Path
import re
import sqlite3
import stat


PREFIX = 'kho://'
NAME = r'[a-z][a-z0-9-]{0,62}'
KIND = r'(?:pdf|ocr)(?:_[a-z0-9]+)*|docx'
LOCATOR = re.compile(rf'{PREFIX}({NAME})/([1-9][0-9]{{0,18}})/({KIND})/([0-9a-f]{{64}})')
DECLARATION = re.compile(r'^\s*(?:[-*]\s*)?(?:\*\*)?(?:Kho nguồn dùng chung|Shared source repository|Shared source store)(?:\*\*)?\s*:\s*(?:\*\*)?\s*(.*?)\s*$')
DB_NAME = 'ttport_legal.sqlite'


def is_reference(value):
    return value.lower().startswith(PREFIX)


def parse(locator):
    match = LOCATOR.fullmatch(locator)
    if match and int(match[2]) <= 2**63 - 1:
        return match[1], int(match[2]), match[3], match[4]
    return None


class Unavailable(Exception):
    pass


class Reason(str):
    """Reason code (still a plain str for callers) that may carry evidence."""

    def __new__(cls, code, **detail):
        obj = super().__new__(cls, code)
        obj.detail = detail
        return obj


def detail_of(why):
    return dict(getattr(why, 'detail', None) or {})


def explain(why):
    """Code plus expected/actual hashes or sizes when the reason carries them."""
    info = detail_of(why)
    if info.get('expected_sha256') and info.get('actual_sha256'):
        return '%s [expected SHA-256 %s; actual %s]' % (why, info['expected_sha256'], info['actual_sha256'])
    if info.get('expected_sha256') and 'catalog_sha256' in info:
        return '%s [expected SHA-256 %s; catalog %s]' % (why, info['expected_sha256'], info['catalog_sha256'] or 'missing')
    if 'expected_sha256' in info and info.get('reference_sha256'):
        return '%s [expected SHA-256 %s; reference %s]' % (why, info['expected_sha256'] or 'missing', info['reference_sha256'])
    if 'recorded_size' in info and 'actual_size' in info:
        return '%s [recorded size %s; actual %s]' % (why, info['recorded_size'], info['actual_size'])
    return str(why)


def _plain(path, directory):
    """Reject symlinks, junctions and other reparse points before opening."""
    info = path.lstat()
    if (stat.S_ISLNK(info.st_mode) or getattr(info, 'st_file_attributes', 0) & 0x400
            or not (stat.S_ISDIR(info.st_mode) if directory else stat.S_ISREG(info.st_mode))):
        raise Unavailable('repository_unsafe_path')
    return info


def _bound(path, directory=False):
    for parent in reversed(path.parents):
        _plain(parent, True)
    return _plain(path, directory)


def _marker(info):
    return info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns


def _root(project, name):
    config = Path(project).absolute() / 'PROJECT.md'
    try:
        _bound(config)
        text = config.read_text(encoding='utf-8-sig')
    except FileNotFoundError as exc:
        raise Unavailable('repository_not_declared') from exc
    # PROJECT.md is operator-controlled; no discovery and no fallback directories.
    found = []
    for line in text.splitlines():
        field = DECLARATION.fullmatch(line)
        if not field:
            continue
        setting = re.fullmatch(rf'({NAME})(?:\s*=\s*|\s+(?:tại|at)\s+)(.+)', field[1].strip())
        if setting and setting[1] == name:
            found.append(setting[2].strip())
    if not found:
        raise Unavailable('repository_not_declared')
    if len(found) != 1:
        raise Unavailable('repository_ambiguous')
    raw = found[0]
    if raw[:1] in ('"', '`'):
        quoted = re.fullmatch(r'(["\x60])([^"\x60]+)\1(?:\s+(.*))?', raw)
        if not quoted:
            raise Unavailable('repository_bad_declaration')
        path_str = quoted[2].strip()
        trailing = (quoted[3] or '').strip()
        if trailing and not re.fullmatch(r'\((?:chỉ đọc|chi doc|read[- ]only)\)', trailing, re.IGNORECASE):
            raise Unavailable('repository_bad_declaration')
    else:
        if any(ch in raw for ch in ('"', '`', '<', '>')):
            raise Unavailable('repository_bad_declaration')
        path_str = re.sub(r'\s+\((?:chỉ đọc|chi doc|read[- ]only)\)\s*$', '', raw, flags=re.IGNORECASE).strip()
        if re.search(r'\s+\([^)]*\)\s*$', path_str) and not os.path.lexists(path_str):
            raise Unavailable('repository_bad_declaration')
    root = Path(path_str)
    if not path_str or not root.is_absolute() or '..' in root.parts:
        raise Unavailable('repository_bad_declaration')
    _bound(root, True)
    return root


def _row(repo, doc_id, kind):
    db = repo / DB_NAME
    before = _marker(_bound(db))
    sidecars = [repo / (DB_NAME + suffix) for suffix in ('-wal', '-journal', '-shm')]

    def settled():
        return not any(os.path.lexists(path) for path in sidecars)

    # A published snapshot is standalone. immutable prevents creation of SQLite
    # sidecars on the external volume even when it uses WAL mode.
    if not settled():
        raise Unavailable('repository_unsettled')
    with closing(sqlite3.connect(db.as_uri() + '?mode=ro&immutable=1', uri=True)) as conn:
        conn.execute('PRAGMA trusted_schema=OFF')
        if conn.execute("SELECT type FROM sqlite_master WHERE name='files'").fetchone() != ('table',):
            raise Unavailable('repository_catalog_invalid')
        rows = conn.execute('SELECT rel_path, size, sha256, verdict FROM files WHERE doc_id=? AND kind=? LIMIT 2',
                            (doc_id, kind)).fetchall()
    if not settled() or before != _marker(_bound(db)):
        raise Unavailable('repository_unsettled')
    if len(rows) != 1:
        raise Unavailable('repository_version_missing' if not rows else 'repository_version_ambiguous')
    return rows[0]


def locate(project, locator):
    """Resolve exactly one pinned, accepted repository version and rehash its bytes."""
    ref = parse(locator)
    if ref is None:
        return None, 'repository_bad_reference'
    name, doc_id, kind, sha = ref
    try:
        repo = _root(project, name)
        rel, size, recorded, verdict = _row(repo, doc_id, kind)
        recorded_sha = recorded.strip().lower() if isinstance(recorded, str) else ''
        if recorded_sha != sha:
            return None, Reason('repository_revision_changed', expected_sha256=sha,
                                catalog_sha256=recorded_sha or ('' if recorded is None else str(recorded)))
        if verdict != 'dat':
            return None, 'repository_version_unaccepted'
        # Only catalogue entries under goc/, never a relative or absolute escape.
        if not isinstance(rel, str):
            return None, 'repository_unsafe_path'
        parts = rel.split('/')
        allowed_ext = ('.docx',) if kind == 'docx' else ('.pdf',)
        if (len(parts) < 2 or parts[0] != 'goc' or any(not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]*', p)
                or p.endswith('.') for p in parts) or Path(parts[-1]).suffix.lower() not in allowed_ext):
            return None, 'repository_unsafe_path'
        source = repo.joinpath(*parts)
        before = _marker(_bound(source))
        digest = hashlib.sha256()
        with source.open('rb') as handle:
            if _marker(os.fstat(handle.fileno())) != before:
                return None, 'repository_source_changed'
            for data in iter(lambda: handle.read(1024 * 1024), b''):
                digest.update(data)
            if _marker(os.fstat(handle.fileno())) != before:
                return None, 'repository_source_changed'
        if before != _marker(_bound(source)) or repo != _root(project, name):
            return None, 'repository_source_changed'
        reread = _row(repo, doc_id, kind)
        if reread != (rel, size, recorded, verdict):
            reread_sha = reread[2].strip().lower() if isinstance(reread[2], str) else ('' if reread[2] is None else str(reread[2]))
            return None, Reason('repository_revision_changed', expected_sha256=sha, catalog_sha256=reread_sha)
        actual = digest.hexdigest()
        if actual != sha:
            return None, Reason('repository_hash_mismatch', expected_sha256=sha, actual_sha256=actual,
                                recorded_size=size, actual_size=before[2])
        if type(size) is not int or size <= 0 or size != before[2]:
            return None, Reason('repository_size_mismatch', recorded_size=size, actual_size=before[2])
        return str(source), None
    except Unavailable as exc:
        return None, str(exc)
    except sqlite3.DatabaseError:
        return None, 'repository_catalog_unreadable'
    except (OSError, ValueError):
        return None, 'repository_offline'
