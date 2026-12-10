#!/usr/bin/env python3
"""Extract the requirements of a cahier des charges (CDC) as JSON.

Usage:
  cdc_extract.py <file> [--column <name|letter>] [--sheet <name>] [--no-split-lists]
                 [--output <file.json>]

stdout (or --output): {"source": str, "extraction": {...},
                       "requirements": [{"id": str, "section": str, "text": str}],
                       "ignored": [{"heading": str, "reason": str}],
                       "notes": [str]}
"ignored" lists every heading/chapter not turned into a requirement, with the
reason (also printed on stderr). A duplicated id is renamed « <id> (2) ». "notes" lists
the ordered lists split into requirements (see below).
stderr: progress and, on failure, a French reason (exit 1).

Supported formats
- .xlsx: first sheet (or --sheet). The requirement column is the first
  header containing « exigence », « fonctionnalité » or « besoin » (or
  --column, a header name or a column letter). The id comes from a column
  whose header contains « n° », « id », « réf » (also « numéro »,
  « identifiant », « référence »), else the spreadsheet row number. The
  section comes from a column headed « section », « chapitre », « domaine »,
  « thème », « rubrique », « catégorie », « famille » or « processus »
  (vertically merged cells are spread over their rows, a blank cell takes
  the section of the row above); else from band rows: a row holding a single
  filled cell outside the requirement column, or — when the sheet has
  neither id nor section column — a row filling only the requirement cell
  with a short text (at most 6 words, no final punctuation), followed by a
  row filling other cells, in a sheet where more than half of the rows
  carrying a requirement fill another column. Such bands, and rows without
  requirement text, are listed in "ignored". The header row is searched in
  the first 30 rows.
- .docx: requirements are numbered items. A paragraph is an item when it is
  a heading (style « heading N » / « Titre N », or an outline level) or when
  it starts with a multi-level number typed in the text (« 3.1.2 Libellé »)
  that is the strict next step after the current item: same depth + 1
  (3.2 -> 3.3), first child (3.2 -> 3.2.1), or a higher-level step whose
  later components are all 1 (3.2 -> 4.1, 3.2.4 -> 3.3; at the top level at
  most MAX_CHAPTER_JUMP (3) chapters, so 3.2 -> 6.1 is accepted). A jump is
  demoted back to text when the next typed number continues the sequence
  from before it. Anything else (« 1.5 million », « 3.5 jours », « 5.2
  millions », « 10.2 … » inside 3.2) stays body text and is listed in
  "ignored" (« numéro traité comme texte »). The reference of that step is
  always the last numbered item, never a label line (below). Paragraphs
  « Exigence N : … », « Exigence N. … » or « EX-N : … » (any upper-case code
  « XX-N » followed by « : »; « COVID-19 a changé … » stays text) are label
  lines: one requirement each (see the shared rules for their ids).
  Numbers come from Word's automatic numbering (numbering.xml, decimal
  levels; a label such as « Chapitre 3 » or « Article 3.1 - » gives 3 /
  3.1) or from the text itself (« 3.1 Titre », « 3.1. Titre »). A list
  numbered with letters or roman numerals stays body text (with its label);
  a heading numbered that way counts as an unnumbered heading.
  When the document has no number at all, headings are numbered from their
  levels (1, 1.1, 1.1.1). Table-of-contents paragraphs are skipped. A table
  of requirements inside a Word file is not read: save it as .xlsx.
- .md / .markdown / .txt (UTF-8, else Windows-1252): headings (#) with or
  without a typed number, and lines or list items starting with a
  multi-level number (« - 3.2.1 Texte »), under the same step rule, and
  « Exigence N : » / « EX-N : » label lines.

Rules shared by .docx and .md
- Each item's text is its title plus every following paragraph (lists
  included) up to the next item: a requirement is never re-split.
- An unnumbered heading below a numbered one is a requirement of its own,
  id « <parent>-<n> » (n = its rank among the parent's unnumbered
  sub-headings: 3.1-1, 3.1-2), section = the parent. An unnumbered heading
  outside any numbered item is ignored (reported, with the count of
  unnumbered paragraphs dropped after it).
- A top-level item with sub-items is a section, not a requirement (its
  introduction text is reported as not kept); a top-level heading without
  sub-items is a requirement when it has text (section = itself), ignored
  otherwise. A deeper item with sub-items and no text of its own is a
  section only. Text before the first item is ignored and reported once
  in "ignored" (« texte avant la première exigence »).
- A label line inside a numbered item is a child requirement of that item:
  id « <item id>-E<N> » for « Exigence N » (3.1-E1), « <item id>-<CODE> »
  for a code (3.1-EX-2), section = the item; each such item is listed in
  "notes". The item itself stays a requirement when it has text of its own
  (a typed line, or a heading with a body); a heading with nothing but
  labels is a section only. Outside any numbered item a label keeps its
  bare id (1, 2, EX-3) and has no section. Label lines never affect the
  jump look-ahead: when a jump is demoted, the labels met after it move to
  the item before it (3.1 / 4.1 / EX-1 : / 3.2 gives 3.1, 3.1-EX-1, 3.2).
  "notes" name the final ids, after duplicate renaming.
- section = the parent item, as « <number> <title> »; a top-level heading
  is its own section; a typed item without a parent has no section ("").
- Ordered lists (Word decimal numbering, or typed « N. » / « N) ») under a
  heading are split, one requirement per list item, id « <heading id>.<N> »
  (N = the list number as displayed), when they hold at least 2 items and
  more than half of the heading's paragraphs — except a list of at most 3
  items right after a sentence ending with « : », which completes that
  sentence. Each split is listed in "notes"; --no-split-lists keeps every
  heading whole. The heading keeps the text before the list as its own
  requirement (a top-level heading included); without such text it is a
  section only. Bullet lists never split. A document without any number
  numbers its headings from the highest heading level used (1, 2, 2.1).
"""

import sys

sys.dont_write_bytecode = True  # keep the projected skill copy free of __pycache__

import argparse
import json
import os
import re
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ooxml  # noqa: E402


class ExtractError(Exception):
    pass


def norm(text):
    text = unicodedata.normalize("NFKD", text or "")
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    return re.sub(r"\s+", " ", text.lower()).strip()


REQ_KEYWORDS = ("exigence", "fonctionnalite", "besoin")
ID_RE = re.compile(r"(^|[^a-z0-9])(n°|n º|no|num|numero|id|identifiant|ref|reference)([^a-z0-9]|$)")
SECTION_KEYWORDS = ("section", "chapitre", "domaine", "theme", "thematique", "rubrique",
                    "categorie", "famille", "processus")
HEADER_SCAN_ROWS = 30
BAND_MAX_WORDS = 6


def is_id_header(text):
    return bool(ID_RE.search(norm(text)))


def is_req_header(text):
    n = norm(text)
    return any(k in n for k in REQ_KEYWORDS) and not is_id_header(text)


def log(msg):
    sys.stderr.write(msg + "\n")


# ---------------------------------------------------------------------------
# xlsx
# ---------------------------------------------------------------------------

def extract_xlsx(path, column=None, sheet=None):
    try:
        sheets = _ooxml.read_xlsx(path)
    except _ooxml.OoxmlError as exc:
        raise ExtractError("Classeur illisible : {}".format(exc))
    if not sheets:
        raise ExtractError("Le classeur ne contient aucune feuille.")
    if sheet:
        chosen = [s for s in sheets if s[0] == sheet] or [s for s in sheets if norm(s[0]) == norm(sheet)]
        if not chosen:
            raise ExtractError("Feuille « {} » introuvable. Feuilles disponibles : {}.".format(
                sheet, ", ".join("« {} »".format(s[0]) for s in sheets)))
        name, rows, merges, touched = chosen[0]
    else:
        name, rows, merges, touched = sheets[0]
    order = sorted(rows)
    scan = [r for r in order[:HEADER_SCAN_ROWS] if rows[r]]

    header_row, req_col = None, None
    if column:
        target = norm(column)
        exact = [(r, c) for r in scan for c, v in sorted(rows[r].items()) if norm(v) == target]
        if exact:
            header_row, req_col = exact[0]
        elif re.match(r"^[A-Za-z]{1,3}$", column):
            req_col = _ooxml.col_index(column)
            keyword_rows = [r for r in scan if any(is_req_header(v) for v in rows[r].values())]
            if keyword_rows:
                header_row = keyword_rows[0]
            else:  # first row with several filled cells: skips a title row above the table
                wide = [r for r in scan if len(rows[r]) > 1]
                header_row = wide[0] if wide else (scan[0] if scan else None)
        else:
            partial = [(r, c) for r in scan for c, v in sorted(rows[r].items()) if target in norm(v)]
            if not partial:
                raise ExtractError("Colonne « {} » introuvable dans les {} premières lignes de la feuille « {} ».".format(
                    column, HEADER_SCAN_ROWS, name))
            header_row, req_col = partial[0]
    else:
        for r in scan:
            matches = [c for c, v in sorted(rows[r].items()) if is_req_header(v)]
            if matches:
                header_row, req_col = r, matches[0]
                if len(matches) > 1:
                    log("Plusieurs colonnes possibles : {} ; retenue : {}.".format(
                        ", ".join("{} (« {} »)".format(_ooxml.col_letter(c), rows[r][c]) for c in matches),
                        _ooxml.col_letter(req_col)))
                break
        if header_row is None:
            seen = scan[0] if scan else None
            heads = ", ".join("« {} »".format(v) for _, v in sorted(rows[seen].items())) if seen else "aucun"
            raise ExtractError(
                "Aucune colonne d'exigence trouvée dans la feuille « {} » (en-tête contenant « exigence », "
                "« fonctionnalité » ou « besoin »). Relancez avec --column <nom ou lettre>. "
                "Premiers en-têtes vus : {}.".format(name, heads))

    header = rows.get(header_row, {}) if header_row else {}
    id_col = next((c for c, v in sorted(header.items()) if c != req_col and is_id_header(v)), None)
    section_col = next((c for c, v in sorted(header.items())
                        if c not in (req_col, id_col) and any(k in norm(v) for k in SECTION_KEYWORDS)), None)
    log("Feuille « {} », ligne d'en-tête {} : exigence = colonne {}{}{}{}.".format(
        name, header_row, _ooxml.col_letter(req_col),
        " (« {} »)".format(header[req_col]) if req_col in header else "",
        ", n° = colonne {} (« {} »)".format(_ooxml.col_letter(id_col), header[id_col]) if id_col is not None else ", n° = numéro de ligne",
        ", section = colonne {} (« {} »)".format(_ooxml.col_letter(section_col), header[section_col]) if section_col is not None else ", section = lignes-bandeaux"))

    if section_col is not None:
        # a vertically merged section cell holds its value in the first row only
        for c1, r1, c2, r2 in merges:
            if c1 <= section_col <= c2 and r2 > r1:
                value = rows.get(r1, {}).get(c1)
                if value:
                    for r in range(r1, r2 + 1):
                        rows.setdefault(r, {}).setdefault(section_col, value)

    data_rows = [r for r in order if (not header_row or r > header_row) and rows[r]]
    bands = set()
    if id_col is None and section_col is None:
        # a heading typed in the requirement column: short, no final punctuation,
        # alone on its row, followed by a row filling other cells too — and only
        # in a sheet where more than half of all the rows carrying a requirement
        # text (band candidates included) fill another column
        def looks_like_band(pos):
            r = data_rows[pos]
            text = rows[r].get(req_col)
            if not text or touched.get(r) != {req_col} or pos + 1 >= len(data_rows):
                return False
            if len(text.split()) > BAND_MAX_WORDS or text.rstrip()[-1] in ".;:!?,":
                return False
            following = touched.get(data_rows[pos + 1], set())
            return req_col in following and len(following) > 1

        candidates = {data_rows[p] for p in range(len(data_rows)) if looks_like_band(p)}
        others = [r for r in data_rows if rows[r].get(req_col)]
        filled = [r for r in others if len(touched.get(r, ())) > 1]
        if candidates and others and len(filled) * 2 > len(others):
            bands = candidates

    requirements = []
    ignored = []
    band = ""
    header_text = norm(header.get(req_col, ""))
    for r in data_rows:
        cells = rows[r]
        text = cells.get(req_col)
        if text is None:
            if section_col is None and len(cells) == 1:
                band = next(iter(cells.values()))
            else:
                first = next(iter(cells.values()), "")
                ignored.append({"heading": "ligne {} : {}".format(r, first[:120]),
                                "reason": "ligne sans texte d'exigence"})
            continue
        if header_text and norm(text) == header_text:
            continue  # header repeated further down the sheet
        if r in bands:
            band = text
            ignored.append({"heading": "ligne {} : {}".format(r, text),
                            "reason": "interprété comme intitulé de section"})
            continue
        rid = cells.get(id_col) if id_col is not None else None
        if section_col is not None:
            section = cells.get(section_col) or band  # fill down a blank section cell
            band = section
        else:
            section = band
        requirements.append({"id": rid or str(r), "section": section or "", "text": text})
    info = {
        "format": "xlsx", "sheet": name, "header_row": header_row,
        "column": _ooxml.col_letter(req_col), "column_header": header.get(req_col, ""),
        "id_column": _ooxml.col_letter(id_col) if id_col is not None else None,
        "section_column": _ooxml.col_letter(section_col) if section_col is not None else None,
    }
    return requirements, info, ignored


# ---------------------------------------------------------------------------
# numbered documents (docx, md)
# ---------------------------------------------------------------------------

NUM = r"\d{1,3}(?:\.\d{1,3})*"
# A typed number may step forward by at most this many chapters (3.2 -> 6.1
# is a new item; « 10.2 … » inside 3.2 is text). Headings are never limited.
MAX_CHAPTER_JUMP = 3
HEADING_NUM_RE = re.compile(r"^({})[.)]?\s+(\S.*)$".format(NUM))
LINE_NUM_RE = re.compile(r"^(\d{1,3}(?:\.\d{1,3})+)\.?\s+([^\W\d_].*)$")
ORDERED_RE = re.compile(r"^(\d{1,3})[.)]\s+(\S.*)$")
# « Exigence 3 : … », « Exigence 3. … », « EX-3 : … », « REQ-12 : … ». A code needs
# its « : » — « COVID-19 a changé … » is prose, not a label.
EXIG_RE = re.compile(r"^exigences?\s*(?:n°|no\.?|#)?\s*(\d{1,4})\s*[:.]\s*(\S.*)$", re.I)
CODE_RE = re.compile(r"^([A-Z]{1,6}-\d{1,4})\s*:\s*(\S.*)$")
# A short ordered list right after a sentence ending with « : » completes that
# sentence: it is not split into requirements.
SUBLIST_MAX = 3


def label_entry(text):
    m = EXIG_RE.match(text) or CODE_RE.match(text)
    if m:
        return {"kind": "label", "number": m.group(1), "title": m.group(2).strip(), "text": text}
    return None


def ordered_body(text, number=None, item_text=None):
    """A body paragraph; ordered-list ones carry their number (list_num)."""
    if number is None:
        m = ORDERED_RE.match(text)
        if m:
            number, item_text = int(m.group(1)), m.group(2).strip()
    return {"kind": "body", "text": text, "list_num": number, "list_text": item_text}


def _step(number, ref):
    """How a typed number follows ref: "seq", "jump" or None (stays text).

    seq : same depth, last component + 1 (3.2 -> 3.3), or first child (3.2 -> 3.2.1).
    jump: a higher-level step whose later components are all 1
          (3.2 -> 4.1, 3.2.4 -> 3.3; at most MAX_CHAPTER_JUMP at the top level).
    """
    if ref is None:
        return "seq"
    try:
        new = [int(x) for x in number.split(".")]
        cur = [int(x) for x in ref["id"].split("-", 1)[0].split(".")]
    except ValueError:
        return "seq"  # the current item has no decimal number (« EX-3 »)
    if len(new) == len(cur) + 1 and new[:-1] == cur and new[-1] == 1:
        return "seq"
    if len(new) == len(cur) and new[:-1] == cur[:-1] and new[-1] == cur[-1] + 1:
        return "seq"
    for i, (a, b) in enumerate(zip(new, cur)):
        if a == b:
            continue
        limit = MAX_CHAPTER_JUMP if i == 0 else 1
        if not 1 <= a - b <= limit or any(x != 1 for x in new[i + 1:]):
            return None  # 3.2 -> 3.5, 3.2 -> 5.2, « 1.5 million »
        if len(new) == len(cur) and i == len(cur) - 1:
            return None  # same depth: only + 1 (handled above)
        return "jump"
    return None


def dedupe_ids(reqs):
    """Rename a duplicated id « <id> (2) », « <id> (3) »…"""
    seen = {}
    for r in reqs:
        n = seen.get(r["id"], 0) + 1
        seen[r["id"]] = n
        if n > 1:
            new_id = "{} ({})".format(r["id"], n)
            log("Numéro {} en double : renommé « {} ».".format(r["id"], new_id))
            r["id"] = new_id


def build_requirements(entries, split_lists=True):
    """Turn the paragraph stream of a .docx / .md into requirements.

    entries: {"kind": "item", "number": str|None, "title", "level": int|None}
             (a heading, or a paragraph numbered by Word's automatic numbering)
           | {"kind": "line", "number", "title", "text"} (a typed number at the
             start of a plain paragraph or list item)
           | {"kind": "label", "number", "title", "text"} (« Exigence 3 : … »)
           | {"kind": "body", "text", "list_num", "list_text"}
    Returns (requirements, ignored, notes).
    """
    ignored, notes = [], []
    has_numbers = any(e["kind"] in ("item", "line", "label") and e.get("number") for e in entries)
    unnumbered_levels = [e["level"] or 1 for e in entries if e["kind"] == "item" and not e["number"]]
    base_level = min(unnumbered_levels) if unnumbered_levels else 1
    items, by_id = [], {}
    current = None
    orphan = None   # the ignored unnumbered heading whose body is being skipped
    pending = None  # (jump item, item before the jump): checked against the next typed number
    preamble = None  # the paragraphs before the first item, reported once in ignored
    stack = []      # open headings: [(heading level, item)]
    counters = []   # heading numbering of a document that has no number at all

    def new_item(item_id, title, parent, level, heading, line_text=None):
        it = {"id": item_id, "title": title, "body": [], "parent": parent, "children": [],
              "derived": 0, "level": level, "heading": heading, "line_text": line_text,
              "label": False, "soft": False}
        if parent is not None:
            parent["children"].append(it)
        items.append(it)
        by_id.setdefault(item_id, it)
        return it

    def drop_item(it):
        items.remove(it)
        if it["parent"] is not None:
            it["parent"]["children"].remove(it)
        if by_id.get(it["id"]) is it:
            del by_id[it["id"]]

    def numeric_parent(number):
        parts = number.split(".")
        for k in range(len(parts) - 1, 0, -1):
            found = by_id.get(".".join(parts[:k]))
            if found is not None:
                return found
        return None

    def as_text(e, attach_to):
        where = " (rattaché à {})".format(attach_to["id"]) if attach_to is not None else " (non repris)"
        ignored.append({"heading": e["text"][:160], "reason": "numéro traité comme texte" + where})
        if attach_to is not None:
            attach_to["body"].append(ordered_body(e["text"]))

    def step_ref():
        """The last numbered item: a label item is never the reference of a typed number."""
        ref = current if current is not None else (items[-1] if items else None)
        if ref is not None and ref["label"]:
            ref = ref["parent"] or next((it for it in reversed(items) if not it["label"]), None)
        return ref

    def open_heading(level, it):
        while stack and stack[-1][0] >= level:
            stack.pop()
        stack.append((level, it))

    for e in entries:
        kind = e["kind"]
        if kind == "body":
            if current is not None and e["text"]:
                current["body"].append(e)
            elif orphan is not None and e["text"]:
                orphan["dropped"] += 1
            elif e["text"]:
                if preamble is None:
                    preamble = {"heading": e["text"][:160], "reason": "texte avant la première exigence : non repris",
                                "count": 0}
                    ignored.append(preamble)
                preamble["count"] += 1
            continue
        if kind == "label":
            anchor = current["parent"] if current is not None and current["label"] else current
            if anchor is not None:
                # inside a numbered item: a child requirement <item id>-E<n> / <item id>-<CODE>
                suffix = "E" + e["number"] if e["number"].isdigit() else e["number"]
                current = new_item("{}-{}".format(anchor["id"], suffix), e["title"], anchor, None, False, e["text"])
                current["soft"] = True
                current["suffix"] = suffix
            else:
                current = new_item(e["number"], e["title"], None, None, False, e["text"])
            current["label"] = True
            orphan = None  # a label leaves a pending jump look-ahead untouched
            continue
        if kind == "line":
            number = e["number"]
            ref = step_ref()
            step = _step(number, ref)
            if pending is not None:
                jumped, before = pending
                pending = None
                if step is None and _step(number, before) is not None:
                    # the sequence resumes from before the jump: the jump was text
                    for child in list(jumped["children"]):
                        # label lines met after the jump move to the item before it
                        if by_id.get(child["id"]) is child:
                            del by_id[child["id"]]
                        child["id"] = "{}-{}".format(before["id"], child["suffix"])
                        child["parent"] = before
                        before["children"].append(child)
                        by_id.setdefault(child["id"], child)
                    jumped["children"] = []
                    drop_item(jumped)
                    ignored.append({"heading": jumped["line_text"][:160],
                                    "reason": "numéro traité comme texte (rattaché à {} : la numérotation "
                                              "reprend ensuite à {})".format(before["id"], number)})
                    before["body"].append(ordered_body(jumped["line_text"]))
                    before["body"].extend(jumped["body"])
                    current = before
                    ref = step_ref()
                    step = _step(number, ref)
            if step is None:
                as_text(e, current)
                continue
            current = new_item(number, e["title"], numeric_parent(number), None, False, e["text"])
            orphan = None
            if step == "jump" and ref is not None:
                pending = (current, ref)
            continue
        level = e["level"]
        orphan, pending = None, None
        if e["number"]:
            current = new_item(e["number"], e["title"], numeric_parent(e["number"]), level, bool(level))
            if level:
                open_heading(level, current)
        elif not has_numbers:
            lvl = max(1, (level or base_level) - base_level + 1)
            del counters[lvl:]
            while len(counters) < lvl:
                counters.append(0)
            counters[lvl - 1] += 1
            number = ".".join(str(n or 1) for n in counters)
            current = new_item(number, e["title"], numeric_parent(number), lvl, True)
        else:
            lvl = level or 99
            while stack and stack[-1][0] >= lvl:
                stack.pop()
            if stack:
                # an unnumbered heading below a numbered one: <parent>-<n>
                parent = stack[-1][1]
                parent["derived"] += 1
                current = new_item("{}-{}".format(parent["id"], parent["derived"]), e["title"], parent, lvl, True)
                stack.append((lvl, current))
            else:
                orphan = {"heading": e["title"],
                          "reason": "titre non numéroté hors de la numérotation du document : ce titre n'est pas repris",
                          "dropped": 0}
                ignored.append(orphan)
                current = None

    for item in ignored:
        dropped = item.pop("dropped", 0)
        if dropped:
            item["reason"] += " ; les {} paragraphe(s) non numérotés qui le suivent non plus".format(dropped)

    if split_lists:
        # a heading whose text is mainly an ordered list: one requirement per list item
        for it in list(items):
            body = it["body"]
            idx = [k for k, b in enumerate(body) if b.get("list_num") is not None]
            if len(idx) < 2 or len(idx) * 2 <= len(body):
                continue
            first = idx[0]
            if first > 0 and body[first - 1]["text"].rstrip().endswith(":") and len(idx) <= SUBLIST_MAX:
                continue
            children, child = [], None
            for b in body[first:]:
                if b.get("list_num") is not None:
                    child = {"id": "{}.{}".format(it["id"], b["list_num"]), "title": b["list_text"], "body": [],
                             "parent": it, "children": [], "derived": 0, "level": None, "heading": False,
                             "line_text": b["text"], "label": False, "soft": True}
                    children.append(child)
                else:
                    child["body"].append(b)
            it["body"] = body[:first]
            it["children"] = children + it["children"]
            pos = items.index(it) + 1
            items[pos:pos] = children
            notes.append("liste numérotée sous « {} {} » découpée en {} exigences".format(
                it["id"], it["title"], len(children)))

    for item in ignored:
        count = item.pop("count", 0)
        if count > 1:
            item["reason"] += " ({} paragraphes)".format(count)

    nested = any(it["parent"] is not None for it in items)
    out, final = [], {}
    for it in items:
        label = "{} {}".format(it["id"], it["title"]).strip()
        parent = it["parent"]
        # children that only come from a split list or from label lines leave the item
        # its own text: it stays a requirement when it has any (a heading needs a body)
        keep = all(c["soft"] for c in it["children"]) and (it["body"] or not it["heading"])
        if it["children"] and not keep:
            if parent is None:
                reason = "chapitre découpé en sous-parties : il sert de section"
                if it["body"]:
                    reason += " ; son texte d'introduction n'est pas repris"
                ignored.append({"heading": label, "reason": reason})
                continue
            if not it["body"]:
                ignored.append({"heading": label, "reason": "titre sans texte propre : ses sous-parties sont reprises"})
                continue
        elif parent is None and nested and it["heading"] and not it["body"]:
            ignored.append({"heading": label, "reason": "chapitre sans contenu"})
            continue
        if parent is not None:
            section = "{} {}".format(parent["id"], parent["title"]).strip()
        else:
            # a top-level heading is its own section; a typed item without parent has none
            section = label if (nested and it["heading"]) else ""
        text = "\n".join([it["title"]] + [b["text"] for b in it["body"]]).strip()
        entry = {"id": it["id"], "section": section, "text": text}
        final[id(it)] = entry
        out.append(entry)
    dedupe_ids(out)
    for it in items:  # after renaming, so the notes name the final ids
        labels = [final[id(c)]["id"] for c in it["children"] if c["label"] and id(c) in final]
        if labels:
            notes.append("ligne(s) « Exigence N : » / « CODE : » dans « {} {} » reprise(s) comme exigences "
                         "distinctes : {}".format(it["id"], it["title"], ", ".join(labels)))
    return out, ignored, notes


def extract_docx(path, split_lists=True):
    try:
        paragraphs = _ooxml.read_docx_paragraphs(path)
    except _ooxml.OoxmlError as exc:
        raise ExtractError("Document Word illisible : {}".format(exc))
    entries = []
    auto = 0
    for p in paragraphs:
        text = p["text"]
        level = p["heading_level"]
        label = p["auto_number"]
        if not text:
            continue
        if label is not None:
            found = re.search(NUM, label)  # « 3.1 », « 3.1. », « Chapitre 3 », « Article 3.1 - »
            clean = found.group(0) if found else ""
            if clean and (level or "." in clean):
                entries.append({"kind": "item", "number": clean, "title": text, "level": level})
                auto += 1
                continue
            if not level:
                ordered = int(clean) if clean and p["list_fmt"] == "decimal" else None
                entries.append(ordered_body("{} {}".format(label.strip(), text), ordered, text if ordered else None))
                continue
        elif p["list_fmt"] == "bullet" and not level:
            entries.append({"kind": "body", "text": "- " + text})
            continue
        lab = None if level else label_entry(text)
        if lab:
            entries.append(lab)
            continue
        m = (HEADING_NUM_RE if level else LINE_NUM_RE).match(text)
        if m and level:
            entries.append({"kind": "item", "number": m.group(1).rstrip("."), "title": m.group(2).strip(), "level": level})
        elif m:
            entries.append({"kind": "line", "number": m.group(1), "title": m.group(2).strip(), "text": text})
        elif level:
            entries.append({"kind": "item", "number": None, "title": text, "level": level})
        else:
            entries.append(ordered_body(text))
    log("{} paragraphe(s) lus, {} numéro(s) de la numérotation automatique Word.".format(len(paragraphs), auto))
    reqs, ignored, notes = build_requirements(entries, split_lists)
    return reqs, {"format": "docx"}, ignored, notes


def extract_md(path, split_lists=True):
    with open(path, "rb") as f:
        raw = f.read()
    for encoding in ("utf-8-sig", "cp1252"):
        try:
            content = raw.decode(encoding)
            break
        except UnicodeDecodeError:
            continue
    else:
        raise ExtractError("Encodage du fichier non reconnu : enregistrez le fichier en UTF-8 puis relancez.")
    if encoding == "cp1252":
        log("Fichier lu en Windows-1252 (pas en UTF-8).")
    lines = content.splitlines()
    entries = []
    fence = None
    for line in lines:
        stripped = line.strip()
        fm = re.match(r"^(`{3,}|~{3,})", stripped)
        if fm:
            if fence is None:
                fence = fm.group(1)[0]
            elif stripped.startswith(fence * 3):
                fence = None
            continue
        if fence is not None or not stripped:
            continue
        hm = re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", stripped)
        if hm:
            level, title = len(hm.group(1)), hm.group(2)
            nm = HEADING_NUM_RE.match(title)
            if nm:
                entries.append({"kind": "item", "number": nm.group(1).rstrip("."), "title": nm.group(2).strip(), "level": level})
            else:
                entries.append({"kind": "item", "number": None, "title": title, "level": level})
            continue
        lm = re.match(r"^(?:[-*+]\s+)?(.*)$", stripped)
        lab = label_entry(lm.group(1))
        nm = LINE_NUM_RE.match(lm.group(1))
        if lab:
            entries.append(lab)
        elif nm:
            entries.append({"kind": "line", "number": nm.group(1), "title": nm.group(2).strip(), "text": stripped})
        else:
            entries.append(ordered_body(stripped))
    reqs, ignored, notes = build_requirements(entries, split_lists)
    return reqs, {"format": "md"}, ignored, notes


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Extrait les exigences d'un cahier des charges (xlsx, docx, md).")
    parser.add_argument("file")
    parser.add_argument("--column", help="colonne des exigences (xlsx) : nom d'en-tête ou lettre")
    parser.add_argument("--sheet", help="feuille à lire (xlsx), sinon la première")
    parser.add_argument("--no-split-lists", action="store_true",
                        help="ne découpe pas une liste numérotée sous un titre : le titre reste une seule exigence")
    parser.add_argument("--output", "-o", help="écrit le JSON dans ce fichier (UTF-8) au lieu de stdout")
    args = parser.parse_args(argv)

    try:
        if not os.path.isfile(args.file):
            raise ExtractError("Fichier introuvable : {}".format(args.file))
        ext = os.path.splitext(args.file)[1].lower()
        if ext in (".xls", ".doc", ".odt", ".ods"):
            raise ExtractError("Format {} non pris en charge : enregistrez le fichier en {} puis relancez.".format(
                ext, ".xlsx" if ext in (".xls", ".ods") else ".docx"))
        if ext == ".xlsx":
            reqs, info, ignored = extract_xlsx(args.file, args.column, args.sheet)
            notes = []
        elif ext == ".docx":
            reqs, info, ignored, notes = extract_docx(args.file, not args.no_split_lists)
        elif ext in (".md", ".markdown", ".txt"):
            reqs, info, ignored, notes = extract_md(args.file, not args.no_split_lists)
        else:
            raise ExtractError("Format non pris en charge : {} (attendu : .xlsx, .docx ou .md).".format(ext or "sans extension"))
        if not reqs:
            raise ExtractError("Aucune exigence trouvée dans {}. Vérifiez la numérotation des titres ou, pour un "
                               "tableur, la colonne choisie (--column).".format(args.file))
    except ExtractError as exc:
        log(str(exc))
        return 1
    log("{} exigence(s) extraite(s).".format(len(reqs)))
    dedupe_ids(reqs)
    for item in ignored:
        log("Ignoré : « {} » — {}.".format(item["heading"], item["reason"]))
    for note in notes:
        hint = " (--no-split-lists pour garder le titre entier)" if note.startswith("liste numérotée") else ""
        log("Note : {}{}.".format(note, hint))
    payload = json.dumps({"source": args.file, "extraction": info, "requirements": reqs, "ignored": ignored,
                          "notes": notes},
                         ensure_ascii=False, indent=2)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(payload + "\n")
        log("JSON écrit : {}".format(args.output))
    else:
        sys.stdout.write(payload + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
