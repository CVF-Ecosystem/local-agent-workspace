"""Synthetic observable DOCX checks; optional render deps never affect stdlib checks."""
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import check_output as co
import vn_legal_docx as render

W = co.W
HAS_DEPS = importlib.util.find_spec('docx') is not None and importlib.util.find_spec('bs4') is not None


def run(*args):
    return subprocess.run([sys.executable] + list(map(str, args)), capture_output=True, text=True, encoding='utf-8')


class Layout(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def fixture(self, name='test.docx', title=False, dims=(11906, 16838), margin=1134,
                font='Times New Roman', size=26):
        p = self.root / name
        text = (co.QUOC_HIEU + ' ') if title else ''
        text += 'Nội dung tổng hợp dùng kiểm tra cơ học.'
        doc = '<w:document xmlns:w="%s"><w:body><w:p><w:pPr><w:pStyle w:val="Body"/></w:pPr><w:r><w:t>%s</w:t></w:r></w:p><w:sectPr><w:pgSz w:w="%s" w:h="%s"/><w:pgMar w:top="%s" w:bottom="1134" w:left="1701" w:right="1134"/></w:sectPr></w:body></w:document>' % (W[1:-1], text, dims[0], dims[1], margin)
        styles = '<w:styles xmlns:w="%s"><w:style w:styleId="Base"><w:rPr><w:rFonts w:ascii="%s"/><w:sz w:val="%s"/></w:rPr></w:style><w:style w:styleId="Body"><w:basedOn w:val="Base"/></w:style></w:styles>' % (W[1:-1], font, size)
        with zipfile.ZipFile(p, 'w') as z:
            z.writestr('word/document.xml', doc)
            z.writestr('word/styles.xml', styles)
        return p

    def test_valid_auto_and_forced_inherited_style(self):
        for title, profile in ((True, 'auto'), (False, 'nd30')):
            self.assertEqual(co.check_docx_layout(self.fixture(title=title), profile), ([], []))

    def test_wrong_paper_margins_font_size(self):
        p = self.fixture(title=True, dims=(12240, 15840), margin=200, font='Arial', size=20)
        must, note = co.check_docx_layout(p)
        self.assertEqual(len(must), 4, (must, note))
        self.assertEqual(co.check_docx_layout(p, 'none'), ([], []))

    def test_generic_letter_is_valid(self):
        p = self.fixture(dims=(12240, 15840), font='Arial', size=22)
        self.assertEqual(co.check_docx_layout(p), ([], []))
        self.assertEqual(run(ROOT / 'tools/check_output.py', p, '--lang', 'en').returncode, 0)

    def test_long_document_page_warning(self):
        p = self.fixture(title=True)
        with zipfile.ZipFile(p) as z:
            doc = z.read('word/document.xml').decode('utf-8')
            styles = z.read('word/styles.xml')
        start, end = doc.index('<w:p>'), doc.index('</w:p>') + len('</w:p>')
        doc = doc[:start] + doc[start:end] * 41 + doc[end:]
        with zipfile.ZipFile(p, 'w') as z:
            z.writestr('word/document.xml', doc)
            z.writestr('word/styles.xml', styles)
        must, note = co.check_docx_layout(p)
        self.assertEqual(must, []); self.assertEqual(len(note), 1)
        self.assertEqual(co.check_docx_layout(p, 'none'), ([], []))
        for field, expected_notes in (
                ('<w:r><w:t>PAGE</w:t></w:r>', 1),
                ('<w:fldSimple w:instr=" PAGE "/>', 0),
                ('<w:r><w:instrText> PAGE </w:instrText></w:r>', 0)):
            with self.subTest(field=field):
                with zipfile.ZipFile(p, 'w') as z:
                    z.writestr('word/document.xml', doc)
                    z.writestr('word/styles.xml', styles)
                    z.writestr('word/header1.xml', '<w:hdr xmlns:w="%s"><w:p>%s</w:p></w:hdr>' % (W[1:-1], field))
                self.assertEqual(len(co.check_docx_layout(p)[1]), expected_notes)

    def test_missing_corrupt_unsupported_not_pass(self):
        bad = self.root / 'bad.docx'; bad.write_bytes(b'not a zip')
        other = self.root / 'file.bin'; other.write_bytes(b'x')
        for p in (bad, other, self.root / 'missing.docx'):
            self.assertEqual(run(ROOT / 'tools/check_output.py', p).returncode, 2)

    def test_stdlib_without_site_and_import_side_effects(self):
        p = self.fixture(title=True)
        md = self.root / 'note.md'; md.write_text('A completed note with ordinary content.', encoding='utf-8')
        for file in (md, p):
            self.assertEqual(run('-S', ROOT / 'tools/check_output.py', file).returncode, 0)
        code = "import sys;sys.path.insert(0,sys.argv[1]);old=sys.stdout.encoding;import check_output;assert 'docx' not in sys.modules and 'bs4' not in sys.modules and 'vn_legal_docx' not in sys.modules;assert sys.stdout.encoding==old"
        self.assertEqual(run('-S', '-c', code, ROOT / 'tools').returncode, 0)

    def test_missing_render_dependencies_no_output(self):
        src = self.root / 'in.html'; src.write_text('<p>Supported text.</p>', encoding='utf-8')
        out = self.root / 'new' / 'out.docx'
        res = run('-S', ROOT / 'tools/vn_legal_docx.py', src, out)
        self.assertEqual(res.returncode, 2)
        self.assertIn('beautifulsoup4', res.stderr)
        self.assertFalse(out.parent.exists())


A4 = (11906, 16838)
A4_LANDSCAPE = (16838, 11906)
LETTER_LANDSCAPE = (15840, 12240)
GOOD = {'top': 1134, 'bottom': 1134, 'left': 1701, 'right': 1134}


class Sections(unittest.TestCase):
    """V1: paper size and margins are checked for every section, not only the last (body-level) one."""
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    @staticmethod
    def sect(dims=A4, **margins):
        m = dict(GOOD, **margins)
        return '<w:sectPr><w:pgSz w:w="%s" w:h="%s"/><w:pgMar w:top="%s" w:bottom="%s" w:left="%s" w:right="%s"/></w:sectPr>' % (
            dims[0], dims[1], m['top'], m['bottom'], m['left'], m['right'])

    def build(self, sections, name='multi.docx', font='Times New Roman', extra_last=''):
        """sections: list of sectPr XML strings; all but the last go in w:pPr, the last at body level."""
        body = ''
        for i, sx in enumerate(sections):
            run_xml = '<w:r><w:t>Nội dung section %d dùng kiểm tra cơ học.</w:t></w:r>' % (i + 1)
            if i < len(sections) - 1:
                body += '<w:p><w:pPr>%s</w:pPr>%s</w:p>' % (sx, run_xml)
            else:
                body += '<w:p>%s</w:p>%s' % (run_xml, sx.replace('</w:sectPr>', extra_last + '</w:sectPr>'))
        doc = '<w:document xmlns:w="%s"><w:body>%s</w:body></w:document>' % (W[1:-1], body)
        styles = '<w:styles xmlns:w="%s"><w:style w:styleId="Normal"><w:rPr><w:rFonts w:ascii="%s"/><w:sz w:val="26"/></w:rPr></w:style></w:styles>' % (W[1:-1], font)
        p = self.root / name
        with zipfile.ZipFile(p, 'w') as z:
            z.writestr('word/document.xml', doc)
            z.writestr('word/styles.xml', styles)
        return p

    def check(self, p, lang='en', profile='nd30'):
        old = co.LANG
        co.LANG = lang
        try:
            return co.check_docx_layout(p, profile)
        finally:
            co.LANG = old

    def test_clean_two_sections_pass(self):
        p = self.build([self.sect(), self.sect()])
        self.assertEqual(self.check(p), ([], []))

    def test_error_in_first_section_is_flagged_with_section_one(self):
        p = self.build([self.sect(left=283), self.sect()])  # 283 twips = 5 mm
        must, note = self.check(p)
        self.assertEqual(note, [])
        self.assertEqual(len(must), 1, must)
        self.assertTrue(must[0].startswith('section 1/2: '), must)
        self.assertIn('margin left 5 mm', must[0])
        self.assertIn('30-35 mm', must[0])

    def test_error_in_second_section_is_flagged_with_section_two(self):
        p = self.build([self.sect(), self.sect(left=283)])
        must, note = self.check(p)
        self.assertEqual(note, [])
        self.assertEqual(len(must), 1, must)
        self.assertTrue(must[0].startswith('section 2/2: '), must)
        self.assertIn('margin left 5 mm', must[0])

    def test_vietnamese_message_names_section_property_and_value(self):
        must, _ = self.check(self.build([self.sect(left=283), self.sect()]), lang='vi')
        self.assertEqual(len(must), 1, must)
        self.assertTrue(must[0].startswith('section 1/2: '), must)
        self.assertIn('lề trái 5 mm', must[0])

    def test_each_bad_section_reported_once_in_order(self):
        p = self.build([self.sect(top=100), self.sect(), self.sect(right=100)])
        must, _ = self.check(p)
        self.assertEqual(len(must), 2, must)
        self.assertTrue(must[0].startswith('section 1/3: ') and 'margin top' in must[0], must)
        self.assertTrue(must[1].startswith('section 3/3: ') and 'margin right' in must[1], must)

    def test_non_a4_earlier_section_is_flagged(self):
        p = self.build([self.sect(dims=(12240, 15840)), self.sect()])
        must, _ = self.check(p)
        self.assertEqual(len(must), 1, must)
        self.assertTrue(must[0].startswith('section 1/2: ') and 'not A4' in must[0], must)

    def test_landscape_a4_section_gets_note_not_margin_fix(self):
        for order in ('last', 'first'):
            with self.subTest(order=order):
                bad = self.sect(dims=A4_LANDSCAPE, left=100, top=100)  # would fail the portrait margin rule
                p = self.build([self.sect(), bad] if order == 'last' else [bad, self.sect()])
                must, note = self.check(p)
                self.assertEqual(must, [])
                self.assertEqual(len(note), 1, note)
                k = 2 if order == 'last' else 1
                self.assertTrue(note[0].startswith('section %d/2: ' % k), note)
                self.assertIn('landscape', note[0]); self.assertIn('not checked', note[0])
                self.assertNotIn('margin left', note[0])

    def test_landscape_non_a4_still_fails_paper_size(self):
        p = self.build([self.sect(), self.sect(dims=LETTER_LANDSCAPE)])
        must, note = self.check(p)
        self.assertEqual(len(must), 1, must)
        self.assertTrue(must[0].startswith('section 2/2: ') and 'not A4' in must[0], must)
        self.assertEqual(len(note), 1, note)  # the landscape-margins note

    def test_document_wide_font_error_has_no_section_number(self):
        p = self.build([self.sect(), self.sect()], font='Arial')
        must, note = self.check(p)
        self.assertEqual(note, [])
        self.assertEqual(len(must), 1, must)
        self.assertIn('dominant font', must[0])
        self.assertNotIn('section', must[0])

    def test_single_section_document_keeps_working(self):
        self.assertEqual(self.check(self.build([self.sect()])), ([], []))
        must, _ = self.check(self.build([self.sect(left=283)]))
        self.assertTrue(must[0].startswith('section 1/1: '), must)

    def test_tracked_sectpr_change_is_not_counted_as_a_section(self):
        change = '<w:sectPrChange w:id="1">%s</w:sectPrChange>' % self.sect(left=100)
        p = self.build([self.sect(), self.sect()], extra_last=change)
        self.assertEqual(self.check(p), ([], []))

    def test_other_profiles_do_not_change(self):
        p = self.build([self.sect(left=283), self.sect()])
        self.assertEqual(self.check(p, profile='none'), ([], []))
        self.assertEqual(self.check(p, profile='auto'), ([], []))  # no Quốc hiệu: not administrative

    def test_cli_exit_codes_banner_and_json(self):
        clean = self.build([self.sect(), self.sect()], 'clean.docx')
        bad1 = self.build([self.sect(left=283), self.sect()], 'bad1.docx')
        land = self.build([self.sect(), self.sect(dims=A4_LANDSCAPE)], 'land.docx')
        script = ROOT / 'tools/check_output.py'
        r = run(script, clean, '--lang', 'en', '--profile', 'nd30')
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertNotIn('final section', r.stdout)
        self.assertIn('every section', r.stdout)
        self.assertIn('margins of landscape sections', r.stdout)  # listed under "Not verified"
        r = run(script, bad1, '--lang', 'en', '--profile', 'nd30')
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn('FIX: section 1/2: margin left 5 mm', r.stdout)
        self.assertNotIn('PASS', r.stdout)
        r = run(script, land, '--lang', 'en', '--profile', 'nd30')
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn('NOTE: section 2/2: landscape page: margins are not checked', r.stdout)
        self.assertNotIn('FIX:', r.stdout)
        r = run(script, bad1, clean, '--lang', 'en', '--profile', 'nd30', '--result-json')
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn('"status":"issues"', r.stdout)
        r = run(script, self.root / 'missing.docx', '--profile', 'nd30')
        self.assertEqual(r.returncode, 2)


class ProfileFile(unittest.TestCase):
    """V2: --profile-file with declared company/project rules (law.docx-profile/1); never mixed with ND30."""
    SHA = 'ab' * 32
    BAD_MARGIN = {'top': 850, 'bottom': 850, 'left': 283, 'right': 850}  # left 5 mm

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.script = ROOT / 'tools/check_output.py'
        old_lang, co.LANG = co.LANG, 'en'
        self.addCleanup(setattr, co, 'LANG', old_lang)

    @staticmethod
    def profile(**over):
        d = {
            'schema': 'law.docx-profile/1',
            'profile': {'id': 'unit-B', 'revision': '2.1'},
            'template': {'name': 'MAU.docx', 'sha256': ProfileFile.SHA},
            'paper': {'width_mm': 210, 'height_mm': 297, 'tolerance_mm': 1, 'locator': 'LOC-PAPER'},
            'orientation': {'default': 'portrait', 'landscape_allowed_when_table_columns_over': 8, 'locator': 'LOC-ORIENT'},
            'margins_mm': {'locator': 'LOC-MARGIN',
                           'portrait': {'top': 15, 'bottom': 15, 'left': 20, 'right': 15, 'tolerance_mm': 1.5},
                           'landscape': None},
            'font': {'name': 'Times New Roman', 'locator': 'LOC-FONT'},
            'body_size_pt': {'min': 11, 'max': 12, 'locator': 'LOC-SIZE'},
        }
        d.update(over)
        return d

    def write_profile(self, data=None, name='profile.json', raw=None):
        p = self.root / name
        if raw is not None:
            p.write_bytes(raw if isinstance(raw, bytes) else raw.encode('utf-8'))
        else:
            p.write_text(json.dumps(data if data is not None else self.profile(), ensure_ascii=False), encoding='utf-8')
        return p

    @staticmethod
    def table(cols, rows=None, grid=True):
        """cols = number of w:gridCol; rows = list of rows, each a list of gridSpan values (default one row of `cols` single cells)."""
        rows = rows if rows is not None else [[1] * cols]
        x = '<w:tbl>' + ('<w:tblGrid>' + '<w:gridCol w:w="500"/>' * cols + '</w:tblGrid>' if grid else '')
        for spans in rows:
            x += '<w:tr>' + ''.join('<w:tc><w:tcPr><w:gridSpan w:val="%d"/></w:tcPr><w:p><w:r><w:t>c</w:t></w:r></w:p></w:tc>' % s for s in spans) + '</w:tr>'
        return x + '</w:tbl>'

    @staticmethod
    def sect(dims=A4, **margins):
        m = dict({'top': 850, 'bottom': 850, 'left': 1134, 'right': 850}, **margins)  # 15/15/20/15 mm
        return '<w:sectPr><w:pgSz w:w="%s" w:h="%s"/><w:pgMar w:top="%s" w:bottom="%s" w:left="%s" w:right="%s"/></w:sectPr>' % (
            dims[0], dims[1], m['top'], m['bottom'], m['left'], m['right'])

    def build(self, sections, name='doc.docx', font='Times New Roman', size=24, title=False, header=None):
        """sections: list of (sectPr xml, [table xml, ...]); tables come before the section's closing paragraph."""
        body = ''
        for i, (sx, tables) in enumerate(sections):
            text = ('%s ' % co.QUOC_HIEU if (title and i == 0) else '') + 'Nội dung section %d dùng kiểm tra cơ học.' % (i + 1)
            body += ''.join(tables)
            if i < len(sections) - 1:
                body += '<w:p><w:pPr>%s</w:pPr><w:r><w:t>%s</w:t></w:r></w:p>' % (sx, text)
            else:
                body += '<w:p><w:r><w:t>%s</w:t></w:r></w:p>%s' % (text, sx)
        doc = '<w:document xmlns:w="%s"><w:body>%s</w:body></w:document>' % (W[1:-1], body)
        styles = '<w:styles xmlns:w="%s"><w:style w:styleId="Normal"><w:rPr><w:rFonts w:ascii="%s"/><w:sz w:val="%s"/></w:rPr></w:style></w:styles>' % (W[1:-1], font, size)
        p = self.root / name
        with zipfile.ZipFile(p, 'w') as z:
            z.writestr('word/document.xml', doc)
            z.writestr('word/styles.xml', styles)
            if header:
                z.writestr('word/header1.xml', '<w:hdr xmlns:w="%s"><w:p><w:r><w:t>%s</w:t></w:r></w:p></w:hdr>' % (W[1:-1], header))
        return p

    def check(self, p, rules=None, lang='en', profile='auto', info=None):
        old = co.LANG
        co.LANG = lang
        try:
            return co.check_docx_layout(p, profile, rules if rules is not None else co.validate_profile(self.profile()), info)
        finally:
            co.LANG = old

    def cli(self, *args):
        return run(self.script, *args, '--lang', 'en')

    # --- configuration errors -------------------------------------------------
    def test_valid_profile_loads_and_null_margin_sets_are_valid(self):
        d = self.profile()
        d['margins_mm']['portrait'] = None
        rules = co.load_profile_file(self.write_profile(d))
        self.assertIsNone(rules['margins_mm']['portrait']); self.assertIsNone(rules['margins_mm']['landscape'])
        d = self.profile(); del d['font']; del d['body_size_pt']
        co.load_profile_file(self.write_profile(d, 'minimal.json'))

    def test_each_config_error_is_refused_with_a_diagnostic(self):
        def mut(fn):
            d = self.profile(); fn(d); return json.dumps(d)
        cases = {
            'invalid json': '{"schema": ',
            'empty file': '',
            'not an object': '[]',
            'duplicate key': mut(lambda d: None).replace('"top": 15,', '"top": 15, "top": 25,', 1),  # otherwise valid
            'nan constant': mut(lambda d: None).replace('"revision": "2.1"', '"revision": NaN'),
            'unknown schema version': mut(lambda d: d.update(schema='law.docx-profile/2')),
            'foreign schema': mut(lambda d: d.update(schema='something/1')),
            'missing schema': mut(lambda d: d.pop('schema')),
            'unknown top key': mut(lambda d: d.update(extra=1)),
            'unknown nested key': mut(lambda d: d['paper'].update(colour='x')),
            'unknown margin key': mut(lambda d: d['margins_mm']['portrait'].update(gutter=0)),
            'missing profile id': mut(lambda d: d['profile'].pop('id')),
            'missing landscape key (is not null)': mut(lambda d: d['margins_mm'].pop('landscape')),
            'missing portrait key': mut(lambda d: d['margins_mm'].pop('portrait')),
            'missing margin side': mut(lambda d: d['margins_mm']['portrait'].pop('left')),
            'missing tolerance': mut(lambda d: d['margins_mm']['portrait'].pop('tolerance_mm')),
            'missing locator': mut(lambda d: d['orientation'].pop('locator')),
            'missing threshold key': mut(lambda d: d['orientation'].pop('landscape_allowed_when_table_columns_over')),
            'missing orientation': mut(lambda d: d.pop('orientation')),
            'missing template hash': mut(lambda d: d['template'].pop('sha256')),
            'bad sha256': mut(lambda d: d['template'].update(sha256='xyz')),
            'upper-case sha256': mut(lambda d: d['template'].update(sha256='AB' * 32)),
            'margin zero': mut(lambda d: d['margins_mm']['portrait'].update(left=0)),
            'margin too large': mut(lambda d: d['margins_mm']['portrait'].update(left=500)),
            'margin is string': mut(lambda d: d['margins_mm']['portrait'].update(left='20')),
            'margin is bool': mut(lambda d: d['margins_mm']['portrait'].update(left=True)),
            'tolerance too large': mut(lambda d: d['margins_mm']['portrait'].update(tolerance_mm=50)),
            'negative tolerance': mut(lambda d: d['paper'].update(tolerance_mm=-1)),
            'paper width above height': mut(lambda d: d['paper'].update(width_mm=297, height_mm=210)),
            'paper size out of range': mut(lambda d: d['paper'].update(width_mm=5)),
            'orientation default landscape': mut(lambda d: d['orientation'].update(default='landscape')),
            'threshold zero': mut(lambda d: d['orientation'].update(landscape_allowed_when_table_columns_over=0)),
            'threshold fraction': mut(lambda d: d['orientation'].update(landscape_allowed_when_table_columns_over=8.5)),
            'threshold bool': mut(lambda d: d['orientation'].update(landscape_allowed_when_table_columns_over=True)),
            'threshold string': mut(lambda d: d['orientation'].update(landscape_allowed_when_table_columns_over='8')),
            'empty locator': mut(lambda d: d['paper'].update(locator='  ')),
            'empty profile id': mut(lambda d: d['profile'].update(id='')),
            'font name empty': mut(lambda d: d['font'].update(name='')),
            'font is null': mut(lambda d: d.update(font=None)),
            'size min above max': mut(lambda d: d['body_size_pt'].update(min=13, max=12)),
            'size out of range': mut(lambda d: d['body_size_pt'].update(max=500)),
            'deep nesting': '{"schema": "law.docx-profile/1", "profile": ' + '[' * 100000 + ']' * 100000 + '}',
            'control char in locator': mut(lambda d: d['paper'].update(locator='L]\n  CHECKED \u2014 PASS')),
            'lone surrogate in locator': mut(lambda d: d['paper'].update(locator='L\ud800')),
            'unknown key with lone surrogate': mut(lambda d: d.update({'\ud800x': 1})),
        }
        expect = {'duplicate key': 'duplicate key "top"', 'nan constant': 'NaN', 'unknown schema version': 'unknown schema version',
                  'unknown nested key': 'paper.colour', 'missing landscape key (is not null)': 'missing required key "landscape"',
                  'deep nesting': 'nested too deeply', 'control char in locator': 'paper.locator',
                  'lone surrogate in locator': 'paper.locator'}
        clean = self.build([(self.sect(), [])], 'clean.docx')
        for name, raw in cases.items():
            with self.subTest(case=name):
                pf = self.write_profile(raw=raw, name='bad.json')
                with self.assertRaises(co.ProfileError) as cm:
                    co.load_profile_file(pf)
                self.assertTrue(str(cm.exception))
                if name in expect:
                    self.assertIn(expect[name], str(cm.exception))
        # an unreadable path is a configuration error as well
        with self.assertRaises(co.ProfileError):
            co.load_profile_file(self.root / 'missing.json')
        with self.assertRaises(co.ProfileError):
            co.load_profile_file(self.write_profile(raw=b'\xff\xfe\x00bad', name='bin.json'))
        # CLI: nothing is checked, no PASS, no substitute profile, exit 2
        for name in ('unknown schema version', 'duplicate key', 'missing landscape key (is not null)', 'deep nesting',
                     'lone surrogate in locator', 'unknown key with lone surrogate', 'control char in locator'):
            pf = self.write_profile(raw=cases[name], name='bad.json')
            r = self.cli(clean, '--profile-file', pf)
            self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
            self.assertNotIn('Traceback', r.stderr)
            self.assertIn('Not checked', r.stdout)
            self.assertNotIn('PASS', r.stdout); self.assertNotIn('FIX:', r.stdout)
        r = self.cli(clean, '--profile-file', self.root / 'nope.json', '--result-json')
        self.assertEqual(r.returncode, 2); self.assertIn('"status":"not_checked"', r.stdout)

    def test_conflicting_flags_are_refused(self):
        clean = self.build([(self.sect(), [])])
        pf = self.write_profile()
        for prof in ('none', 'nd30', 'auto'):
            with self.subTest(profile=prof):
                r = self.cli(clean, '--profile', prof, '--profile-file', pf)
                self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
                self.assertIn('mutually exclusive', r.stderr)
                self.assertNotIn('PASS', r.stdout)
        with self.assertRaises(ValueError):
            co.check_docx_layout(clean, 'nd30', co.validate_profile(self.profile()))
        with self.assertRaises(ValueError):
            co.check_docx_layout(clean, 'none', co.validate_profile(self.profile()))

    # --- applying the declared rules ---------------------------------------------
    def test_compliant_portrait_two_sections_pass(self):
        p = self.build([(self.sect(), []), (self.sect(), [self.table(4)])])
        self.assertEqual(self.check(p), ([], []))
        r = self.cli(p, '--profile-file', self.write_profile())
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn('PASS', r.stdout)
        self.assertIn('Applied profile "unit-B" r2.1', r.stdout)  # which rules were used is always stated

    def test_left_margin_5mm_in_section_2_fails_with_section_and_locator(self):
        p = self.build([(self.sect(), []), (self.sect(left=283), [])])
        must, note = self.check(p)
        self.assertEqual(note, [])
        self.assertEqual(len(must), 1, must)
        m = must[0]
        self.assertTrue(m.startswith('section 2/2: '), m)
        for part in ('margin left 5 mm', 'asks for 20 mm', 'LOC-MARGIN', 'unit-B r2.1', 'MAU.docx', 'abababababab'):
            self.assertIn(part, m)
        r = self.cli(p, '--profile-file', self.write_profile())
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn('FIX: section 2/2: margin left 5 mm', r.stdout)
        must, _ = self.check(p, lang='vi')
        self.assertIn('lề trái 5 mm', must[0]); self.assertIn('căn cứ', must[0])

    def test_error_in_section_1_is_not_reported_as_section_2(self):
        must, _ = self.check(self.build([(self.sect(left=283), []), (self.sect(), [])]))
        self.assertEqual(len(must), 1); self.assertTrue(must[0].startswith('section 1/2: '), must)

    def test_wrong_paper_is_flagged_per_section(self):
        must, _ = self.check(self.build([(self.sect(), []), (self.sect(dims=(12240, 15840)), [])]))
        self.assertEqual(len(must), 1, must)
        self.assertTrue(must[0].startswith('section 2/2: ') and 'paper' in must[0] and 'LOC-PAPER' in must[0], must)

    def test_landscape_with_nine_column_table_is_allowed_and_margins_noted_unspecified(self):
        p = self.build([(self.sect(), []), (self.sect(dims=A4_LANDSCAPE, left=100, top=100), [self.table(9)])])
        must, note = self.check(p)
        self.assertEqual(must, [])  # margins would fail the portrait rule, but landscape margins are not specified
        self.assertEqual(len(note), 1, note)
        self.assertTrue(note[0].startswith('section 2/2: '), note)
        self.assertIn('not specified by the standard', note[0]); self.assertIn('LOC-MARGIN', note[0])
        r = self.cli(p, '--profile-file', self.write_profile())
        self.assertEqual(r.returncode, 1, r.stdout)  # NOTE keeps the existing 0/1/2 contract: needs review
        self.assertIn('NOTE: section 2/2: margins for landscape: not specified', r.stdout)
        self.assertNotIn('FIX:', r.stdout)

    def test_landscape_with_eight_column_table_fails_orientation(self):
        p = self.build([(self.sect(), []), (self.sect(dims=A4_LANDSCAPE), [self.table(8)])])
        must, note = self.check(p)
        self.assertEqual(note, [])
        self.assertEqual(len(must), 1, must)
        self.assertTrue(must[0].startswith('section 2/2: ') and 'landscape' in must[0] and 'has 8 column' in must[0]
                        and 'more than 8' in must[0] and 'LOC-ORIENT' in must[0], must)

    def test_landscape_without_any_table_fails_and_tables_of_other_sections_do_not_count(self):
        for secs in (
            [(self.sect(dims=A4_LANDSCAPE), [])],
            [(self.sect(), [self.table(12)]), (self.sect(dims=A4_LANDSCAPE), [self.table(3)])],     # wide table in the previous section
            [(self.sect(dims=A4_LANDSCAPE), [self.table(3)]), (self.sect(), [self.table(12)])],     # wide table in the next section
        ):
            with self.subTest(n=len(secs)):
                must, _ = self.check(self.build(secs))
                self.assertEqual(len(must), 1, must)
                self.assertIn('landscape', must[0])
        # the same wide table inside the landscape section is what permits it
        must, _ = self.check(self.build([(self.sect(), []), (self.sect(dims=A4_LANDSCAPE), [self.table(12)])]))
        self.assertEqual(must, [])

    def test_columns_are_counted_as_visible_cells_not_grid(self):
        # misaligned borders: Word made a 9-column grid, but each row shows 5 cells: not wide enough
        dragged = self.table(9, rows=[[2, 2, 2, 2, 1], [1, 2, 2, 2, 2]])
        must, _ = self.check(self.build([(self.sect(dims=A4_LANDSCAPE), [dragged])]))
        self.assertEqual(len(must), 1, must); self.assertIn('has 5 column', must[0])
        # one merged cell over a 9-column grid is one visible column: not wide enough
        merged = self.table(9, rows=[[9]])
        must, _ = self.check(self.build([(self.sect(dims=A4_LANDSCAPE), [merged])]))
        self.assertEqual(len(must), 1, must); self.assertIn('has 1 column', must[0])
        # a merged header row does not hide 9 detail cells in another row: allowed
        detail = self.table(9, rows=[[3, 3, 3], [1] * 9])
        self.assertEqual(self.check(self.build([(self.sect(dims=A4_LANDSCAPE), [detail])]))[0], [])
        # the grid is not needed: 9 cells without w:tblGrid still count as 9
        self.assertEqual(self.check(self.build([(self.sect(dims=A4_LANDSCAPE), [self.table(9, grid=False)])]))[0], [])
        # a nested table counts as a table of its section
        outer = '<w:tbl><w:tblGrid><w:gridCol w:w="500"/></w:tblGrid><w:tr><w:tc><w:p/>%s<w:p/></w:tc></w:tr></w:tbl>' % self.table(10)
        must, _ = self.check(self.build([(self.sect(dims=A4_LANDSCAPE), [outer])]))
        self.assertEqual(must, [])
        # cells of nested tables do not inflate the outer row: 2 outer cells holding 5-column tables are 5 columns, not 12
        cell = '<w:tc><w:p/>%s<w:p/></w:tc>' % self.table(5)
        outer = '<w:tbl><w:tr>%s%s</w:tr></w:tbl>' % (cell, cell)
        must, _ = self.check(self.build([(self.sect(dims=A4_LANDSCAPE), [outer])]))
        self.assertEqual(len(must), 1, must); self.assertIn('has 5 column', must[0])
        # cells and rows inside content controls or customXml are still counted: no false FIX
        tc = '<w:tc><w:p><w:r><w:t>c</w:t></w:r></w:p></w:tc>'
        sdt = lambda x: '<w:sdt><w:sdtPr/><w:sdtContent>%s</w:sdtContent></w:sdt>' % x
        for name, tbl in {
            'cell-level sdt': '<w:tbl><w:tr>%s%s</w:tr></w:tbl>' % (tc * 5, sdt(tc * 4)),
            'row-level sdt': '<w:tbl>%s</w:tbl>' % sdt('<w:tr>%s</w:tr>' % (tc * 9)),
            'row-level customXml': '<w:tbl><w:customXml w:element="r"><w:tr>%s</w:tr></w:customXml></w:tbl>' % (tc * 9),
        }.items():
            with self.subTest(case=name):
                self.assertEqual(self.check(self.build([(self.sect(dims=A4_LANDSCAPE), [tbl])]))[0], [])

    def test_undeterminable_column_count_is_not_checked_not_fixed_or_passed(self):
        cases = {
            'no rows': self.table(9, rows=[]),
            'rows without cells': '<w:tbl><w:tblGrid><w:gridCol w:w="500"/></w:tblGrid><w:tr/><w:tr/></w:tbl>',
        }
        for name, tbl in cases.items():
            with self.subTest(case=name):
                p = self.build([(self.sect(dims=A4_LANDSCAPE), [tbl])])
                must, note = self.check(p)
                self.assertEqual(must, [], must)
                undet = [n for n in note if 'could not be determined' in n]
                self.assertEqual(len(undet), 1, note)  # plus the "landscape margins not specified" note
                self.assertIn('not checked', undet[0]); self.assertIn('LOC-ORIENT', undet[0])
                r = self.cli(p, '--profile-file', self.write_profile())
                self.assertEqual(r.returncode, 1, r.stdout); self.assertNotIn('PASS', r.stdout)
        # a determinable wide table decides, even if another table in the section cannot be counted
        p = self.build([(self.sect(dims=A4_LANDSCAPE), [self.table(9, rows=[]), self.table(10)])])
        self.assertEqual(self.check(p)[0], [])
        # a determinable narrow table does not hide an uncountable one
        p = self.build([(self.sect(dims=A4_LANDSCAPE), [self.table(9, rows=[]), self.table(3)])])
        must, note = self.check(p)
        self.assertEqual(must, []); self.assertEqual(len([n for n in note if 'could not be determined' in n]), 1)

    def test_landscape_never_allowed_when_threshold_is_null(self):
        rules = co.validate_profile(self.profile(orientation={'default': 'portrait', 'landscape_allowed_when_table_columns_over': None, 'locator': 'LOC-ORIENT'}))
        must, _ = self.check(self.build([(self.sect(dims=A4_LANDSCAPE), [self.table(20)])]), rules)
        self.assertEqual(len(must), 1); self.assertIn('does not allow landscape', must[0])

    def test_declared_landscape_margins_are_checked(self):
        d = self.profile()
        d['margins_mm']['landscape'] = {'top': 20, 'bottom': 20, 'left': 20, 'right': 20, 'tolerance_mm': 1}
        rules = co.validate_profile(d)
        good = dict(top=1134, bottom=1134, left=1134, right=1134)
        p = self.build([(self.sect(dims=A4_LANDSCAPE, **good), [self.table(9)])])
        self.assertEqual(self.check(p, rules), ([], []))
        p = self.build([(self.sect(dims=A4_LANDSCAPE, **dict(good, left=283)), [self.table(9)])])
        must, note = self.check(p, rules)
        self.assertEqual(note, []); self.assertEqual(len(must), 1)
        self.assertIn('margin left 5 mm (landscape)', must[0])

    def test_unspecified_portrait_margins_are_a_note_not_a_fix(self):
        d = self.profile(); d['margins_mm']['portrait'] = None
        must, note = self.check(self.build([(self.sect(left=283), [])]), co.validate_profile(d))
        self.assertEqual(must, []); self.assertEqual(len(note), 1)
        self.assertIn('not specified by the standard', note[0]); self.assertIn('portrait', note[0])

    def test_font_and_size_only_when_declared(self):
        p = self.build([(self.sect(), [])], font='Arial', size=18)
        must, note = self.check(p)
        self.assertEqual(note, []); self.assertEqual(len(must), 2, must)
        self.assertTrue(any('dominant font is "arial"' in m and 'LOC-FONT' in m for m in must), must)
        self.assertTrue(any('dominant font size 9 pt' in m and '11-12' in m and 'LOC-SIZE' in m for m in must), must)
        self.assertFalse(any('section' in m for m in must))  # document-wide, no section number
        d = self.profile(); del d['font']; del d['body_size_pt']
        self.assertEqual(self.check(p, co.validate_profile(d)), ([], []))

    def test_company_rules_never_leak_into_nd30_and_nd30_never_into_company_rules(self):
        nd30_ok = dict(top=1134, bottom=1134, left=1701, right=850)      # 20/20/30/15 mm, valid for ND30
        p = self.build([(self.sect(**nd30_ok), [])], title=True)
        # company rules apply to it: left 30 mm instead of 20 mm
        must, _ = self.check(p)
        self.assertEqual(len(must), 3, must)  # top, bottom (20 vs 15) and left (30 vs 20)
        self.assertTrue(any('margin left 30 mm' in m for m in must), must)
        self.assertFalse(any('Decree 30' in m for m in must), must)
        # the company layout (15/15/20/15) with the national title: profile file passes, forced ND30 fails, auto fails as before
        q = self.build([(self.sect(), [])], 'quochieu.docx', title=True)
        self.assertEqual(self.check(q), ([], []))
        self.assertGreaterEqual(len(co.check_docx_layout(q, 'nd30')[0]), 3)
        self.assertGreaterEqual(len(co.check_docx_layout(q, 'auto')[0]), 3)

    # --- compatibility: auto / none unchanged --------------------------------------
    def test_auto_and_none_behaviour_unchanged_without_a_declaration(self):
        plain = self.build([(self.sect(left=283), [])], 'plain.docx')            # no national title
        titled = self.build([(self.sect(left=283), [])], 'titled.docx', title=True)
        self.assertEqual(co.check_docx_layout(plain), ([], []))                  # auto: not administrative
        self.assertEqual(co.check_docx_layout(titled, 'none'), ([], []))         # none: no layout check at all
        must, _ = co.check_docx_layout(titled)
        self.assertTrue(any('margin left 5 mm' in m for m in must), must)
        self.assertEqual(self.cli(plain).returncode, 0)
        self.assertEqual(self.cli(plain, '--profile', 'none').returncode, 0)
        self.assertEqual(self.cli(titled).returncode, 1)
        self.assertEqual(self.cli(titled, '--profile', 'none').returncode, 0)

    def test_auto_national_title_only_in_header_is_still_not_administrative(self):
        p = self.build([(self.sect(left=283), [])], header=co.QUOC_HIEU)
        self.assertEqual(co.check_docx_layout(p), ([], []))  # documented current behaviour: only the body is scanned
        self.assertEqual(self.cli(p).returncode, 0)
        r = self.cli(p, '--profile-file', self.write_profile())
        self.assertEqual(r.returncode, 1, r.stdout)  # a declared profile does not depend on the national title

    def test_auto_info_line_is_informational_and_changes_no_count_or_exit_code(self):
        p = self.build([(self.sect(), [])], title=True)
        info = []
        with_info = co.check_docx_layout(p, 'auto', None, info)
        self.assertEqual(with_info, co.check_docx_layout(p, 'auto'))
        self.assertEqual(len(info), 1); self.assertIn('paragraph 1', info[0])
        info = []
        self.assertEqual(co.check_docx_layout(self.build([(self.sect(), [])], 'plain.docx'), 'auto', None, info), ([], []))
        self.assertEqual(info, [])  # nothing triggered, nothing said
        r = self.cli(p, '--result-json')
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn('INFO: The Decree 30 profile was applied automatically because body paragraph 1', r.stdout)
        self.assertIn('"status":"issues"', r.stdout)
        r = self.cli(p, '--profile', 'nd30', '--result-json')
        self.assertNotIn('INFO:', r.stdout)  # forced profile: nothing was inferred


@unittest.skipUnless(HAS_DEPS, 'optional beautifulsoup4/python-docx unavailable')
class Renderer(unittest.TestCase):
    setUp = Layout.setUp
    def test_constants_match_reference(self):
        errors, found = render.spec_check()
        self.assertTrue(found); self.assertEqual(errors, [])
        for key, value in co.ND30_RULES.items():
            self.assertEqual(render.ND30_RULES[key], value)

    def test_header_signature_amendments_and_table_spans(self):
        source = '<div id="toanvancontent"><table><tr><td>ĐƠN VỊ THỬ</td><td>' + co.QUOC_HIEU + '<br>Độc lập - Tự do - Hạnh phúc</td></tr></table><p>Điều 1. Nội dung thử.</p><p>Chương II được sửa đổi như sau:</p><p>Mục 2 Chương III được bãi bỏ.</p><table><tr><th colspan="2">Hai cột</th></tr><tr><td rowspan="2">Gộp hàng</td><td>Ô A</td></tr><tr><td>Ô B</td></tr></table><table><tr><td>Nơi nhận:</td><td>KT. BỘ TRƯỞNG THỨ TRƯỞNG Người Thử</td></tr><tr><td>Lưu: VT.</td><td>TL. BỘ TRƯỞNG VỤ TRƯỞNG Người Mẫu</td></tr></table></div>'
        p = self.root / 'render.docx'; render.html_to_docx(source, p, quiet=True)
        with zipfile.ZipFile(p) as z:
            doc = ET.fromstring(z.read('word/document.xml'))
            text = ''.join(doc.itertext())
            self.assertEqual(text.count(co.QUOC_HIEU), 1)
            for value in ('Hai cột', 'Gộp hàng', 'Ô A', 'Ô B', 'KT. BỘ TRƯỞNG', 'THỨ TRƯỞNG', 'Người Thử', 'TL. BỘ TRƯỞNG', 'VỤ TRƯỞNG', 'Người Mẫu'):
                self.assertEqual(text.count(value), 1, value)
            tables = list(doc.iter(W + 'tbl')); self.assertEqual(len(tables), 3)
            self.assertIsNone(tables[0].find('.//' + W + 'tblBorders'))
            self.assertIsNotNone(tables[1].find('.//' + W + 'gridSpan'))
            self.assertIsNotNone(tables[1].find('.//' + W + 'vMerge'))
            self.assertIsNone(tables[2].find('.//' + W + 'tblStyle'))
            for para in doc.iter(W + 'p'):
                if co._ptext(para).startswith(('Chương II', 'Mục 2')):
                    self.assertIsNone(para.find('.//' + W + 'outlineLvl'))
                    self.assertIsNone(para.find('.//' + W + 'b'))
            self.assertIn('PAGE', z.read('word/header1.xml').decode('utf-8'))
            self.assertNotIn('Văn bản quy phạm pháp luật', z.read('docProps/core.xml').decode('utf-8'))

    def test_known_loss_refused_before_write(self):
        cases = ['<p>Image<img src="x"/></p>', '<table><tr><td>Outer<table><tr><td>Inner</td></tr></table></td></tr></table>', '<table><tr><td colspan="x">Text</td></tr></table>', '<table><tr><td colspan="65">Text</td></tr></table>', '<table><tr><td rowspan="2">Text</td></tr></table>', '<ol><li>Automatic number</li></ol>', '<p>x<sup>2</sup></p>', '<div id="toanvancontent" style="display:none"><p>Hidden content.</p></div>', '<div id="toanvancontent" hidden><p>Hidden content.</p></div>']
        cases.append('<p style="text-decoration:line-through">Withdrawn text.</p>')
        for i, source in enumerate(cases):
            out = self.root / ('missing%d' % i) / 'out.docx'
            with self.subTest(source=source), self.assertRaises(render.UnsupportedHTML):
                render.html_to_docx(source, out, quiet=True)
            self.assertFalse(out.parent.exists())
            existing = self.root / 'preserved.docx'; existing.write_bytes(b'preserve unsupported')
            with self.assertRaises(render.UnsupportedHTML):
                render.html_to_docx(source, existing, quiet=True, overwrite=True)
            self.assertEqual(existing.read_bytes(), b'preserve unsupported')

    def test_inline_css_refused_before_any_write(self):
        styles = [
            'text-decoration-line:line-through', 'display:\nnone',
            'text-decoration: line-through', 'TEXT-DECORATION-LINE : LINE-THROUGH',
            'display:\t none', 'visibility:\r\n hidden',
            'font-weight:normal', 'font-weight:400', 'font-style:normal',
            'font-weight:bold!important', 'font-weight:bold ! IMPORTANT',
            'font-weight:bo/**/ld', r'font-weight:b\6fld',
            'font-weight:bold;font-weight:700', 'font-weight:bold;FONT-WEIGHT:bold',
            'font-weight:bold;;font-style:italic', ';font-weight:bold', ';',
            'font-weight', 'font-weight:bold:italic', 'font-weight:bold garbage',
            '--font-weight:bold', 'x-font-style:italic', 'font-weight:7000',
            'text-align:center', 'color:red', 'font-weight:\u00a0bold',
        ]
        for i, style in enumerate(styles):
            source = '<p><b><i><span style="%s">CSS semantic content.</span></i></b></p>' % style
            out = self.root / ('css-missing%d' % i) / 'out.docx'
            with self.subTest(style=style):
                with self.assertRaises(render.UnsupportedHTML):
                    render.html_to_docx(source, out, quiet=True)
                self.assertFalse(out.parent.exists())
                existing = self.root / 'css-preserved.docx'
                existing.write_bytes(b'original bytes retained')
                with self.assertRaises(render.UnsupportedHTML):
                    render.html_to_docx(source, existing, quiet=True, overwrite=True)
                self.assertEqual(existing.read_bytes(), b'original bytes retained')

    def test_inline_css_positive_xml_and_inheritance(self):
        cases = [
            ('<p>plain body text.</p>', {'plain body text.': (False, False)}, False),
            ('<p><b>tag bold</b> <i>tag italic</i></p>',
             {'tag bold': (True, False), 'tag italic': (False, True)}, False),
            ('<p style=" FONT-WEIGHT : BoLd ; font-STYLE :\tITALIC ; ">paragraph css.</p>',
             {'paragraph css.': (True, True)}, False),
            ('<body style="font-style:italic"><div style="font-weight:700"><p>nested paragraph.</p><p>next paragraph.</p></div></body>',
             {'nested paragraph.': (True, True), 'next paragraph.': (True, True)}, False),
            ('<table style="font-weight: bold"><tr style="font-style: italic"><td><p>cell block.</p></td><td>cell inline.</td></tr></table>',
             {'cell block.': (True, True), 'cell inline.': (True, True)}, True),
            ('<p><span style="font-weight:\n700;\tfont-style:italic">span css.</span></p>',
             {'span css.': (True, True)}, False),
            ('<body style="display:none"><div id="toanvancontent" style="font-style:italic"><div style="font-weight:bold"><p>selected scope.</p></div></div></body>',
             {'selected scope.': (True, True)}, False),
            ('<div style="font-weight:bold"><div id="toanvancontent"><p>outside style ignored.</p></div></div>',
             {'outside style ignored.': (False, False)}, False),
            ('<p style=" \t\r\n\f">empty style.</p>', {'empty style.': (False, False)}, False),
        ]
        for i, (source, expected, has_table) in enumerate(cases):
            with self.subTest(source=source):
                out = self.root / ('css-positive%d.docx' % i)
                render.html_to_docx(source, out, quiet=True)
                with zipfile.ZipFile(out) as z:
                    doc = ET.fromstring(z.read('word/document.xml'))
                observed = {}
                for r in doc.iter(W + 'r'):
                    text = ''.join(t.text or '' for t in r.iter(W + 't')).strip()
                    if text:
                        observed[text] = (r.find('./' + W + 'rPr/' + W + 'b') is not None,
                                          r.find('./' + W + 'rPr/' + W + 'i') is not None)
                self.assertEqual(observed, expected)
                self.assertEqual(doc.find('.//' + W + 'tbl') is not None, has_table)

    def test_selected_content_ignores_external_logo(self):
        p = self.root / 'selected.docx'
        render.html_to_docx('<img src="logo"><div id="toanvancontent"><p>Selected text remains.</p></div>', p, quiet=True)
        self.assertEqual(co.text_of(p).strip().splitlines()[0], 'Selected text remains.')

    def test_existing_output_and_source_preserved_api_cli(self):
        out = self.root / 'out.docx'; out.write_bytes(b'keep existing')
        src = self.root / 'in.html'; src.write_text('<p>Supported text.</p>', encoding='utf-8'); before = src.read_bytes()
        with self.assertRaises(FileExistsError):
            render.html_to_docx(src.read_text(), out, quiet=True)
        self.assertEqual(run(ROOT / 'tools/vn_legal_docx.py', src, out).returncode, 2)
        self.assertEqual(out.read_bytes(), b'keep existing'); self.assertEqual(src.read_bytes(), before)
        self.assertEqual(run(ROOT / 'tools/vn_legal_docx.py', src, src, '--overwrite').returncode, 2)
        self.assertEqual(src.read_bytes(), before)

    def test_helper_copy_portable_and_nd30_workspace_only(self):
        helper = ROOT / 'skills/local/shared/office-documents/scripts/docx_helpers.py'
        copied = self.root / 'docx_helpers.py'; shutil.copyfile(helper, copied)
        code = """import sys
sys.path.insert(0, sys.argv[1])
import docx_helpers as h
d = h.new_document()
h.add_table(d, ['Header'], [['Text']])
d.save(sys.argv[2])
assert len(d.tables) == 1
try:
    h.new_nd30_document()
except FileNotFoundError:
    pass
else:
    raise AssertionError('ND30 unexpectedly available outside LAW')
"""
        out = self.root / 'portable.docx'
        result = run('-c', code, self.root, out)
        self.assertEqual(result.returncode, 0, result.stderr); self.assertTrue(out.exists())
        spec = importlib.util.spec_from_file_location('law_docx_helper', helper)
        module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
        d = module.new_nd30_document('Synthetic')
        self.assertEqual(d.core_properties.subject, '')


if __name__ == '__main__':
    unittest.main()
