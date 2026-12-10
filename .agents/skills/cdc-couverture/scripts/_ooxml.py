"""Minimal stdlib-only OOXML reading (xlsx, docx) and writing (xlsx).

Shared by cdc_extract.py and cdc_xlsx.py. No third-party library: zipfile +
xml.etree only, so the scripts run on any colleague's machine (Windows
included) with a plain Python 3.8+.
"""

import os
import posixpath
import re
import tempfile
import zipfile
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

NS_MAIN = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
NS_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
NS_PKG_REL = "http://schemas.openxmlformats.org/package/2006/relationships"
NS_CT = "http://schemas.openxmlformats.org/package/2006/content-types"
NS_W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS_MC = "http://schemas.openxmlformats.org/markup-compatibility/2006"

M = "{%s}" % NS_MAIN
W = "{%s}" % NS_W


class OoxmlError(Exception):
    """A file that cannot be read as the expected OOXML package."""


# ---------------------------------------------------------------------------
# Column letters
# ---------------------------------------------------------------------------

def col_letter(index):
    """0 -> A, 25 -> Z, 26 -> AA."""
    s = ""
    n = index + 1
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


def col_index(letters):
    """A -> 0, AA -> 26."""
    n = 0
    for ch in letters.upper():
        n = n * 26 + ord(ch) - 64
    return n - 1


def _split_ref(ref):
    m = re.match(r"^([A-Za-z]+)(\d+)$", ref or "")
    if not m:
        return None, None
    return col_index(m.group(1)), int(m.group(2))


# ---------------------------------------------------------------------------
# xlsx reading
# ---------------------------------------------------------------------------

def _open(path):
    try:
        return zipfile.ZipFile(path)
    except (zipfile.BadZipFile, OSError) as exc:
        raise OoxmlError("fichier illisible ({})".format(exc))


def _xml(z, name):
    try:
        return ET.fromstring(z.read(name))
    except KeyError:
        return None
    except ET.ParseError as exc:
        raise OoxmlError("{} : XML invalide ({})".format(name, exc))


def _string_item_text(si):
    # <si><t>..</t></si> or rich text <si><r><t>..</t></r>...</si>; skip phonetic runs.
    parts = []
    for child in si:
        if child.tag == M + "t":
            parts.append(child.text or "")
        elif child.tag == M + "r":
            for t in child.iter(M + "t"):
                parts.append(t.text or "")
    return "".join(parts)


def read_xlsx(path):
    """Return [(sheet name, {row number: {column index: text}}, merges)] in workbook order.

    merges: [(first col, first row, last col, last row)] from <mergeCells>.
    Returned as a 4th item: {row number: set of column indexes holding any
    value, whitespace included} — rows only keeps non-blank text.
    """
    with _open(path) as z:
        wb = _xml(z, "xl/workbook.xml")
        if wb is None:
            raise OoxmlError("xl/workbook.xml absent : ce n'est pas un classeur Excel")
        rels = _xml(z, "xl/_rels/workbook.xml.rels")
        targets = {}
        if rels is not None:
            for r in rels:
                targets[r.get("Id")] = r.get("Target")
        shared = []
        sst = _xml(z, "xl/sharedStrings.xml")
        if sst is not None:
            shared = [_string_item_text(si) for si in sst.findall(M + "si")]
        sheets = []
        sheets_el = wb.find(M + "sheets")
        for sh in (sheets_el if sheets_el is not None else []):
            target = targets.get(sh.get("{%s}id" % NS_REL), "")
            if target.startswith("/"):
                part = target.lstrip("/")
            else:
                part = posixpath.normpath(posixpath.join("xl", target))
            root = _xml(z, part)
            rows = {}
            touched = {}
            data = root.find(M + "sheetData") if root is not None else None
            next_row = 1
            for row in (data if data is not None else []):
                rnum = int(row.get("r", next_row))
                next_row = rnum + 1
                cells = {}
                raw_cols = set()
                next_col = 0
                for c in row.findall(M + "c"):
                    ci, _ = _split_ref(c.get("r"))
                    if ci is None:
                        ci = next_col
                    next_col = ci + 1
                    t = c.get("t")
                    v = c.find(M + "v")
                    if t == "s":
                        try:
                            text = shared[int(v.text)]
                        except (TypeError, ValueError, IndexError, AttributeError):
                            text = ""
                    elif t == "inlineStr":
                        is_el = c.find(M + "is")
                        text = _string_item_text(is_el) if is_el is not None else ""
                    elif t == "b":
                        text = "VRAI" if (v is not None and v.text == "1") else "FAUX"
                    else:
                        text = v.text if (v is not None and v.text) else ""
                        if re.match(r"^-?\d+\.0$", text):
                            text = text[:-2]
                    if text:
                        raw_cols.add(ci)
                    text = text.replace("\r\n", "\n").replace("_x000D_", "").strip()
                    if text:
                        cells[ci] = text
                rows[rnum] = cells
                touched[rnum] = raw_cols
            merges = []
            mc = root.find(M + "mergeCells") if root is not None else None
            for m in (mc if mc is not None else []):
                ref = m.get("ref", "")
                if ":" in ref:
                    a, b = ref.split(":", 1)
                    c1, r1 = _split_ref(a)
                    c2, r2 = _split_ref(b)
                    if None not in (c1, r1, c2, r2):
                        merges.append((c1, r1, c2, r2))
            sheets.append((sh.get("name"), rows, merges, touched))
        return sheets


# ---------------------------------------------------------------------------
# docx reading
# ---------------------------------------------------------------------------

def _roman(n, upper):
    vals = [(1000, "m"), (900, "cm"), (500, "d"), (400, "cd"), (100, "c"), (90, "xc"),
            (50, "l"), (40, "xl"), (10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i")]
    out = ""
    for v, s in vals:
        while n >= v:
            out += s
            n -= v
    return out.upper() if upper else out


def _letter(n, upper):
    s = ""
    while n > 0:
        n, r = divmod(n - 1, 26)
        s = chr(97 + r) + s
    return s.upper() if upper else s


def _fmt_number(n, fmt):
    if fmt in ("decimal", "decimalZero", None, ""):
        return str(n) if fmt != "decimalZero" else "{:02d}".format(n)
    if fmt == "lowerLetter":
        return _letter(n, False)
    if fmt == "upperLetter":
        return _letter(n, True)
    if fmt == "lowerRoman":
        return _roman(n, False)
    if fmt == "upperRoman":
        return _roman(n, True)
    return str(n)


def _val(el, path):
    found = el.find(path) if el is not None else None
    return found.get(W + "val") if found is not None else None


class _Styles:
    def __init__(self, root):
        self.by_id = {}
        if root is None:
            return
        for st in root.findall(W + "style"):
            if st.get(W + "type") not in (None, "paragraph"):
                continue
            ppr = st.find(W + "pPr")
            self.by_id[st.get(W + "styleId")] = {
                "name": _val(st, W + "name") or st.get(W + "styleId") or "",
                "based_on": _val(st, W + "basedOn"),
                "outline": _val(ppr, W + "outlineLvl"),
                "num_id": _val(ppr, W + "numPr/" + W + "numId"),
                "ilvl": _val(ppr, W + "numPr/" + W + "ilvl"),
            }

    def resolve(self, style_id, key):
        seen = set()
        while style_id and style_id not in seen:
            seen.add(style_id)
            st = self.by_id.get(style_id)
            if st is None:
                return None
            if st.get(key) is not None:
                return st[key]
            style_id = st["based_on"]
        return None

    def name(self, style_id):
        st = self.by_id.get(style_id)
        return st["name"] if st else (style_id or "")

    def heading_level(self, style_id):
        """1-based heading level from the style name (heading N / Titre N) or its outline level."""
        seen = set()
        sid = style_id
        while sid and sid not in seen:
            seen.add(sid)
            st = self.by_id.get(sid)
            if st is None:
                break
            m = re.match(r"^(?:heading|titre)\s*(\d)$", st["name"].strip(), re.I)
            if m:
                return int(m.group(1))
            sid = st["based_on"]
        if style_id and style_id not in self.by_id:
            m = re.match(r"^(?:heading|titre)\s*(\d)$", style_id, re.I)
            if m:
                return int(m.group(1))
        outline = self.resolve(style_id, "outline")
        if outline is not None and outline.isdigit() and int(outline) < 9:
            return int(outline) + 1
        return None


class _Numbering:
    """Computes the number Word displays for a paragraph with automatic numbering."""

    def __init__(self, root):
        self.abstract = {}
        self.nums = {}
        self.counters = {}
        if root is None:
            return
        for an in root.findall(W + "abstractNum"):
            levels = {}
            for lvl in an.findall(W + "lvl"):
                start = _val(lvl, W + "start")
                levels[int(lvl.get(W + "ilvl", "0"))] = {
                    "start": int(start) if start and start.lstrip("-").isdigit() else 1,
                    "fmt": _val(lvl, W + "numFmt") or "decimal",
                    "text": _val(lvl, W + "lvlText") or "",
                    "pstyle": _val(lvl, W + "pStyle"),
                }
            self.abstract[an.get(W + "abstractNumId")] = levels
        for num in root.findall(W + "num"):
            overrides = {}
            for ov in num.findall(W + "lvlOverride"):
                so = _val(ov, W + "startOverride")
                if so and so.isdigit():
                    overrides[int(ov.get(W + "ilvl", "0"))] = int(so)
            self.nums[num.get(W + "numId")] = (_val(num, W + "abstractNumId"), overrides)

    def ilvl_for_style(self, num_id, style_id):
        abs_id, _ = self.nums.get(num_id, (None, {}))
        for ilvl, lvl in self.abstract.get(abs_id, {}).items():
            if lvl["pstyle"] and lvl["pstyle"] == style_id:
                return ilvl
        return None

    def next_number(self, num_id, ilvl):
        """Advance the counters and return (label, format) or (None, fmt) for a bullet."""
        if num_id in (None, "0") or num_id not in self.nums:
            return None, None
        abs_id, overrides = self.nums[num_id]
        levels = self.abstract.get(abs_id)
        if not levels or ilvl not in levels:
            return None, None
        # Word keeps one counter set per list instance; sharing it per
        # abstract definition matches how heading numbering behaves.
        counters = self.counters.setdefault(abs_id, {})
        for deeper in [k for k in counters if k > ilvl]:
            del counters[deeper]
        start = overrides.get(ilvl, levels[ilvl]["start"])
        counters[ilvl] = counters.get(ilvl, start - 1) + 1
        fmt = levels[ilvl]["fmt"]
        if fmt in ("bullet", "none"):
            return None, fmt
        label = levels[ilvl]["text"]

        def repl(m):
            k = int(m.group(1)) - 1
            lv = levels.get(k, {"start": 1, "fmt": "decimal"})
            value = counters.get(k, overrides.get(k, lv["start"]))
            return _fmt_number(value, lv["fmt"])

        return re.sub(r"%(\d)", repl, label), fmt


def _paragraph_text(p):
    parts = []
    for el in p.iter():
        tag = el.tag
        if tag == W + "t":
            parts.append(el.text or "")
        elif tag == W + "tab":
            parts.append(" ")
        elif tag in (W + "br", W + "cr"):
            parts.append("\n")
    return re.sub(r"[ \t]+", " ", "".join(parts)).strip()


def _iter_paragraphs(el):
    for child in el:
        if child.tag == "{%s}Fallback" % NS_MC:
            continue  # duplicate content of the mc:Choice branch
        if child.tag == W + "p":
            yield child
        else:
            for p in _iter_paragraphs(child):
                yield p


def read_docx_paragraphs(path):
    """Return the body paragraphs in order.

    Each item: {"text", "style", "heading_level" (int or None),
    "auto_number" (the label Word displays, or None), "list_fmt"}.
    Table-of-contents paragraphs (style "toc N" / "TM N") are skipped.
    """
    with _open(path) as z:
        doc = _xml(z, "word/document.xml")
        if doc is None:
            raise OoxmlError("word/document.xml absent : ce n'est pas un document Word")
        styles = _Styles(_xml(z, "word/styles.xml"))
        numbering = _Numbering(_xml(z, "word/numbering.xml"))
    body = doc.find(W + "body")
    out = []
    for p in _iter_paragraphs(body if body is not None else doc):
        ppr = p.find(W + "pPr")
        style_id = _val(ppr, W + "pStyle")
        style_name = styles.name(style_id)
        if re.match(r"^(toc|tm)\s*\d", style_name.strip(), re.I) or re.match(r"^(toc|tm)\s*\d", style_id or "", re.I):
            continue
        num_id = _val(ppr, W + "numPr/" + W + "numId")
        ilvl = _val(ppr, W + "numPr/" + W + "ilvl")
        if num_id is None:
            num_id = styles.resolve(style_id, "num_id")
            if ilvl is None:
                ilvl = styles.resolve(style_id, "ilvl")
            if num_id is not None and ilvl is None:
                found = numbering.ilvl_for_style(num_id, style_id)
                ilvl = str(found) if found is not None else None
        label, fmt = (None, None)
        if num_id is not None:
            label, fmt = numbering.next_number(num_id, int(ilvl) if ilvl and ilvl.isdigit() else 0)
        text = _paragraph_text(p)
        out.append({
            "text": text,
            "style": style_name,
            "heading_level": styles.heading_level(style_id),
            "auto_number": label,
            "list_fmt": fmt,
        })
    return out


# ---------------------------------------------------------------------------
# xlsx writing
# ---------------------------------------------------------------------------

_INVALID_XML = re.compile("[\x00-\x08\x0b\x0c\x0e-\x1f\ud800-\udfff\ufffe\uffff]")
MAX_CELL = 32767
TRUNCATED = " […] (texte tronqué : limite Excel de 32 767 caractères)"


def clean_text(text):
    """Drop the characters XML 1.0 cannot carry (control chars, lone surrogates, U+FFFE/FFFF)."""
    return _INVALID_XML.sub("", str(text))


def _x(text):
    return escape(clean_text(text), {'"': "&quot;"})


def _cell_text(value):
    text = clean_text(value)
    if len(text) > MAX_CELL:
        text = text[:MAX_CELL - len(TRUNCATED)] + TRUNCATED
    return text


class Style:
    """One cell look. Colours are RRGGBB hex strings."""

    def __init__(self, font_color, fill, bold=False, italic=False, size=10,
                 border=None, halign=None, valign="top", wrap=True, top_border=None):
        self.font = (bool(bold), bool(italic), size, font_color.upper())
        self.fill = fill.upper()
        self.border = (border.upper() if border else None, top_border)
        self.align = (halign, valign, bool(wrap))


class Sheet:
    def __init__(self, name):
        self.name = name
        self.widths = []
        self.rows = []          # [(cells [(value, Style)], height or None)]
        self.merges = []
        self.freeze = None      # (columns, rows)
        self.autofilter = None
        self.landscape = False
        self.print_title_rows = None
        self.pad_style = None   # style for the padding cells right of the table

    def add_row(self, cells, height=None):
        self.rows.append((cells, height))
        return len(self.rows)


class Workbook:
    def __init__(self):
        self.sheets = []
        self._fonts = []
        self._fills = []
        self._borders = []
        self._xfs = []
        self.default_style = None

    def add_sheet(self, name):
        sh = Sheet(name)
        self.sheets.append(sh)
        return sh

    # -- style registry ----------------------------------------------------
    @staticmethod
    def _index(lst, key):
        if key not in lst:
            lst.append(key)
        return lst.index(key)

    def _xf(self, style):
        f = self._index(self._fonts, style.font)
        fi = self._index(self._fills, style.fill) + 2   # 0 none, 1 gray125 are reserved
        b = self._index(self._borders, style.border) + 1  # 0 = no border
        return self._index(self._xfs, (f, fi, b, style.align))

    def _styles_xml(self):
        fonts = []
        for bold, italic, size, color in self._fonts:
            fonts.append("<font>{}{}<sz val=\"{}\"/><color rgb=\"FF{}\"/><name val=\"Calibri\"/><family val=\"2\"/></font>".format(
                "<b/>" if bold else "", "<i/>" if italic else "", size, color))
        fills = ['<fill><patternFill patternType="none"/></fill>', '<fill><patternFill patternType="gray125"/></fill>']
        for rgb in self._fills:
            fills.append('<fill><patternFill patternType="solid"><fgColor rgb="FF{0}"/><bgColor rgb="FF{0}"/></patternFill></fill>'.format(rgb))
        borders = ["<border><left/><right/><top/><bottom/><diagonal/></border>"]
        for color, top in self._borders:
            if color is None:
                borders.append("<border><left/><right/><top/><bottom/><diagonal/></border>")
                continue
            side = '<{0} style="thin"><color rgb="FF%s"/></{0}>' % color
            top_xml = '<top style="medium"><color rgb="FF{}"/></top>'.format(top.upper()) if top else side.format("top")
            borders.append("<border>{}{}{}{}<diagonal/></border>".format(
                side.format("left"), side.format("right"), top_xml, side.format("bottom")))
        xfs = []
        for f, fi, b, (h, v, wrap) in self._xfs:
            attrs = []
            if h:
                attrs.append('horizontal="{}"'.format(h))
            if v:
                attrs.append('vertical="{}"'.format(v))
            if wrap:
                attrs.append('wrapText="1"')
            xfs.append('<xf numFmtId="0" fontId="{}" fillId="{}" borderId="{}" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment {}/></xf>'.format(
                f, fi, b, " ".join(attrs)))
        return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
                '<styleSheet xmlns="{ns}">'
                '<fonts count="{nf}">{fonts}</fonts>'
                '<fills count="{nfi}">{fills}</fills>'
                '<borders count="{nb}">{borders}</borders>'
                '<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>'
                '<cellXfs count="{nx}">{xfs}</cellXfs>'
                '<cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles>'
                '</styleSheet>').format(ns=NS_MAIN, nf=len(fonts), fonts="".join(fonts),
                                        nfi=len(fills), fills="".join(fills), nb=len(borders),
                                        borders="".join(borders), nx=len(xfs), xfs="".join(xfs))

    # -- sheets --------------------------------------------------------------
    def _sheet_xml(self, sh, index):
        ncols = len(sh.widths)
        pad = 3 if sh.pad_style else 0
        rows_xml = []
        for ri, (cells, height) in enumerate(sh.rows, 1):
            out = []
            all_cells = list(cells) + [("", sh.pad_style)] * (ncols + pad - len(cells)) if sh.pad_style else list(cells)
            for ci, (value, style) in enumerate(all_cells):
                if style is None:
                    continue
                ref = "{}{}".format(col_letter(ci), ri)
                s = self._xf(style)
                if isinstance(value, bool):
                    value = "Oui" if value else ""
                if isinstance(value, (int, float)):
                    out.append('<c r="{}" s="{}"><v>{}</v></c>'.format(ref, s, value))
                elif value == "" or value is None:
                    out.append('<c r="{}" s="{}"/>'.format(ref, s))
                else:
                    out.append('<c r="{}" s="{}" t="inlineStr"><is><t xml:space="preserve">{}</t></is></c>'.format(
                        ref, s, escape(_cell_text(value))))
            ht = ' ht="{:g}" customHeight="1"'.format(height) if height else ""
            rows_xml.append('<row r="{}"{}>{}</row>'.format(ri, ht, "".join(out)))
        last_col = col_letter(max(ncols, 1) - 1)
        dim = "A1:{}{}".format(last_col, max(len(sh.rows), 1))
        if sh.freeze:
            fc, fr = sh.freeze
            top_left = "{}{}".format(col_letter(fc), fr + 1)
            pane = "bottomRight" if fc and fr else ("bottomLeft" if fr else "topRight")
            attrs = []
            if fc:
                attrs.append('xSplit="{}"'.format(fc))
            if fr:
                attrs.append('ySplit="{}"'.format(fr))
            view = ('<sheetView showGridLines="0" workbookViewId="0"{tab}><pane {a} topLeftCell="{tl}" activePane="{p}" state="frozen"/>'
                    '<selection pane="{p}" activeCell="{tl}" sqref="{tl}"/></sheetView>').format(
                        a=" ".join(attrs), tl=top_left, p=pane, tab=' tabSelected="1"' if index == 0 else "")
        else:
            view = '<sheetView showGridLines="0" workbookViewId="0"{}/>'.format(' tabSelected="1"' if index == 0 else "")
        cols = []
        for i, w in enumerate(sh.widths, 1):
            cols.append('<col min="{0}" max="{0}" width="{1:g}" customWidth="1"/>'.format(i, w))
        if sh.pad_style:
            cols.append('<col min="{}" max="{}" width="4" customWidth="1" style="{}"/>'.format(
                ncols + 1, ncols + pad, self._xf(sh.pad_style)))
        parts = [
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n',
            '<worksheet xmlns="{}" xmlns:r="{}">'.format(NS_MAIN, NS_REL),
            '<sheetPr><pageSetUpPr fitToPage="1"/></sheetPr>',
            '<dimension ref="{}"/>'.format(dim),
            "<sheetViews>{}</sheetViews>".format(view),
            '<sheetFormatPr defaultRowHeight="15"/>',
            "<cols>{}</cols>".format("".join(cols)) if cols else "",
            "<sheetData>{}</sheetData>".format("".join(rows_xml)),
        ]
        if sh.autofilter:
            parts.append('<autoFilter ref="{}"/>'.format(sh.autofilter))
        if sh.merges:
            parts.append('<mergeCells count="{}">{}</mergeCells>'.format(
                len(sh.merges), "".join('<mergeCell ref="{}"/>'.format(m) for m in sh.merges)))
        parts.append('<printOptions horizontalCentered="1"/>')
        parts.append('<pageMargins left="0.4" right="0.4" top="0.5" bottom="0.5" header="0.3" footer="0.3"/>')
        parts.append('<pageSetup paperSize="9" orientation="{}" fitToWidth="1" fitToHeight="0"/>'.format(
            "landscape" if sh.landscape else "portrait"))
        parts.append("<headerFooter><oddFooter>&amp;CPage &amp;P / &amp;N</oddFooter></headerFooter>")
        parts.append("</worksheet>")
        return "".join(parts)

    def save(self, path):
        if self.default_style is not None:
            self._xf(self.default_style)  # becomes cellXfs[0], the look of any unwritten cell
        sheet_xml =[self._sheet_xml(sh, i) for i, sh in enumerate(self.sheets)]
        styles = self._styles_xml()   # after the sheets: they register the styles
        defined = []
        for i, sh in enumerate(self.sheets):
            quoted = "'{}'".format(sh.name.replace("'", "''"))
            if sh.autofilter:
                a, b = sh.autofilter.split(":")
                ca, ra = _split_ref(a)
                cb, rb = _split_ref(b)
                defined.append('<definedName name="_xlnm._FilterDatabase" localSheetId="{}" hidden="1">{}!${}${}:${}${}</definedName>'.format(
                    i, _x(quoted), col_letter(ca), ra, col_letter(cb), rb))
            if sh.print_title_rows:
                defined.append('<definedName name="_xlnm.Print_Titles" localSheetId="{}">{}!${}:${}</definedName>'.format(
                    i, _x(quoted), sh.print_title_rows[0], sh.print_title_rows[1]))
        workbook = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
                    '<workbook xmlns="{}" xmlns:r="{}"><bookViews><workbookView activeTab="0"/></bookViews><sheets>{}</sheets>{}</workbook>').format(
                        NS_MAIN, NS_REL,
                        "".join('<sheet name="{}" sheetId="{}" r:id="rId{}"/>'.format(_x(sh.name), i, i)
                                for i, sh in enumerate(self.sheets, 1)),
                        "<definedNames>{}</definedNames>".format("".join(defined)) if defined else "")
        wb_rels = ['<Relationship Id="rId{0}" Type="{1}/worksheet" Target="worksheets/sheet{0}.xml"/>'.format(
            i, "http://schemas.openxmlformats.org/officeDocument/2006/relationships") for i in range(1, len(self.sheets) + 1)]
        wb_rels.append('<Relationship Id="rId{}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'.format(
            len(self.sheets) + 1))
        overrides = "".join(
            '<Override PartName="/xl/worksheets/sheet{}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'.format(i)
            for i in range(1, len(self.sheets) + 1))
        content_types = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
                         '<Types xmlns="{}">'
                         '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                         '<Default Extension="xml" ContentType="application/xml"/>'
                         '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
                         '<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>'
                         '{}</Types>').format(NS_CT, overrides)
        root_rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
                     '<Relationships xmlns="{}"><Relationship Id="rId1" '
                     'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" '
                     'Target="xl/workbook.xml"/></Relationships>').format(NS_PKG_REL)
        # written beside the target then renamed: never a half-written workbook
        folder = os.path.dirname(os.path.abspath(path))
        fd, tmp = tempfile.mkstemp(prefix="." + os.path.basename(path) + ".", suffix=".tmp", dir=folder)
        os.close(fd)
        try:
            self._write_zip(tmp, content_types, root_rels, workbook, wb_rels, styles, sheet_xml)
            os.replace(tmp, path)
        finally:
            if os.path.exists(tmp):
                os.remove(tmp)

    @staticmethod
    def _write_zip(path, content_types, root_rels, workbook, wb_rels, styles, sheet_xml):
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("[Content_Types].xml", content_types)
            z.writestr("_rels/.rels", root_rels)
            z.writestr("xl/workbook.xml", workbook)
            z.writestr("xl/_rels/workbook.xml.rels",
                       '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<Relationships xmlns="{}">{}</Relationships>'.format(
                           NS_PKG_REL, "".join(wb_rels)))
            z.writestr("xl/styles.xml", styles)
            for i, xml in enumerate(sheet_xml, 1):
                z.writestr("xl/worksheets/sheet{}.xml".format(i), xml)
