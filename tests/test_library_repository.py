"""K3 acceptance against disposable project and read-only repository fixtures."""

import hashlib
import json
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import openpyxl

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))

import app
import library
import library_sync
import transaction


def sha(data):
    return hashlib.sha256(data).hexdigest()


class RepositoryTest(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory(prefix='law-k3-')
        self.addCleanup(work.cleanup)
        self.project = Path(work.name) / 'project'
        self.repo = Path(work.name) / 'main' / 'ttport-legal'
        self.other = Path(work.name) / 'other' / 'ttport-legal'
        self.other.mkdir(parents=True)
        (self.repo / 'goc/158').mkdir(parents=True)
        self.db = self.repo / 'ttport_legal.sqlite'
        (self.project / 'references/legal/team').mkdir(parents=True)
        (self.project / '.agent').mkdir()
        shutil.copytree(ROOT / 'tools', self.project / 'tools', ignore=shutil.ignore_patterns('__pycache__'))
        self.index = self.project / 'references/_INDEX.xlsx'
        shutil.copyfile(ROOT / 'skills/local/shared/source-library/assets/source-index-template.xlsx', self.index)
        self.config = self.project / 'PROJECT.md'
        self.local = 'legal/team/Mock-A.pdf'
        self.second = 'legal/team/Mock-B.pdf'
        self.local_a = self.project / 'references' / self.local
        self.local_b = self.project / 'references' / self.second
        self.bytes_a, self.bytes_b = b'%PDF-synthetic A', b'%PDF-synthetic B'
        self.local_a.write_bytes(self.bytes_a)
        self.local_b.write_bytes(self.bytes_b)
        self.remote_a = self.repo / 'goc/158/158605.cb.pdf'
        self.remote_b = self.repo / 'goc/158/158605.pdf'
        self.remote_a.write_bytes(self.bytes_a)
        self.remote_b.write_bytes(self.bytes_b)
        self.loc_a = 'kho://ttport-legal/158605/pdf_cb/' + sha(self.bytes_a)
        self.loc_b = 'kho://ttport-legal/158605/pdf/' + sha(self.bytes_b)
        self.link_a = 'SRC-000001=' + self.loc_a
        self.link_b = 'SRC-000002=' + self.loc_b
        self.sql('CREATE TABLE files(doc_id INTEGER,kind TEXT,rel_path TEXT,size INTEGER,sha256 TEXT,verdict TEXT, PRIMARY KEY(doc_id,kind))')
        self.sql('INSERT INTO files VALUES(?,?,?,?,?,?)',
                 (158605, 'pdf_cb', self.remote_a.relative_to(self.repo).as_posix(), len(self.bytes_a), sha(self.bytes_a), 'dat'))
        self.sql('INSERT INTO files VALUES(?,?,?,?,?,?)',
                 (158605, 'pdf', self.remote_b.relative_to(self.repo).as_posix(), len(self.bytes_b), sha(self.bytes_b), 'dat'))
        self.sql('INSERT INTO files VALUES(?,?,?,?,?,?)',
                 (35477, 'pdf_cb', self.remote_b.relative_to(self.repo).as_posix(), len(self.bytes_b), sha(self.bytes_b), 'dat'))
        self.declare()
        self.command('sync', '--apply', '--json')
        wb = openpyxl.load_workbook(self.index)
        ws = wb[library.SHEET]
        cols = library_sync.columns(ws)
        for n, number in ((5, 'MOCK-01'), (6, 'MOCK-02')):
            ws.cell(n, cols['number'], number)
            ws.cell(n, cols['status'], 'Còn hiệu lực')
            ws.cell(n, cols['verify'], 'Đã đối chiếu toàn văn')
        ws.cell(5, cols['LAW revision'], 2)
        history = wb.create_sheet('LAW history')
        history.append(library_sync.HISTORY_LEGACY)
        history.append(('SRC-000001', 1, sha(b'prior revision'), 'Cần đối chiếu', '2026-01-01'))
        wb.save(self.index)
        wb.close()

    def sql(self, query, args=()):
        conn = sqlite3.connect(self.db)
        try:
            conn.execute(query, args)
            conn.commit()
        finally:
            conn.close()

    def declare(self, extra=''):
        self.config.write_text(f'# Mock\n- Kho nguồn dùng chung: ttport-legal tại {self.repo}\n{extra}', encoding='utf-8')

    def run_tool(self, script, *args, code=0, fault=None):
        env = os.environ.copy()
        env.pop(transaction.FAULT_ENV, None)
        if fault is not None:
            env[transaction.FAULT_ENV] = fault
        result = subprocess.run([sys.executable, '-B', str(self.project / f'tools/{script}.py'), *args],
                                cwd=self.project, text=True, encoding='utf-8', errors='replace',
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
        self.assertEqual(result.returncode, code, result.stdout + '\n' + result.stderr)
        return result.stdout if result.stdout else result.stderr

    def command(self, *args, code=0, fault=None):
        return self.run_tool('library', *args, code=code, fault=fault)

    def data(self, *args, **kwargs):
        return json.loads(self.command(*args, **kwargs))

    def preview(self, *links):
        return self.data('repository-link', *(links or (self.link_a,)))

    def apply(self, *links, token=None, fault=None, code=0):
        links = links or (self.link_a,)
        token = token or self.preview(*links)['plan_token']
        return self.command('repository-link', *links, '--apply', '--expect-plan', token, fault=fault, code=code)

    def repo_snapshot(self):
        return {p.relative_to(self.repo).as_posix(): sha(p.read_bytes()) for p in self.repo.rglob('*') if p.is_file()}

    def row(self, row=0):
        return library.read_book(self.project)['data'][row]

    def test_find_check_sync_and_old_citation_after_same_byte_move(self):
        contents = self.repo_snapshot()
        original = self.index.read_bytes()
        self.assertEqual(self.data('open', 'SRC-000001', '2', '--sha256', sha(self.bytes_a))['path'], str(self.local_a))
        self.assertTrue(self.preview()['items'][0]['changed'])
        self.assertEqual(self.index.read_bytes(), original)
        self.assertTrue(json.loads(self.apply())['applied'])
        self.assertEqual(self.row()['law_revision'], 2)
        self.assertEqual(self.row()['law_sha'], sha(self.bytes_a))
        self.assertEqual(self.row()['verify'], 'Đã đối chiếu toàn văn')
        self.assertEqual(self.row()['prior_local'], self.local)
        wb = openpyxl.load_workbook(self.index, read_only=True)
        self.assertEqual(wb['LAW history']['B2'].value, 1)
        self.assertEqual(wb['LAW history']['C2'].value, sha(b'prior revision'))
        wb.close()
        hit = self.data('find', 'MOCK-01', '--json')['hits'][0]
        self.assertEqual((hit['file'], hit['fulltext'], hit['repository_status']), (self.loc_a, True, 'matched_bytes'))
        self.assertEqual(self.data('check', '--json')['errors'], [])
        synced = self.data('sync', '--json')
        self.assertEqual(synced['changes'], [])
        self.assertEqual(synced['repository'][0]['status'], 'matched_bytes')
        self.assertEqual(self.data('open', 'SRC-000001', '2', '--sha256', sha(self.bytes_a))['path'], str(self.remote_a))
        self.assertEqual(self.data('open', 'SRC-000001', '1', '--sha256', sha(b'prior revision'), code=1)['reason'],
                         'citation_revision_unavailable')
        self.assertEqual(self.local_a.read_bytes(), self.bytes_a)
        self.assertEqual(self.repo_snapshot(), contents)
        self.local_a.unlink()  # simulate absence only in the disposable fixture
        self.assertEqual(self.data('check', '--json')['unindexed'], [])
        self.assertEqual(self.data('open', 'SRC-000001', '2')['path'], str(self.remote_a))

    def test_panel_and_failure_modes_never_fall_back_to_remaining_local_copy(self):
        self.apply()
        book = library.browse(self.project, 'MOCK-01')
        sel = dict(book['rows'][0], snapshot=book['snapshot'])
        with patch.object(app, 'ROOT', str(self.project)), patch.object(app, 'launch') as launch:
            self.assertEqual(app.library_api('/api/library/open', {'selection': sel}), {'ok': True})
            launch.assert_called_once_with(str(self.remote_a))
            launch.reset_mock()
            self.remote_a.write_bytes(b'%PDF-synthetic X')
            result = app.library_api('/api/library/open', {'selection': sel})
            self.assertEqual(result['reason'], 'repository_hash_mismatch')
            self.assertEqual((result['detail']['expected_sha256'], result['detail']['actual_sha256']),
                             (sha(self.bytes_a), sha(b'%PDF-synthetic X')))
            launch.assert_not_called()
        self.assertFalse(self.data('find', 'MOCK-01', '--json')['hits'][0]['fulltext'])
        message = self.data('check', '--json', code=1)['errors'][0]['msg']
        self.assertIn('repository_hash_mismatch', message)
        self.assertIn('expected SHA-256 %s; actual %s' % (sha(self.bytes_a), sha(b'%PDF-synthetic X')), message)
        self.assertEqual(self.data('sync', '--apply', '--json')['repository'][0]['status'], 'repository_hash_mismatch')
        self.assertEqual(self.row()['law_revision'], 2)
        self.remote_a.write_bytes(self.bytes_a)
        self.remote_a.rename(self.remote_a.with_name('offline.pdf'))
        self.assertEqual(self.data('open', 'SRC-000001', '2', code=1)['reason'], 'repository_offline')
        self.remote_a.with_name('offline.pdf').rename(self.remote_a)
        self.declare(f'- Shared source store: ttport-legal at {self.other}')
        self.assertEqual(self.data('open', 'SRC-000001', '2', code=1)['reason'], 'repository_ambiguous')
        self.config.write_text('# Undeclared', encoding='utf-8')
        self.assertEqual(self.data('open', 'SRC-000001', '2', code=1)['reason'], 'repository_not_declared')
        self.config.write_text(f'- Shared source store: ttport-legal at {self.repo}', encoding='utf-8')
        self.assertTrue(self.data('open', 'SRC-000001', '2')['ok'])
        self.sql('UPDATE files SET sha256=? WHERE doc_id=158605 AND kind=?', (sha(self.bytes_b), 'pdf_cb'))
        rev = self.data('open', 'SRC-000001', '2', code=1)
        self.assertEqual(rev['reason'], 'repository_revision_changed')
        self.assertEqual(rev['detail'], {'expected_sha256': sha(self.bytes_a), 'catalog_sha256': sha(self.bytes_b)})
        rev_msg = self.data('check', '--json', code=1)['errors'][0]['msg']
        self.assertIn('repository_revision_changed', rev_msg)
        self.assertIn('expected SHA-256 %s; catalog %s' % (sha(self.bytes_a), sha(self.bytes_b)), rev_msg)
        with patch.object(app, 'ROOT', str(self.project)), patch.object(app, 'launch') as launch:
            app_rev = app.library_api('/api/library/open', {'selection': sel})
            self.assertEqual(app_rev['reason'], 'repository_revision_changed')
            self.assertEqual(app_rev['detail'], {'expected_sha256': sha(self.bytes_a), 'catalog_sha256': sha(self.bytes_b)})
            launch.assert_not_called()

    def test_batch_fault_and_rollback_then_replay(self):
        original = self.index.read_bytes()
        contents = self.repo_snapshot()
        bad = self.link_b.replace('/158605/pdf/', '/35477/pdf/')
        self.command('repository-link', self.link_a, bad, code=1)
        self.assertEqual(self.index.read_bytes(), original)
        links = self.link_a, self.link_b
        token = self.preview(*links)['plan_token']
        self.apply(*links, token=token, fault='kill:1', code=70)
        self.assertEqual([self.row(i)['file'] for i in (0, 1)], [self.loc_a, self.loc_b])
        [pending] = transaction.incomplete(str(self.project), strict=True)
        self.assertEqual((pending['operation'], pending['done'], pending['total']), ('library-sync', 1, 1))
        self.apply(*links, token=token, code=1)
        self.run_tool('transaction', 'rollback', pending['id'])
        self.assertEqual(self.index.read_bytes(), original)
        self.assertTrue(json.loads(self.apply(*links, token=token))['applied'])
        self.assertFalse(json.loads(self.apply(*links))['applied'])
        self.assertEqual([self.row(i)['law_revision'] for i in (0, 1)], [2, 1])
        self.assertEqual(self.repo_snapshot(), contents)
        self.assertEqual(transaction.incomplete(str(self.project), strict=True), [])

    def test_preview_cannot_be_applied_when_repo_or_local_bytes_change(self):
        token = self.preview()['plan_token']
        original = self.index.read_bytes()
        self.remote_a.write_bytes(b'%PDF-synthetic X')
        refusal = self.apply(token=token, code=1)
        self.assertIn('repository_hash_mismatch', refusal)
        self.assertIn('expected SHA-256 %s; actual %s' % (sha(self.bytes_a), sha(b'%PDF-synthetic X')), refusal)
        self.assertEqual(self.index.read_bytes(), original)
        self.remote_a.write_bytes(self.bytes_a)
        self.local_a.write_bytes(b'%PDF-synthetic Y')
        refusal = self.apply(token=token, code=1)
        self.assertIn('Local file no longer matches', refusal)
        self.assertIn('expected SHA-256 %s; actual %s' % (sha(self.bytes_a), sha(b'%PDF-synthetic Y')), refusal)
        self.assertEqual(self.index.read_bytes(), original)

    def test_intake_rejects_existing_link_and_accepts_unrelated_local_file(self):
        self.apply()
        stage = self.project / 'references/legal/_intake'
        stage.mkdir()
        (stage / 'MOCK-01_source.txt').write_text('synthetic', encoding='utf-8')
        config = self.project / '.agent/SOURCE_INTAKE.json'
        item = {'code': 'MOCK-01', 'canonical_name': 'Canonical.txt', 'destination': 'legal/team/Canonical.txt'}
        request = {'schema': 'law.source-intake/1', 'enabled': True, 'staging': 'references/legal/_intake', 'mappings': [item]}
        config.write_text(json.dumps(request), encoding='utf-8')
        self.assertIn('already has a path', self.command('intake', '--json', code=1))
        item['code'] = 'MOCK-03'
        config.write_text(json.dumps(request), encoding='utf-8')
        (stage / 'MOCK-01_source.txt').rename(stage / 'MOCK-03_source.txt')
        planned = self.data('intake', '--json')
        result = self.data('intake', '--apply', '--expect-plan', planned['plan_token'], '--json')
        self.assertEqual(result['items'][0]['destination'], 'legal/team/Canonical.txt')
        self.assertEqual(self.row()['file'], self.loc_a)
        self.assertTrue((self.project / 'references/legal/team/Canonical.txt').is_file())

    def test_pre_k3_workbook_without_metadata_remains_readable(self):
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = library.SHEET
        for idx, key in enumerate(('id', 'group', 'number', 'title', 'status', 'fulltext', 'file', 'verify'), 1):
            ws.cell(4, idx, library.KEYS[key])
        for idx, value in enumerate(('LEGACY-1', 'Nội bộ', 'LEGACY-01', 'Example', 'Còn hiệu lực', 'Có',
                                     'references/' + self.local, 'Cần đối chiếu'), 1):
            ws.cell(5, idx, value)
        wb.save(self.index)
        wb.close()
        self.assertTrue(self.data('find', 'LEGACY-01', '--json')['hits'][0]['fulltext'])
        self.assertEqual(self.data('check', '--json')['errors'], [])
        self.assertIn('must match an existing project revision', self.command('repository-link', 'LEGACY-1=' + self.loc_a, code=1))
        self.data('sync', '--apply', '--json')
        self.assertEqual(self.row()['id'], 'LEGACY-1')
        self.assertEqual(self.row()['law_revision'], 1)

    def test_database_path_guards_and_unaccepted_versions(self):
        self.apply()
        self.sql('UPDATE files SET rel_path=? WHERE doc_id=158605 AND kind=?', ('goc/../../outside.pdf', 'pdf_cb'))
        self.assertEqual(self.data('open', 'SRC-000001', '2', code=1)['reason'], 'repository_unsafe_path')
        self.sql('UPDATE files SET verdict=? WHERE doc_id=158605 AND kind=?', ('cho', 'pdf_cb'))
        self.assertEqual(self.data('open', 'SRC-000001', '2', code=1)['reason'], 'repository_version_unaccepted')
        self.db.with_name(self.db.name + '-wal').write_bytes(b'WAL sentinel')
        self.assertEqual(self.data('open', 'SRC-000001', '2', code=1)['reason'], 'repository_unsettled')

    def test_size_mismatch_case_insensitive_hashes_and_binding_mismatch_messages(self):
        self.apply()
        # L4: uppercase SHA in DB and uppercase --sha256 on CLI both succeed
        self.sql('UPDATE files SET sha256=? WHERE doc_id=158605 AND kind=?', (sha(self.bytes_a).upper(), 'pdf_cb'))
        self.assertEqual(self.data('open', 'SRC-000001', '2', '--sha256', sha(self.bytes_a).upper())['path'], str(self.remote_a))
        # L2: wrong recorded size with matching bytes reports repository_size_mismatch, never hash_mismatch
        self.sql('UPDATE files SET size=? WHERE doc_id=158605 AND kind=?', (999, 'pdf_cb'))
        sized = self.data('open', 'SRC-000001', '2', code=1)
        self.assertEqual(sized['reason'], 'repository_size_mismatch')
        self.assertEqual(sized['detail'], {'recorded_size': 999, 'actual_size': len(self.bytes_a)})
        size_msg = self.data('check', '--json', code=1)['errors'][0]['msg']
        self.assertIn('repository_size_mismatch', size_msg)
        self.assertIn('recorded size 999; actual %d' % len(self.bytes_a), size_msg)
        self.sql('UPDATE files SET size=?, sha256=? WHERE doc_id=158605 AND kind=?',
                 (len(self.bytes_a), sha(self.bytes_a), 'pdf_cb'))
        # M1: catalog binding mismatch (LAW SHA-256 differs from locator SHA) carries both hashes
        wb = openpyxl.load_workbook(self.index)
        ws = wb[library.SHEET]
        cols = library_sync.columns(ws)
        ws.cell(5, cols['LAW SHA-256'], sha(self.bytes_b))
        wb.save(self.index)
        wb.close()
        bind_msg = self.data('check', '--json', code=1)['errors'][0]['msg']
        self.assertIn('repository_catalog_binding_mismatch', bind_msg)
        self.assertIn('expected SHA-256 %s; reference %s' % (sha(self.bytes_b), sha(self.bytes_a)), bind_msg)
        book = library.browse(self.project, 'MOCK-01')
        sel = dict(book['rows'][0], snapshot=book['snapshot'])
        with patch.object(app, 'ROOT', str(self.project)), patch.object(app, 'launch') as launch:
            app_bind = app.library_api('/api/library/open', {'selection': sel})
            self.assertEqual(app_bind['reason'], 'repository_catalog_binding_mismatch')
            self.assertEqual(app_bind['detail'], {'expected_sha256': sha(self.bytes_b), 'reference_sha256': sha(self.bytes_a)})
            launch.assert_not_called()

    def test_declarations_missing_root_and_corrupt_or_invalid_catalog_db(self):
        self.apply()
        # L3: bold label + backticked path, and trailing (chỉ đọc) / (read-only) notes
        for line in (
            f'**Kho nguồn dùng chung:** ttport-legal tại `{self.repo}`',
            f'- Kho nguồn dùng chung: ttport-legal tại {self.repo} (chỉ đọc)',
            f'- Shared source store: ttport-legal at `{self.repo}` (read-only)',
        ):
            self.config.write_text(line + '\n', encoding='utf-8')
            self.assertTrue(self.data('open', 'SRC-000001', '2')['ok'], line)
        # L3: unknown trailing note or relative path -> repository_bad_declaration (not repository_offline)
        for bad_line in (
            f'- Kho nguồn dùng chung: ttport-legal tại {self.repo} (ghi chú khác)',
            '- Kho nguồn dùng chung: ttport-legal tại ../Kho',
        ):
            self.config.write_text(bad_line + '\n', encoding='utf-8')
            self.assertEqual(self.data('open', 'SRC-000001', '2', code=1)['reason'], 'repository_bad_declaration', bad_line)
        # Template placeholder -> repository_not_declared
        self.config.write_text('- Kho nguồn dùng chung: [Không có / ví dụ ttport-legal tại <Drive>\\ttport-legal]\n', encoding='utf-8')
        self.assertEqual(self.data('open', 'SRC-000001', '2', code=1)['reason'], 'repository_not_declared')
        self.declare()
        # files as a VIEW -> repository_catalog_invalid
        self.sql('ALTER TABLE files RENAME TO files_real')
        self.sql('CREATE VIEW files AS SELECT * FROM files_real')
        self.assertEqual(self.data('open', 'SRC-000001', '2', code=1)['reason'], 'repository_catalog_invalid')
        # Wrong schema (missing columns) -> repository_catalog_unreadable
        self.db.unlink()
        self.sql('CREATE TABLE files(x INTEGER)')
        self.assertEqual(self.data('open', 'SRC-000001', '2', code=1)['reason'], 'repository_catalog_unreadable')
        # Corrupted/garbage DB -> repository_catalog_unreadable
        self.db.write_bytes(b'not a sqlite database' * 20)
        self.assertEqual(self.data('open', 'SRC-000001', '2', code=1)['reason'], 'repository_catalog_unreadable')
        # Missing DB -> repository_offline
        self.db.unlink()
        self.assertEqual(self.data('open', 'SRC-000001', '2', code=1)['reason'], 'repository_offline')
        # Missing repository root -> repository_offline
        shutil.rmtree(self.repo)
        self.assertEqual(self.data('open', 'SRC-000001', '2', code=1)['reason'], 'repository_offline')

    def test_app_ui_dictionary_and_audit_is_reference_consistency(self):
        # L1: app_ui.html renders repository detail via dictionary D without hardcoded VI/EN text
        ui = (ROOT / 'tools/app_ui.html').read_text(encoding='utf-8')
        for token in ('lb_open_repo_unverified:', 'lb_repo_expected:', 'lb_repo_actual:',
                      'lb_repo_catalog:', 'lb_repo_reference:', 'lb_repo_size:',
                      "t('lb_open_repo_unverified')", 'd.expected_sha256', 'd.catalog_sha256',
                      'd.reference_sha256', 'd.recorded_size'):
            self.assertIn(token, ui)
        self.assertNotIn("'Repository source unverified':'Chưa đối chiếu nguồn kho'", ui)
        # L5: library_audit uses is_reference() instead of startswith('kho://')
        audit_src = (ROOT / 'tools/library_audit.py').read_text(encoding='utf-8')
        self.assertIn('library_repository.is_reference(path)', audit_src)
        self.assertNotIn("startswith('kho://')", audit_src)


if __name__ == '__main__':
    unittest.main()
