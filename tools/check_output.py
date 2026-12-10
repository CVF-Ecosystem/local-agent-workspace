#!/usr/bin/env python3
"""Kiểm tra nhanh một sản phẩm trước khi giao: còn chỗ chưa điền, còn nhãn mẫu minh họa, tài nguyên mạng trong HTML...
Quick pre-delivery check of a deliverable: unfilled placeholders, leftover demo labels, network resources in HTML...

Dùng / Usage:
  python tools/check_output.py <file> [<file> ...] [--lang vi|en] [--profile auto|nd30|none | --profile-file <profile.json>]
  (.docx: ngoài chữ còn kiểm bố cục; --profile nd30 ép kiểm thể thức Nghị định 30/2020/NĐ-CP / .docx layout is checked too)
  (--profile-file: quy tắc bố cục của mẫu công ty/dự án khai báo trong JSON "law.docx-profile/1"; không dùng chung với --profile.
   File lỗi thì không kiểm gì (mã thoát 2), không tự chuyển sang profile khác / layout rules of a company/project template
   declared in JSON "law.docx-profile/1"; mutually exclusive with --profile; an invalid file means nothing is checked (exit 2).)
  python tools/check_output.py --declaration <reply.txt|.md>   (kiểm khối "Khai báo thực hiện" / check the "Execution declaration" block)

Hỗ trợ: .md .txt .html .docx .csv .xlsx (CSV/Excel được chuyển cho skill spreadsheet-check). Chỉ đọc, không sửa file.
Mã thoát: 0 đã kiểm đạt; 1 đã kiểm có vấn đề/cần xem xét; 2 chưa kiểm được ít nhất một file.
Python 3.8+; Excel cần openpyxl. Không dùng mạng.
Đây là kiểm tra cơ học, không thay thế việc đọc lại và đối chiếu số liệu với nguồn.
"""
import argparse, io, json, os, re, subprocess, sys, zipfile
import importlib.util
import xml.etree.ElementTree as ET
from result_schema import emit, make

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANG = 'vi'
def L(vi, en): return en if LANG == 'en' else vi

PLACEHOLDER = re.compile(r'\[([^\[\]\n]{2,80})\](?!\()')
FLAG = re.compile(r'(cần xác nhận|chưa xác nhận|to be confirmed|needs? confirmation|TBC|TBD)', re.I)
DEMO = re.compile(r'(MẪU MINH HỌA|DỮ LIỆU MINH HỌA|ILLUSTRATIVE (TEMPLATE|DATA)|dữ liệu giả|fake data)', re.I)

def text_of(path):
    ext = os.path.splitext(path)[1].lower()
    if ext == '.docx':
        with zipfile.ZipFile(path) as z:
            parts = ['word/document.xml'] + sorted(n for n in z.namelist() if
                re.fullmatch(r'word/(?:header\d+|footer\d+|footnotes|endnotes)\.xml', n))
            texts = []
            ns = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
            for part in parts:
                root = ET.fromstring(z.read(part))
                for p in root.iter(ns + 'p'):
                    texts.append(''.join(e.text or '' for e in p.iter(ns + 't')))
            return '\n'.join(texts)
    return io.open(path, encoding='utf-8').read()

W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
# Mechanical subset of the local nd30-presentation.md reference, not legal certification.
# Keep these stdlib-only rules independent of the optional HTML renderer.
ND30_RULES = {'margins_mm': {'top': (20, 25), 'bottom': (20, 25), 'left': (30, 35), 'right': (15, 20)},
              'font': 'Times New Roman', 'body_pt': (13, 14)}
QUOC_HIEU = 'CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM'

def _rp(rpr):
    """(phông, cỡ nửa điểm) trong w:rPr / (font, size in half-points) of a w:rPr."""
    f = s = None
    if rpr is not None:
        rf, sz = rpr.find(W + 'rFonts'), rpr.find(W + 'sz')
        if rf is not None:
            f = rf.get(W + 'ascii') or rf.get(W + 'hAnsi')
            if not f and (rf.get(W + 'asciiTheme') or rf.get(W + 'hAnsiTheme')):
                f = '@' + (rf.get(W + 'asciiTheme') or rf.get(W + 'hAnsiTheme'))  # phông theo chủ đề / theme font
        if sz is not None and (sz.get(W + 'val') or '').isdigit():
            s = int(sz.get(W + 'val'))
    return f, s

def _styles(z):
    st = {}
    try:
        root = ET.fromstring(z.read('word/styles.xml'))
    except KeyError:
        return st
    dd = root.find(W + 'docDefaults/' + W + 'rPrDefault/' + W + 'rPr')
    st['_default'] = _rp(dd) + (None,)
    for s in root.iter(W + 'style'):
        b = s.find(W + 'basedOn')
        st[s.get(W + 'styleId')] = _rp(s.find(W + 'rPr')) + (b.get(W + 'val') if b is not None else None,)
    return st

def _eff(st, sid, idx, defaults=True):
    """Giá trị phông (0) hoặc cỡ (1) có hiệu lực của một kiểu, đi theo basedOn / effective font (0) or size (1) of a style."""
    seen = 0
    sid = sid or 'Normal'
    while sid in st and seen < 8:
        if st[sid][idx] is not None:
            return st[sid][idx]
        sid, seen = st[sid][2], seen + 1
    return st.get('_default', (None, None, None))[idx] if defaults else None

def _ptext(p):
    out = []
    for e in p.iter():
        if e.tag == W + 't':
            out.append(e.text or '')
        elif e.tag in (W + 'tab', W + 'br'):
            out.append(' ')
    return re.sub(r'\s+', ' ', ''.join(out)).strip()

def _segments(p):
    """Các đoạn chữ của một đoạn văn, cắt tại ngắt dòng cứng (không tính ngắt trang) / text segments split at hard line breaks."""
    segs, cur = [], []
    for e in p.iter():
        if e.tag == W + 't':
            cur.append(e.text or '')
        elif e.tag == W + 'br' and e.get(W + 'type') in (None, 'textWrapping'):
            segs.append(''.join(cur)); cur = []
    segs.append(''.join(cur))
    return [s.strip() for s in segs]

PROFILE_SCHEMA = 'law.docx-profile/1'

class ProfileError(ValueError):
    """Lỗi cấu hình file profile / invalid profile file."""

def _bad(path, vi, en):
    raise ProfileError('%s: %s' % (path, L(vi, en)))

def _dup_guard(pairs):
    d = {}
    for k, v in pairs:
        if k in d:
            raise ProfileError(L('khóa trùng "%s"', 'duplicate key "%s"') % k)
        d[k] = v
    return d

def _no_const(name):
    raise ProfileError(L('hằng không hợp lệ trong JSON: %s', 'invalid JSON constant: %s') % name)

def _pnum(v, path, lo, hi):
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not (lo <= v <= hi):
        _bad(path, 'cần số trong khoảng %s-%s (nhận %r)' % (lo, hi, v), 'a number between %s and %s is required (got %r)' % (lo, hi, v))
    return v

# ký tự điều khiển và surrogate lẻ: làm hỏng lời báo (giả dòng PASS) hoặc làm sập lệnh in / control characters and lone surrogates
_CTRL = re.compile(r'[\x00-\x1f\x7f-\x9f\ud800-\udfff]')

def _safe(s):
    return _CTRL.sub(lambda m: '\\u%04x' % ord(m.group()), s)

def _pstr(v, path, maxlen=300, pattern=None):
    if not isinstance(v, str) or not v.strip() or len(v) > maxlen or (pattern and not re.fullmatch(pattern, v)) or _CTRL.search(v):
        _bad(path, 'cần chuỗi hợp lệ, không rỗng, không có ký tự điều khiển, tối đa %d ký tự' % maxlen, 'a valid non-empty string without control characters, of at most %d characters, is required' % maxlen)
    return v

def _pobj(v, path, required, optional=()):
    if not isinstance(v, dict):
        _bad(path, 'cần một đối tượng JSON', 'a JSON object is required')
    for k in v:
        if k not in required and k not in optional:
            _bad('%s.%s' % (path, k), 'khóa không được hỗ trợ', 'unsupported key')
    for k in required:
        if k not in v:
            _bad(path, 'thiếu khóa bắt buộc "%s"' % k, 'missing required key "%s"' % k)
    return v

def _pmargin_set(v, path):
    if v is None:
        return None  # null tường minh: chuẩn chưa quy định / explicit null: not specified by the standard
    _pobj(v, path, ('top', 'bottom', 'left', 'right', 'tolerance_mm'))
    for k in ('top', 'bottom', 'left', 'right'):
        _pnum(v[k], '%s.%s' % (path, k), 1, 100)
    _pnum(v['tolerance_mm'], path + '.tolerance_mm', 0, 10)
    return v

def validate_profile(d):
    """Kiểm cấu trúc profile; trả về chính nó hoặc ném ProfileError / validate the profile structure."""
    if not isinstance(d, dict):
        _bad('$', 'cần một đối tượng JSON ở gốc', 'a JSON object is required at the top level')
    sch = d.get('schema')
    if not isinstance(sch, str) or not sch.startswith('law.docx-profile/'):
        _bad('schema', 'thiếu hoặc không phải schema "law.docx-profile/N"', 'missing, or not a "law.docx-profile/N" schema')
    if sch != PROFILE_SCHEMA:
        _bad('schema', 'phiên bản schema lạ "%s"; công cụ này chỉ hiểu "%s"' % (sch, PROFILE_SCHEMA),
             'unknown schema version "%s"; this tool only understands "%s"' % (sch, PROFILE_SCHEMA))
    _pobj(d, '$', ('schema', 'profile', 'template', 'paper', 'orientation', 'margins_mm'), ('font', 'body_size_pt'))
    pr = _pobj(d['profile'], 'profile', ('id', 'revision'))
    _pstr(pr['id'], 'profile.id', 64, r'[A-Za-z0-9._-]+')
    _pstr(pr['revision'], 'profile.revision', 32, r'[A-Za-z0-9._-]+')
    t = _pobj(d['template'], 'template', ('name', 'sha256'))
    _pstr(t['name'], 'template.name', 200)
    _pstr(t['sha256'], 'template.sha256', 64, r'[0-9a-f]{64}')
    p = _pobj(d['paper'], 'paper', ('width_mm', 'height_mm', 'tolerance_mm', 'locator'))
    _pnum(p['width_mm'], 'paper.width_mm', 50, 1500); _pnum(p['height_mm'], 'paper.height_mm', 50, 1500)
    if p['width_mm'] > p['height_mm']:
        _bad('paper', 'width_mm phải không lớn hơn height_mm (khai báo khổ dọc)', 'width_mm must not exceed height_mm (declare the portrait size)')
    _pnum(p['tolerance_mm'], 'paper.tolerance_mm', 0, 10); _pstr(p['locator'], 'paper.locator')
    o = _pobj(d['orientation'], 'orientation', ('default', 'landscape_allowed_when_table_columns_over', 'locator'))
    if o['default'] != 'portrait':
        _bad('orientation.default', 'v1 chỉ nhận "portrait"', 'v1 only accepts "portrait"')
    n = o['landscape_allowed_when_table_columns_over']
    if n is not None and (isinstance(n, bool) or not isinstance(n, int) or not 1 <= n <= 64):
        _bad('orientation.landscape_allowed_when_table_columns_over', 'cần số nguyên 1-64 hoặc null (không bao giờ cho phép trang ngang)',
             'an integer 1-64 or null (landscape never allowed) is required')
    _pstr(o['locator'], 'orientation.locator')
    m = _pobj(d['margins_mm'], 'margins_mm', ('locator', 'portrait', 'landscape'))
    _pstr(m['locator'], 'margins_mm.locator')
    _pmargin_set(m['portrait'], 'margins_mm.portrait'); _pmargin_set(m['landscape'], 'margins_mm.landscape')
    if 'font' in d:
        f = _pobj(d['font'], 'font', ('name', 'locator')); _pstr(f['name'], 'font.name', 100); _pstr(f['locator'], 'font.locator')
    if 'body_size_pt' in d:
        s = _pobj(d['body_size_pt'], 'body_size_pt', ('min', 'max', 'locator'))
        _pnum(s['min'], 'body_size_pt.min', 1, 72); _pnum(s['max'], 'body_size_pt.max', 1, 72); _pstr(s['locator'], 'body_size_pt.locator')
        if s['min'] > s['max']:
            _bad('body_size_pt', 'min lớn hơn max', 'min is greater than max')
    return d

def load_profile_file(path):
    """Đọc đúng file được chỉ định, không đọc file nào khác / read exactly the given file and nothing else."""
    try:
        with open(path, 'rb') as fh:
            raw = fh.read(262145)
    except OSError as e:
        raise ProfileError(L('không đọc được file profile (%s)', 'cannot read the profile file (%s)') % e)
    if len(raw) > 262144:
        raise ProfileError(L('file profile quá lớn (>256 KB)', 'profile file too large (>256 KB)'))
    try:
        text = raw.decode('utf-8-sig')
        data = json.loads(text, object_pairs_hook=_dup_guard, parse_constant=_no_const)
    except UnicodeError:
        raise ProfileError(L('file profile không phải UTF-8', 'profile file is not UTF-8'))
    except ProfileError:
        raise
    except RecursionError:
        raise ProfileError(L('JSON lồng quá sâu', 'JSON nested too deeply'))
    except ValueError as e:
        raise ProfileError(L('JSON không hợp lệ (%s)', 'invalid JSON (%s)') % e)
    return validate_profile(data)

def _pg_dims(sect):
    pg = sect.find(W + 'pgSz') if sect is not None else None
    if pg is None:
        return None, None
    try:
        return pg, (int(pg.get(W + 'w')), int(pg.get(W + 'h')))
    except (TypeError, ValueError):
        return pg, None

_ROW_CELL_WRAPPERS = (W + 'sdt', W + 'sdtContent', W + 'customXml')

def _own_children(e, tag):
    """Con trực tiếp có tag, kể cả nằm trong content control/customXml bọc hàng hoặc ô; không đi vào bảng lồng / direct children with
    the tag, including those wrapped in a row- or cell-level content control/customXml; never descends into nested tables."""
    for c in e:
        if c.tag == tag:
            yield c
        elif c.tag in _ROW_CELL_WRAPPERS:
            yield from _own_children(c, tag)

def _table_visible_cols(tbl):
    """Số cột nhìn thấy của bảng: số ô của hàng nhiều ô nhất, ô gộp ngang tính là 1; không dùng w:tblGrid vì Word thêm cột lưới khi
    viền ô các hàng lệch nhau. None nếu bảng không có hàng nào có ô / visible columns of a table: cells in its widest row, a horizontally
    merged cell counts as 1; w:tblGrid is not used because Word adds grid columns when cell borders of different rows do not line up.
    None if no row has a cell."""
    widest = max((sum(1 for _ in _own_children(tr, W + 'tc')) for tr in _own_children(tbl, W + 'tr')), default=0)
    return widest or None

def _section_tables(body):
    """Bảng của từng section, cùng thứ tự với danh sách sectPr / tables of each section, in the same order as the sectPr list."""
    out = [[]]
    for e in body.iter():
        if e.tag == W + 'tbl':
            out[-1].append(e)
        elif e.tag == W + 'p' and e.find(W + 'pPr/' + W + 'sectPr') is not None:
            out.append([])
    return out

def _basis(rules, locator):
    p, t = rules['profile'], rules['template']
    return L(' [căn cứ: profile %s r%s, mẫu %s sha256 %s…, %s]', ' [basis: profile %s r%s, template %s sha256 %s…, %s]') % (
        p['id'], p['revision'], t['name'], t['sha256'][:12], locator)

def _profile_sections(rules, sects, tabs, must, note):
    """Áp quy tắc của profile cho từng section; không dùng quy tắc ND30 / apply the profile rules to every section; no ND30 rules."""
    n, pap, ori, mg = len(sects), rules['paper'], rules['orientation'], rules['margins_mm']
    names = {'top': L('trên', 'top'), 'bottom': L('dưới', 'bottom'), 'left': L('trái', 'left'), 'right': L('phải', 'right')}
    over = ori['landscape_allowed_when_table_columns_over']
    for k, sect in enumerate(sects, 1):
        at = 'section %d/%d: ' % (k, n)
        pg, dims = _pg_dims(sect)
        if pg is None:
            note.append(at + L('chưa kiểm: chưa khai báo khổ giấy nên không kiểm được khổ, hướng và lề', 'not checked: no paper size declared, so paper, orientation and margins were not checked') + _basis(rules, pap['locator']))
            continue
        if dims is None:
            must.append(at + L('khổ giấy không hợp lệ (không đọc được w/h)', 'invalid paper dimensions (w/h unreadable)') + _basis(rules, pap['locator']))
            continue
        lo_d, hi_d = sorted(dims)
        wmm, hmm = lo_d * 25.4 / 1440, hi_d * 25.4 / 1440
        if abs(wmm - pap['width_mm']) > pap['tolerance_mm'] or abs(hmm - pap['height_mm']) > pap['tolerance_mm']:
            must.append(at + L('khổ giấy %.1f x %.1f mm, quy tắc yêu cầu %g x %g mm (±%g)', 'paper %.1f x %.1f mm, the rule asks for %g x %g mm (±%g)') % (
                wmm, hmm, pap['width_mm'], pap['height_mm'], pap['tolerance_mm']) + _basis(rules, pap['locator']))
        landscape = dims[0] > dims[1]
        orient_fix = False
        if landscape:
            cols = [_table_visible_cols(t) for t in tabs[k - 1]]
            known, unknown = [c for c in cols if c is not None], sum(c is None for c in cols)
            top = max(known) if known else 0
            if over is None:
                orient_fix = True
                must.append(at + L('trang ngang, quy tắc không cho phép trang ngang', 'landscape page, the rule does not allow landscape') + _basis(rules, ori['locator']))
            elif top > over:
                pass  # ngang được phép / landscape allowed
            elif unknown:
                note.append(at + L('chưa kiểm: trang ngang nhưng không đếm được số cột của %d bảng (tối đa đã đếm được %d, ngưỡng "trên %d cột")',
                                   'not checked: landscape page but the column count of %d table(s) could not be determined (largest counted %d, threshold "more than %d columns")') % (unknown, top, over) + _basis(rules, ori['locator']))
            else:
                orient_fix = True
                must.append(at + L('trang ngang nhưng bảng nhiều cột nhất của section có %d cột; quy tắc chỉ cho ngang khi có bảng trên %d cột',
                                   'landscape page but the widest table in the section has %d column(s); the rule allows landscape only with a table of more than %d columns') % (top, over) + _basis(rules, ori['locator']))
        mset = mg['landscape' if landscape else 'portrait']
        label = L('trang ngang', 'landscape') if landscape else L('trang dọc', 'portrait')
        if mset is None:
            if not orient_fix:
                note.append(at + L('lề %s: chuẩn chưa quy định nên không kiểm', 'margins for %s: not specified by the standard, so not checked') % label + _basis(rules, mg['locator']))
            continue
        m = sect.find(W + 'pgMar')
        if m is None:
            note.append(at + L('chưa kiểm: chưa khai báo lề trang', 'not checked: no page margins declared') + _basis(rules, mg['locator']))
            continue
        for key in ('top', 'bottom', 'left', 'right'):
            try:
                v = int(m.get(W + key)) * 25.4 / 1440
            except (TypeError, ValueError):
                note.append(at + L('chưa kiểm: không đọc được lề %s', 'not checked: margin %s could not be read') % names[key] + _basis(rules, mg['locator']))
                continue
            if abs(v - mset[key]) > mset['tolerance_mm']:
                must.append(at + L('lề %s %.0f mm (%s), quy tắc yêu cầu %g mm (±%g)', 'margin %s %.0f mm (%s), the rule asks for %g mm (±%g)') % (
                    names[key], v, label, mset[key], mset['tolerance_mm']) + _basis(rules, mg['locator']))

def _font_size_counts(body, st, theme):
    """Số ký tự theo phông và cỡ chữ có hiệu lực / characters per effective font and size."""
    fonts, sizes = {}, {}
    pstyles = {id(r): (p.find(W + 'pPr/' + W + 'pStyle').get(W + 'val')
                if p.find(W + 'pPr/' + W + 'pStyle') is not None else None)
               for p in body.iter(W + 'p') for r in p.iter(W + 'r')}
    for r in body.iter(W + 'r'):
        n = sum(len(t.text or '') for t in r.iter(W + 't'))
        if not n:
            continue
        f, s = _rp(r.find(W + 'rPr'))
        rs = r.find(W + 'rPr/' + W + 'rStyle')
        sid = rs.get(W + 'val') if rs is not None else None
        f = f or _eff(st, sid, 0, defaults=False) if sid else f
        s = s or _eff(st, sid, 1, defaults=False) if sid else s
        f = f or _eff(st, pstyles.get(id(r)), 0)
        s = s or _eff(st, pstyles.get(id(r)), 1)
        if f and f.startswith('@'):
            f = theme.get('major' if 'major' in f.lower() else 'minor') or f
        if f:
            fonts[f.lower()] = fonts.get(f.lower(), 0) + n
        if s:
            sizes[s] = sizes.get(s, 0) + n
    return fonts, sizes

def check_docx_layout(path, profile='auto', rules=None, info=None):
    """Bố cục .docx, độc lập với công cụ tạo ra file / layout checks that do not depend on how the file was made.
    Mọi file (trừ none): ngắt dòng cứng giữa câu, đoạn lặp sau bảng, dòng trống thay giãn đoạn.
    Văn bản hành chính (có Quốc hiệu, hoặc --profile nd30): lề, phông, cỡ chữ, số trang theo nd30-presentation.md.
    Khổ giấy và lề kiểm riêng cho từng section (lỗi ghi "section k/N"); lề section trang ngang chưa có quy tắc nên chỉ ghi LƯU Ý.
    Paper size and margins are checked per section (findings say "section k/N"); landscape margins have no rule yet, so only a NOTE.
    rules (dict đã qua load_profile_file) thay hẳn quy tắc ND30 bằng quy tắc khai báo của mẫu; chỉ kiểm điều profile khai báo,
    không dùng chung với profile nd30/none. info (list) nhận dòng thông tin không tính vào kết quả.
    rules (a dict from load_profile_file) replaces the ND30 rules with the template's declared rules; only declared properties are
    checked and it cannot be combined with nd30/none. info (list) receives informational lines that never count as findings."""
    if profile not in ('auto', 'nd30', 'none'):
        raise ValueError('Unsupported layout profile: %s' % profile)
    if rules is not None and profile != 'auto':
        raise ValueError('A profile file cannot be combined with --profile %s' % profile)
    must, note = [], []
    with zipfile.ZipFile(path) as z:
        doc = ET.fromstring(z.read('word/document.xml'))
        st = _styles(z)
        page_instructions = []
        for name in z.namelist():
            if re.fullmatch(r'word/(?:header|footer)\d+\.xml', name):
                part = ET.fromstring(z.read(name))
                page_instructions.append(''.join(t.text or '' for t in part.iter(W + 'instrText')))
                page_instructions.extend(t.get(W + 'instr', '') for t in part.iter(W + 'fldSimple'))
        theme = {}
        for n in z.namelist():
            if re.fullmatch(r'word/theme/theme\d+\.xml', n):
                tx = z.read(n).decode('utf-8', 'replace')
                for kind in ('major', 'minor'):
                    m_ = re.search(r'<a:%sFont>\s*<a:latin typeface="([^"]*)"' % kind, tx)
                    if m_:
                        theme[kind] = m_.group(1)
                break
    body = doc.find(W + 'body')
    if body is None:
        return [L('thiếu thân tài liệu DOCX; chưa kiểm được bố cục', 'DOCX body missing; layout not checked')], note
    if profile == 'none':
        return must, note
    alltext = re.sub(r'\s+', ' ', ' '.join(_ptext(p) for p in body.iter(W + 'p'))).upper()
    admin = rules is None and (profile == 'nd30' or QUOC_HIEU in alltext)
    if info is not None and rules is not None:
        info.append(L('Đã áp profile "%s" r%s (mẫu %s, sha256 %s…); không áp quy tắc Nghị định 30.', 'Applied profile "%s" r%s (template %s, sha256 %s…); Decree 30 rules were not applied.') % (
            rules['profile']['id'], rules['profile']['revision'], rules['template']['name'], rules['template']['sha256'][:12]))
    elif info is not None and admin and profile == 'auto':
        for i, p in enumerate(body.iter(W + 'p'), 1):
            if QUOC_HIEU in _ptext(p).upper():
                info.append(L('Profile Nghị định 30 được tự áp vì đoạn văn thứ %d của thân bài chứa Quốc hiệu; nếu đây là mẫu khác, dùng --profile-file hoặc --profile none.',
                              'The Decree 30 profile was applied automatically because body paragraph %d contains the national title; for another template use --profile-file or --profile none.') % i)
                break
        else:
            info.append(L('Profile Nghị định 30 được tự áp vì thân bài chứa Quốc hiệu (trải qua nhiều đoạn); nếu đây là mẫu khác, dùng --profile-file hoặc --profile none.',
                          'The Decree 30 profile was applied automatically because the body contains the national title (across paragraphs); for another template use --profile-file or --profile none.'))
    # mọi section theo thứ tự tài liệu: sectPr trong w:pPr của đoạn cuối mỗi section, rồi sectPr cấp thân (section cuối)
    # all sections in document order: w:pPr/w:sectPr of each earlier section, then the body-level sectPr (the last section)
    sects = [p.find(W + 'pPr/' + W + 'sectPr') for p in body.iter(W + 'p')]
    sects = [x for x in sects if x is not None] + [body.find(W + 'sectPr')]
    def at(k):
        return 'section %d/%d: ' % (k, len(sects))
    pg_dims = _pg_dims
    # khổ giấy từng section / paper size of each section
    for k, sect in enumerate(sects if admin else (), 1):
        pg, dims = pg_dims(sect)
        if pg is None:
            note.append(at(k) + L('chưa khai báo khổ giấy', 'no paper size declared'))
        elif dims is None:
            must.append(at(k) + L('khổ giấy không hợp lệ', 'invalid paper dimensions'))
        else:
            lo_d, hi_d = sorted(dims)
            if not (abs(lo_d - 11906) <= 60 and abs(hi_d - 16838) <= 60):
                must.append(at(k) + L('khổ giấy không phải A4 (%.1f x %.1f cm)', 'paper is not A4 (%.1f x %.1f cm)') % (lo_d * 2.54 / 1440, hi_d * 2.54 / 1440))
    # ngắt dòng cứng giữa câu / hard line breaks inside a sentence
    bad, ex = 0, ''
    for p in body.iter(W + 'p'):
        segs = _segments(p)
        for a, b in zip(segs, segs[1:]):
            if a and b and not re.search(r'[.;:!?”")\]]$', a) and b[:1].islower():
                bad += 1
                ex = ex or ('"%s ⏎ %s"' % (a[-25:], b[:25]))
                break
    if bad >= 3:
        must.append(L('có %d đoạn bị ngắt dòng cứng giữa câu (ví dụ %s); nên để Word tự xuống dòng',
                      '%d paragraph(s) have a hard line break inside a sentence (for example %s); let Word wrap the lines') % (bad, ex))
    # đoạn lặp ngay sau bảng / paragraphs that repeat the text of the table just above
    pool, dup, exd = '', 0, ''
    for ch in body:
        if ch.tag == W + 'tbl':
            pool = _ptext(ch)
        elif ch.tag == W + 'p':
            t = _ptext(ch)
            if not t:
                continue
            if pool and len(t) >= 20 and t in pool:
                dup += 1
                exd = exd or t[:40]
            else:
                pool = ''
    if dup >= 2:
        must.append(L('có %d đoạn lặp lại chữ của bảng ngay phía trên (ví dụ "%s"); nhiều khả năng bị nhân đôi khi chuyển đổi',
                      '%d paragraph(s) repeat the text of the table just above (for example "%s"); likely duplicated during conversion') % (dup, exd))
    # dòng trống thay cho giãn đoạn / blank paragraphs used as spacing
    paras = [c for c in body if c.tag == W + 'p']
    empty = [c for c in paras if not _ptext(c) and c.find('.//' + W + 'drawing') is None and c.find('.//' + W + 'pict') is None
             and not any(b.get(W + 'type') in ('page', 'column') for b in c.iter(W + 'br'))]
    if len(paras) >= 20 and len(empty) > 0.2 * len(paras):
        note.append(L('%d/%d đoạn là dòng trống; nên dùng giãn đoạn thay vì dòng trống', '%d/%d paragraphs are blank lines; use paragraph spacing instead') % (len(empty), len(paras)))
    # quy tắc của mẫu công ty/dự án khai báo trong file profile / rules of a company or project template from a profile file
    if rules is not None:
        _profile_sections(rules, sects, _section_tables(body), must, note)
        fonts, sizes = _font_size_counts(body, st, theme)
        if 'font' in rules:
            want = rules['font']
            if not fonts:
                note.append(L('chưa kiểm: chưa xác định được phông chữ', 'not checked: font could not be resolved') + _basis(rules, want['locator']))
            elif max(fonts, key=fonts.get) != want['name'].lower():
                must.append(L('phông chữ chủ đạo là "%s", quy tắc yêu cầu %s', 'dominant font is "%s", the rule asks for %s') % (max(fonts, key=fonts.get), want['name']) + _basis(rules, want['locator']))
        if 'body_size_pt' in rules:
            want = rules['body_size_pt']
            if not sizes:
                note.append(L('chưa kiểm: chưa xác định được cỡ chữ', 'not checked: font size could not be resolved') + _basis(rules, want['locator']))
            else:
                top = max(sizes, key=sizes.get) / 2.0
                if not (want['min'] <= top <= want['max']):
                    must.append(L('cỡ chữ chủ đạo %.4g pt, quy tắc yêu cầu %g-%g pt', 'dominant font size %.4g pt, the rule asks for %g-%g pt') % (top, want['min'], want['max']) + _basis(rules, want['locator']))
        return must, note
    # văn bản hành chính / administrative documents
    if not admin:
        return must, note
    # lề từng section / margins of each section
    names = {'top': L('trên', 'top'), 'bottom': L('dưới', 'bottom'), 'left': L('trái', 'left'), 'right': L('phải', 'right')}
    for k, sect in enumerate(sects, 1):
        _, dims = pg_dims(sect)
        if dims is not None and dims[0] > dims[1]:
            note.append(at(k) + L('trang ngang: lề chưa được kiểm (chưa có quy tắc đã duyệt cho lề trang ngang)',
                                  'landscape page: margins are not checked (no approved rule for landscape margins yet)'))
            continue
        m = sect.find(W + 'pgMar') if sect is not None else None
        if m is None:
            note.append(at(k) + L('chưa khai báo lề trang', 'no page margins declared'))
            continue
        mm = {}
        for key in ('top', 'bottom', 'left', 'right'):
            try:
                mm[key] = int(m.get(W + key)) * 25.4 / 1440
            except (TypeError, ValueError):
                mm[key] = None
        for key, (lo, hi) in ND30_RULES['margins_mm'].items():
            if mm[key] is None:
                note.append(at(k) + L('chưa xác định được lề %s', 'margin %s could not be resolved') % key)
            elif not (lo - 1.5 <= mm[key] <= hi + 1.5):
                must.append(at(k) + L('lề %s %.0f mm, thể thức Nghị định 30 yêu cầu %d-%d mm', 'margin %s %.0f mm, Decree 30 layout asks for %d-%d mm') % (names[key], mm[key], lo, hi))
    fonts, sizes = _font_size_counts(body, st, theme)
    if fonts:
        top = max(fonts, key=fonts.get)
        if top != ND30_RULES['font'].lower():
            must.append(L('phông chữ chủ đạo là "%s", thể thức yêu cầu %s', 'dominant font is "%s", the layout asks for %s') % (top, ND30_RULES['font']))
    else:
        note.append(L('chưa xác định được phông chữ', 'font could not be resolved'))
    if sizes:
        top = max(sizes, key=sizes.get) / 2.0
        lo, hi = ND30_RULES['body_pt']
        if not (lo <= top <= hi):
            must.append(L('cỡ chữ chủ đạo %.4g pt, thể thức yêu cầu %d-%d pt', 'dominant font size %.4g pt, the layout asks for %d-%d pt') % (top, lo, hi))
    else:
        note.append(L('chưa xác định được cỡ chữ', 'font size could not be resolved'))
    if len(paras) > 40 and not any(re.search(r'\bPAGE\b', text, re.I) for text in page_instructions):
        note.append(L('văn bản dài nhưng chưa thấy số trang trong đầu/chân trang', 'long document but no page number found in the header/footer'))
    return must, note

def check_text(path, text, ext):
    must, note = [], []
    body = re.sub(r'```.*?```', '', text, flags=re.S) if ext == '.md' else text
    if ext == '.html':
        body = re.sub(r'<(script|style)\b.*?</\1>', '', body, flags=re.S | re.I)
        body = re.sub(r'<[^>]+>', ' ', body)
    ph = []
    for m in PLACEHOLDER.finditer(body):
        s = m.group(1).strip()
        if FLAG.search(s) or re.fullmatch(r'[ xX]', s) or re.fullmatch(r'\d+', s) or s.startswith('^'):
            continue
        if re.search(r'[A-ZÀ-Ỹa-zà-ỹ]{2}', s):
            ph.append(s)
    if ph:
        must.append(L('còn %d chỗ có vẻ chưa điền, ví dụ: %s', 'about %d place(s) look unfilled, for example: %s') % (len(ph), '; '.join('[%s]' % x for x in ph[:4])))
    fl = FLAG.findall(body)
    if fl:
        note.append(L('có %d chỗ đánh dấu "cần xác nhận"; hãy chắc chúng được xử lý hoặc nói rõ với người nhận', '%d place(s) are marked "to be confirmed"; make sure they are resolved or tell the recipient') % len(fl))
    if DEMO.search(body):
        must.append(L('còn nhãn "mẫu/dữ liệu minh họa/giả" trong nội dung', 'a "template / illustrative / fake data" label is still in the content'))
    if ext == '.html':
        if re.search(r'<(script|link|img|iframe)\b[^>]*(src|href)=["\']https?://', text, re.I) or re.search(r'@import|url\(\s*["\']?https?:', text):
            must.append(L('HTML tải tài nguyên từ mạng (sẽ không mở được offline)', 'the HTML loads resources from the network (it will not open offline)'))
        if re.search(r'isDemo["\']?\s*[:=]\s*true', text):
            must.append(L('isDemo vẫn là true (báo cáo còn ở chế độ minh họa)', 'isDemo is still true (the report is still in demo mode)'))
        t = re.search(r'<title>(.*?)</title>', text, re.S | re.I)
        if not t or not t.group(1).strip():
            must.append(L('thiếu thẻ <title>', 'missing <title>'))
    if len(text.strip()) < 20:
        must.append(L('nội dung gần như trống', 'the content is almost empty'))
    return must, note

DECL_HEAD = re.compile(r'^[ \t]*(?:#+[ \t]*|\*\*)?(Khai báo thực hiện|Execution declaration)', re.I | re.M)
DECL_FIELDS = [('cách làm', 'method', 'Cách làm / Method'), ('nguồn', 'sources', 'Nguồn / Sources'),
               ('file', 'files', 'File / Files'), ('chưa kiểm', 'not checked', 'Chưa kiểm / Not checked')]

def check_declaration(text):
    must, note = [], []
    m = DECL_HEAD.search(text)
    if not m:
        return [L('không có khối "Khai báo thực hiện" (xem AGENTS.md)', 'no "Execution declaration" block (see AGENTS.md)')], note
    fields, cur = {}, None
    for line in text[m.end():].split('\n'):
        fm = re.match(r'^\s*[-*]\s*(?:\*\*)?([^:\n]{2,40}?)(?:\*\*)?\s*:\s*(.*)$', line)
        if fm:
            cur = fm.group(1).strip().lower(); fields[cur] = fm.group(2).strip()
        elif cur and line.strip() and not line.lstrip().startswith(('-', '*', '#')):
            fields[cur] += ' ' + line.strip()
    def get(*names):
        for k, v in fields.items():
            if any(k.startswith(n) for n in names): return v
        return None
    for vi, en, label in DECL_FIELDS:
        v = get(vi, en)
        if v is None:
            must.append(L('thiếu mục "%s"', 'missing item "%s"') % label)
        elif not v or re.fullmatch(r'\[[^\]]*\]', v):
            must.append(L('mục "%s" chưa điền', 'item "%s" is not filled in') % label)
    if get('skill') is None:
        note.append(L('chưa có mục "Skill" (tên skill đã đọc hoặc "không dùng skill")', 'no "Skill" item (name of the skill read, or "no skill used")'))
    how = get('cách làm', 'method') or ''
    if how and not re.search(r'python|\.py|script|thủ công|manual|không chạy|no script|by hand', how, re.I):
        note.append(L('mục Cách làm chưa nói rõ có chạy script/công cụ hay đọc thủ công', 'Method does not say whether a script/tool was run or the work was done manually'))
    if re.search(r'check_spreadsheet', how) and not re.search(r'dấu vết|trace', how, re.I):
        note.append(L('Cách làm nhắc check_spreadsheet nhưng thiếu dòng "Dấu vết" / "Trace" mà script in ra', 'Method mentions check_spreadsheet but lacks the "Trace" line the script prints'))
    figs = get('số liệu', 'figures')
    whole = text[m.end():]
    if re.search(r'sai lệch|lệch|không khớp|mismatch|discrepan|does not match', whole, re.I) and not (figs and re.search(r'\d', figs)):
        note.append(L('có nói về sai lệch nhưng mục Số liệu không có con số cụ thể', 'mentions a discrepancy but the Figures item has no concrete numbers'))
    return must, note

def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, 'reconfigure'):
            stream.reconfigure(encoding='utf-8')
    global LANG
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('files', nargs='+')
    ap.add_argument('--lang', choices=['vi', 'en'], default=None)
    ap.add_argument('--profile', choices=['auto', 'nd30', 'none'], default=None,
                    help='bố cục .docx: auto (mặc định; tự nhận văn bản hành chính qua Quốc hiệu), nd30 (ép kiểm thể thức Nghị định 30), none (bỏ kiểm bố cục, vẫn kiểm chữ) / .docx layout profile')
    ap.add_argument('--profile-file', metavar='PATH', default=None,
                    help='bố cục .docx theo file JSON "law.docx-profile/1" của mẫu công ty/dự án; không dùng chung với --profile / .docx layout from the JSON profile file of a company or project template; not with --profile')
    ap.add_argument('--declaration', action='store_true', help='kiểm khối Khai báo thực hiện trong câu trả lời đã lưu / check the Execution declaration block in a saved reply')
    ap.add_argument('--result-json', action='store_true', help=argparse.SUPPRESS)
    a = ap.parse_args()
    if a.profile is not None and a.profile_file is not None:
        ap.error('--profile và --profile-file không dùng chung được; chọn một / --profile and --profile-file are mutually exclusive; choose one')
    profile = a.profile or 'auto'
    LANG = a.lang or LANG
    if a.lang is None:
        try:
            LANG = json.load(io.open(os.path.join(ROOT, '.agent', 'PACKAGE_INFO.json'), encoding='utf-8')).get('language', 'vi')
        except (OSError, ValueError):
            pass
    rules, cfg_error = None, None
    if a.profile_file is not None:
        try:
            rules = load_profile_file(a.profile_file)
        except ProfileError as e:
            cfg_error = _safe(str(e))
    statuses, records = [], []
    current_file = [None]
    def result(code):
        statuses.append(code)
        records.append({'path': current_file[0], 'status': ('pass', 'issues', 'not_checked')[code]})
        print('  ' + [L('ĐÃ KIỂM — ĐẠT trong phạm vi hỗ trợ.', 'CHECKED — PASS within supported scope.'),
                      L('ĐÃ KIỂM — CÓ VẤN ĐỀ / CẦN XEM XÉT.', 'CHECKED — ISSUES / REVIEW REQUIRED.'),
                      L('CHƯA KIỂM ĐƯỢC.', 'NOT CHECKED.')][code])
    for f in a.files:
        current_file[0] = f
        ext = os.path.splitext(f)[1].lower()
        print('== %s ==' % f)
        if cfg_error:
            print('  ' + L('Chưa kiểm được: file profile không dùng được (%s). Không chuyển sang profile khác; sửa file profile rồi chạy lại.',
                           'Not checked: the profile file is unusable (%s). No other profile was substituted; fix the profile file and run again.') % cfg_error); result(2); continue
        if not os.path.isfile(f):
            print('  ' + L('Không thấy file. Chưa kiểm được: kiểm lại đường dẫn hoặc chép file về máy rồi thử lại.',
                     'File not found. Not checked: check the path, or copy the file to this computer and try again.')); result(2); continue
        if a.declaration:
            try:
                must, note = check_declaration(io.open(f, encoding='utf-8').read())
            except (OSError, UnicodeError) as e:
                print('  ' + L('Không đọc được file (%s). Chưa kiểm được.', 'Could not read the file (%s). Not checked.') % e); result(2); continue
            for m_ in must: print('  ' + L('CẦN SỬA: ', 'FIX: ') + m_)
            for n_ in note: print('  ' + L('LƯU Ý: ', 'NOTE: ') + n_)
            if not must and not note: print('  ' + L('Khai báo đủ các mục.', 'Declaration has all items.'))
            result(1 if must or note else 0); continue
        if ext in ('.csv', '.xlsx', '.xlsm'):
            if ext != '.csv' and importlib.util.find_spec('openpyxl') is None:
                print(L('Thiếu openpyxl cho Excel. Cài bằng: python -m pip install openpyxl. CSV vẫn dùng được.',
                        'Excel requires openpyxl. Install with: python -m pip install openpyxl. CSV still works.'))
                result(2); continue
            sc = os.path.join(ROOT, 'skills', 'local', 'shared', 'spreadsheet-check', 'scripts', 'check_spreadsheet.py')
            try:
                r = subprocess.run([sys.executable, sc, f, '--lang', LANG, '--status-exit'], capture_output=True)
            except OSError as e:
                print('  ' + L('Không chạy được công cụ kiểm Excel (%s). Chưa kiểm được file này.', 'Could not run the Excel check tool (%s). This file was not checked.') % e); result(2); continue
            stdout = r.stdout.decode('utf-8', 'replace').rstrip()
            stderr = r.stderr.decode('utf-8', 'replace').rstrip()
            if stdout: print(stdout)
            if stderr: print(stderr)
            if r.returncode == 2:
                print('  ' + L('CHƯA KIỂM ĐỦ / KHÔNG KIỂM ĐƯỢC trong phạm vi yêu cầu.', 'NOT CHECKED / INCOMPLETE within the requested scope.'))
                result(2)
            elif r.returncode not in (0, 1):
                err = r.stderr.decode('utf-8', 'replace').strip().splitlines()
                print('  ' + L('LỖI CÔNG CỤ: skill spreadsheet-check không chạy xong (mã %d) - KHÔNG kiểm được file này, đừng hiểu là không có lỗi. %s', 'TOOL ERROR: the spreadsheet-check skill did not finish (code %d) - this file was NOT checked, do not read it as no problems. %s') % (r.returncode, err[-1] if err else ''))
                result(2)
            else:
                result(r.returncode)
            continue
        if ext not in ('.md', '.txt', '.html', '.docx'):
            print('  ' + L('Định dạng chưa hỗ trợ (%s).', 'Unsupported format (%s).') % ext); result(2); continue
        if ext == '.docx' and rules is not None:
            print(L('  Phạm vi: thân bài, đầu/chân trang, chú thích; bố cục chung (ngắt dòng cứng, đoạn lặp sau bảng, dòng trống) và, từng section, các thuộc tính profile khai báo: khổ giấy, hướng giấy, lề, phông/cỡ chữ chủ đạo nếu có. Mỗi kết luận ghi vị trí và căn cứ trong profile. Chưa kiểm: thuộc tính profile không khai báo, lề chuẩn chưa quy định, số trang, giãn đoạn, canh lề từng đoạn, chữ trong ảnh, bình luận, thay đổi được theo dõi, cách trình bày thực tế khi mở bằng Word.',
                    '  Scope: body, headers/footers, notes; general layout (hard line breaks, text repeated after tables, blank lines) and, per section, the properties the profile declares: paper size, orientation, margins, dominant font/size if declared. Each finding names its location and basis in the profile. Not verified: properties the profile does not declare, margins the standard leaves unspecified, page numbers, paragraph spacing, per-paragraph alignment, text in images, comments, tracked changes, how it actually looks when opened in Word.'))
        elif ext == '.docx':
            print(L('  Phạm vi: thân bài, đầu/chân trang, chú thích chân trang/cuối tài liệu; bố cục (ngắt dòng cứng, đoạn lặp sau bảng, dòng trống; với profile hành chính: A4 và lề của từng section, phông, cỡ chữ, số trang). Chưa kiểm: lề của section trang ngang, giãn đoạn, canh lề từng đoạn, chữ trong ảnh, bình luận, thay đổi được theo dõi, cách trình bày thực tế khi mở bằng Word.',
                    '  Scope: body, headers/footers, footnotes/endnotes; layout (hard line breaks, text repeated after tables, blank lines; with the administrative profile: A4 and margins of every section, font, size, page number). Not verified: margins of landscape sections, paragraph spacing, per-paragraph alignment, text in images, comments, tracked changes, how it actually looks when opened in Word.'))
        info = []
        try:
            must, note = check_text(f, text_of(f), ext)
            if ext == '.docx':
                lm, ln = check_docx_layout(f, profile, rules, info)
                must, note = must + lm, note + ln
        except (zipfile.BadZipFile, KeyError, OSError, ET.ParseError, UnicodeError, RuntimeError, ValueError) as e:
            print('  ' + L('Không đọc được file (%s). Chưa kiểm được: mở file bằng ứng dụng gốc để xem có hỏng hoặc bị khóa không; nếu có, lưu bản khác rồi kiểm lại.',
                     'Could not read the file (%s). Not checked: open the file in its own application to see whether it is damaged or locked; if so, save another copy and check that.') % e); result(2); continue
        for m in must: print('  ' + L('CẦN SỬA: ', 'FIX: ') + m)
        for n in note: print('  ' + L('LƯU Ý: ', 'NOTE: ') + n)
        if not must and not note:
            print('  ' + L('Không phát hiện vấn đề cơ học.', 'No mechanical problems found.'))
        for i_ in info: print('  ' + L('THÔNG TIN: ', 'INFO: ') + i_)  # không tính vào kết quả / never counted in the result
        result(1 if must or note else 0)
    print('\n' + L('Kiểm tra cơ học, chưa thay việc đọc lại và đối chiếu số liệu với nguồn (xem delivery-checklist).',
                  'A mechanical check; it does not replace re-reading and checking figures against sources (see delivery-checklist).'))
    print(L('Tổng kết: %d đạt; %d cần xem xét; %d chưa kiểm được.',
            'Summary: %d passed; %d need review; %d not checked.') % tuple(statuses.count(i) for i in range(3)))
    code = max(statuses, default=2)
    if a.result_json:
        emit(make(('success', 'issues', 'not_checked')[code], code=code,
                  message=L('Kiểm tra đầu ra đã hoàn tất.', 'Output check completed.'),
                  changes=False, files=records,
                  findings=[x for x in records if x['status'] == 'issues'],
                  unchecked=[x for x in records if x['status'] == 'not_checked']))
    sys.exit(code)

if __name__ == '__main__':
    main()
