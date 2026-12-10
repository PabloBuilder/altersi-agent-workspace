#!/usr/bin/env python3
"""Write the GO / NO GO coverage workbook (and optionally Markdown) of a CDC.

Usage:
  cdc_xlsx.py <verdicts.json> <out.xlsx> [--md <out.md>]

verdicts.json:
  {"titre", "aos_version", "date",
   "requirements": [{"id", "section", "text", "verdict", "module", "couvert",
                     "explication", "preuves": [str], "confiance",
                     "licence_enterprise": bool}]}
  verdict   ∈ GO | GO sous réserve | NO GO | Hors logiciel
  confiance ∈ élevée | moyenne | faible

Refuses (exit 1, nothing written) when a GO / GO sous réserve / NO GO row has
no proof: every verdict on the software must cite a code location or an
opened documentation page. « Hors logiciel » needs none.

The workbook: sheet « Synthèse » (title, AOS version, date, legend, counts per
section × verdict, the NO GO list), sheet « Détail » (one band row per
section, one row per requirement). Every cell carries an explicit white (or
verdict) fill and an explicit text colour, so it reads the same in a dark
theme; A4, fit to width, header row frozen and repeated on every page.
"""

import sys

sys.dont_write_bytecode = True  # keep the projected skill copy free of __pycache__

import argparse
import json
import math
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _ooxml import Style, Workbook, clean_text, col_letter  # noqa: E402

VERDICTS = ["GO", "GO sous réserve", "NO GO", "Hors logiciel"]
CONFIANCES = ["élevée", "moyenne", "faible"]
NEEDS_PROOF = {"GO", "GO sous réserve", "NO GO"}

LEGEND = {
    "GO": "Le standard AOS couvre l'exigence telle quelle, par paramétrage au plus.",
    "GO sous réserve": "Le standard couvre l'essentiel ; un écart, un paramétrage lourd, une licence "
                       "Enterprise ou un point à confirmer avec le client subsiste (voir l'explication).",
    "NO GO": "Le standard ne couvre pas l'exigence : il faut un développement spécifique ou un autre outil.",
    "Hors logiciel": "L'exigence ne porte pas sur le logiciel (prestation, organisation, matériel, contrat).",
}

NAVY, WHITE, INK, GREY, BAND = "1F3864", "FFFFFF", "1F1F1F", "595959", "D9E1F2"
BORDER = "BFBFBF"
VERDICT_COLORS = {  # fill, font
    "GO": ("C6EFCE", "006100"),
    "GO sous réserve": ("FFEB9C", "7F6000"),
    "NO GO": ("FFC7CE", "9C0006"),
    "Hors logiciel": ("E7E6E6", "404040"),
}

DETAIL_COLUMNS = [
    ("N°", 8), ("Exigence", 42), ("Verdict", 13), ("Couvert", 9), ("Module AOS", 16),
    ("Ce que fait AOS / ce qui manque", 52), ("Preuves", 38), ("Confiance", 10), ("Licence Enterprise", 11),
]
SUMMARY_WIDTHS = [58, 11, 15, 11, 13, 10]

S_DEFAULT = Style(INK, WHITE, wrap=False, valign=None)
S_PAD = Style(INK, WHITE, wrap=False, valign=None)
S_TITLE = Style(NAVY, WHITE, bold=True, size=14, valign="center", wrap=False)
S_SUBTITLE = Style(GREY, WHITE, italic=True, size=10, valign="center", wrap=False)
S_NOTE = Style(GREY, WHITE, italic=True, size=9)
S_H2 = Style(NAVY, WHITE, bold=True, size=12, valign="center", wrap=False)
S_HEAD = Style(WHITE, NAVY, bold=True, border=BORDER, halign="left", valign="center")
S_HEAD_C = Style(WHITE, NAVY, bold=True, border=BORDER, halign="center", valign="center")
S_BAND = Style(NAVY, BAND, bold=True, size=11, valign="center", wrap=False)
S_BODY = Style(INK, WHITE, border=BORDER)
S_BODY_PLAIN = Style(INK, WHITE)
S_BODY_C = Style(INK, WHITE, border=BORDER, halign="center")
S_ID = Style(INK, WHITE, bold=True, border=BORDER, halign="center")
S_ZERO = Style("A6A6A6", WHITE, border=BORDER, halign="center")
S_TOTAL_LABEL = Style(INK, WHITE, bold=True, border=BORDER, top_border=NAVY)
S_TOTAL_C = Style(INK, WHITE, bold=True, border=BORDER, halign="center", top_border=NAVY)
S_VERDICT = {v: Style(font, fill, bold=True, border=BORDER, halign="center") for v, (fill, font) in VERDICT_COLORS.items()}
S_VERDICT_SOFT = {v: Style(INK, fill, border=BORDER, halign="center") for v, (fill, _) in VERDICT_COLORS.items()}
S_VERDICT_TOTAL = {v: Style(font, fill, bold=True, border=BORDER, halign="center", top_border=NAVY)
                   for v, (fill, font) in VERDICT_COLORS.items()}


class VerdictError(Exception):
    pass


def log(msg):
    sys.stderr.write(msg + "\n")


# ---------------------------------------------------------------------------
# validation
# ---------------------------------------------------------------------------

def load(path):
    try:
        with open(path, encoding="utf-8-sig") as f:
            doc = json.load(f)
    except OSError as exc:
        raise VerdictError("Fichier de verdicts illisible : {}".format(exc))
    except ValueError as exc:
        raise VerdictError("JSON invalide dans {} : {}".format(path, exc))
    if not isinstance(doc, dict):
        raise VerdictError("Le fichier de verdicts doit contenir un objet JSON.")
    errors = []
    for key in ("titre", "aos_version"):
        if not str(doc.get(key) or "").strip():
            errors.append("champ « {} » manquant".format(key))
    reqs = doc.get("requirements")
    if not isinstance(reqs, list) or not reqs:
        errors.append("liste « requirements » vide ou absente")
        reqs = []
    clean = []
    for i, r in enumerate(reqs, 1):
        if not isinstance(r, dict):
            errors.append("exigence n°{} : objet attendu".format(i))
            continue
        rid = str(r.get("id") or "").strip()
        label = rid or "n°{}".format(i)
        if not rid:
            errors.append("exigence n°{} : « id » manquant".format(i))
        if not str(r.get("text") or "").strip():
            errors.append("{} : « text » manquant".format(label))
        verdict = r.get("verdict")
        if verdict not in VERDICTS:
            errors.append("{} : verdict « {} » inconnu (attendu : {})".format(label, verdict, ", ".join(VERDICTS)))
        confiance = r.get("confiance")
        if confiance not in CONFIANCES:
            errors.append("{} : confiance « {} » inconnue (attendu : {})".format(label, confiance, ", ".join(CONFIANCES)))
        preuves = r.get("preuves") or []
        if isinstance(preuves, str):
            preuves = [preuves]
        if not isinstance(preuves, list):
            errors.append("{} : « preuves » doit être une liste".format(label))
            preuves = []
        def txt(key):
            return clean_text(r.get(key) or "").strip()

        clean.append({
            "id": clean_text(rid), "section": txt("section"), "text": txt("text"),
            "verdict": verdict, "module": txt("module"), "couvert": txt("couvert"), "explication": txt("explication"),
            "preuves": [clean_text(p).strip() for p in preuves if clean_text(p).strip()],
            "confiance": confiance, "licence_enterprise": bool(r.get("licence_enterprise")),
        })
    counts_by_id = {}
    for r in clean:
        if r["id"]:
            counts_by_id[r["id"]] = counts_by_id.get(r["id"], 0) + 1
    doubles = [i for i, n in counts_by_id.items() if n > 1]
    if doubles:
        errors.append("n° en double : {} (chaque exigence doit avoir un n° unique)".format(", ".join(doubles)))
    if errors:
        shown = errors[:25]
        more = "" if len(errors) <= 25 else "\n  … et {} autre(s)".format(len(errors) - 25)
        raise VerdictError("Fichier de verdicts incorrect :\n  - " + "\n  - ".join(shown) + more)
    missing = [r["id"] for r in clean if r["verdict"] in NEEDS_PROOF and not r["preuves"]]
    if missing:
        raise VerdictError(
            "Refus : preuve manquante pour {} exigence(s) : {}. Chaque verdict GO, GO sous réserve ou NO GO "
            "doit citer un emplacement du code AOS (aos/<module>/<version>/…:ligne) ou une page de "
            "documentation ouverte.".format(len(missing), ", ".join(missing)))
    return {"titre": clean_text(doc["titre"]).strip(), "aos_version": clean_text(doc["aos_version"]).strip(),
            "date": clean_text(doc.get("date") or "").strip(), "requirements": clean}


# ---------------------------------------------------------------------------
# workbook
# ---------------------------------------------------------------------------

def sections_in_order(reqs):
    order = []
    for r in reqs:
        name = r["section"] or "(sans section)"
        if name not in order:
            order.append(name)
    return order


def counts(reqs):
    table = {}
    for r in reqs:
        row = table.setdefault(r["section"] or "(sans section)", dict.fromkeys(VERDICTS, 0))
        row[r["verdict"]] += 1
    total = dict.fromkeys(VERDICTS, 0)
    for row in table.values():
        for v in VERDICTS:
            total[v] += row[v]
    return table, total


def lines(text, width):
    per_line = max(1, int(width * 1.15))
    return sum(max(1, math.ceil(len(par) / per_line)) for par in str(text).split("\n"))


def height(cells_with_widths, minimum=15.0):
    n = max([lines(t, w) for t, w in cells_with_widths if t] or [1])
    return max(minimum, round(13.0 * n + 4, 1))


def first_line(text):
    return text.split("\n", 1)[0].strip()


def build_summary(wb, doc):
    sh = wb.add_sheet("Synthèse")
    sh.widths = SUMMARY_WIDTHS
    sh.pad_style = S_PAD
    ncol = len(SUMMARY_WIDTHS)
    last = col_letter(ncol - 1)
    full = sum(SUMMARY_WIDTHS)
    rest = sum(SUMMARY_WIDTHS[1:])

    def merged_row(value, style, h=None):
        r = sh.add_row([(value, style)] + [("", style)] * (ncol - 1), h)
        sh.merges.append("A{0}:{1}{0}".format(r, last))
        return r

    def blank():
        sh.add_row([("", S_PAD)] * ncol)

    reqs = doc["requirements"]
    merged_row(doc["titre"], S_TITLE, 24)
    sub = "Version AOS {}".format(doc["aos_version"]) + (" · analyse du {}".format(doc["date"]) if doc["date"] else "")
    sub += " · {} exigence(s)".format(len(reqs))
    merged_row(sub, S_SUBTITLE, 18)
    blank()

    r = sh.add_row([("Verdict", S_HEAD_C), ("Signification", S_HEAD)] + [("", S_HEAD)] * (ncol - 2), 20)
    sh.merges.append("B{0}:{1}{0}".format(r, last))
    for v in VERDICTS:
        r = sh.add_row([(v, S_VERDICT[v]), (LEGEND[v], S_BODY)] + [("", S_BODY)] * (ncol - 2),
                       height([(LEGEND[v], rest)]))
        sh.merges.append("B{0}:{1}{0}".format(r, last))
    blank()

    sh.add_row([("Section", S_HEAD)] + [(v, S_HEAD_C) for v in VERDICTS] + [("Total", S_HEAD_C)], 30)
    table, total = counts(reqs)
    for name in sections_in_order(reqs):
        row = table[name]
        cells = [(name, S_BODY)]
        for v in VERDICTS:
            cells.append((row[v], S_VERDICT[v] if row[v] else S_ZERO))
        cells.append((sum(row.values()), S_ID))
        sh.add_row(cells, height([(name, SUMMARY_WIDTHS[0])]))
    cells = [("Total", S_TOTAL_LABEL)]
    for v in VERDICTS:
        cells.append((total[v], S_VERDICT_TOTAL[v]))
    cells.append((sum(total.values()), S_TOTAL_C))
    sh.add_row(cells, 18)
    blank()

    merged_row("Exigences NO GO", S_H2, 20)
    no_go = [r for r in reqs if r["verdict"] == "NO GO"]
    if not no_go:
        merged_row("Aucune exigence NO GO.", S_BODY_PLAIN)
    for r in no_go:
        line = "{} — {}".format(r["id"], first_line(r["text"]))
        if r["explication"]:
            line += " : " + r["explication"]
        merged_row(line, S_BODY_PLAIN, height([(line, full)]))
    enterprise = [r for r in reqs if r["licence_enterprise"]]
    if enterprise:
        blank()
        merged_row("Couvertes seulement avec une licence Enterprise", S_H2, 20)
        for r in enterprise:
            line = "{} — {}".format(r["id"], first_line(r["text"])) + (" ({})".format(r["module"]) if r["module"] else "")
            merged_row(line, S_BODY_PLAIN, height([(line, full)]))
    blank()
    note = ("Chaque verdict GO, GO sous réserve ou NO GO s'appuie sur une preuve (emplacement dans le code "
            "AOS {} ou page de documentation consultée) : voir la feuille « Détail ».").format(doc["aos_version"])
    merged_row(note, S_NOTE, height([(note, full)]))
    return sh


def build_detail(wb, doc):
    sh = wb.add_sheet("Détail")
    sh.widths = [w for _, w in DETAIL_COLUMNS]
    sh.pad_style = S_PAD
    sh.freeze = (2, 1)
    sh.landscape = True
    sh.print_title_rows = (1, 1)
    ncol = len(DETAIL_COLUMNS)
    last = col_letter(ncol - 1)
    centered = {"N°", "Verdict", "Couvert", "Confiance", "Licence Enterprise"}
    sh.add_row([(name, S_HEAD_C if name in centered else S_HEAD) for name, _ in DETAIL_COLUMNS], 30)
    current = None
    for r in doc["requirements"]:
        section = r["section"] or "(sans section)"
        if section != current:
            current = section
            row = sh.add_row([(section, S_BAND)] + [("", S_BAND)] * (ncol - 1), 20)
            sh.merges.append("A{0}:{1}{0}".format(row, last))
        v = r["verdict"]
        values = [
            (r["id"], S_ID), (r["text"], S_BODY), (v, S_VERDICT[v]),
            (r["couvert"], S_VERDICT_SOFT[v]), (r["module"], S_BODY), (r["explication"], S_BODY),
            ("\n".join(r["preuves"]), S_BODY), (r["confiance"], S_BODY_C),
            ("Oui" if r["licence_enterprise"] else "", S_BODY_C),
        ]
        h = height([(val, w) for (val, _), (_, w) in zip(values, DETAIL_COLUMNS)])
        sh.add_row(values, h)
    sh.autofilter = "A1:{}{}".format(last, len(sh.rows))
    return sh


def write_xlsx(doc, out):
    wb = Workbook()
    wb.default_style = S_DEFAULT
    build_summary(wb, doc)
    build_detail(wb, doc)
    wb.save(out)


# ---------------------------------------------------------------------------
# markdown
# ---------------------------------------------------------------------------

def md_cell(text):
    return str(text).replace("\\", "\\\\").replace("|", "\\|").replace("\r", "").replace("\n", "<br>").strip()


def write_md(doc, out):
    reqs = doc["requirements"]
    table, total = counts(reqs)
    lines_out = ["# {}".format(doc["titre"]), ""]
    sub = "Version AOS {}".format(doc["aos_version"]) + (" · analyse du {}".format(doc["date"]) if doc["date"] else "")
    lines_out += [sub + " · {} exigence(s)".format(len(reqs)), "", "## Synthèse", "",
                  "| Section | " + " | ".join(VERDICTS) + " | Total |",
                  "|---|" + "---:|" * (len(VERDICTS) + 1)]
    for name in sections_in_order(reqs):
        row = table[name]
        lines_out.append("| {} | {} | {} |".format(md_cell(name), " | ".join(str(row[v]) for v in VERDICTS), sum(row.values())))
    lines_out.append("| Total | {} | {} |".format(" | ".join(str(total[v]) for v in VERDICTS), sum(total.values())))
    lines_out += ["", "Légende :", ""]
    lines_out += ["- **{}** : {}".format(v, LEGEND[v]) for v in VERDICTS]
    lines_out += ["", "## Exigences NO GO", ""]
    no_go = [r for r in reqs if r["verdict"] == "NO GO"]
    if not no_go:
        lines_out.append("Aucune exigence NO GO.")
    for r in no_go:
        lines_out.append("- **{}** — {}{}".format(r["id"], first_line(r["text"]),
                                                  " : " + r["explication"].replace("\n", " ") if r["explication"] else ""))
    lines_out += ["", "## Détail"]
    header = "| " + " | ".join(name for name, _ in DETAIL_COLUMNS) + " |"
    sep = "|" + "---|" * len(DETAIL_COLUMNS)
    current = None
    for r in reqs:
        section = r["section"] or "(sans section)"
        if section != current:
            current = section
            lines_out += ["", "### {}".format(section), "", header, sep]
        lines_out.append("| " + " | ".join(md_cell(x) for x in [
            r["id"], r["text"], r["verdict"], r["couvert"], r["module"], r["explication"],
            "\n".join(r["preuves"]), r["confiance"], "Oui" if r["licence_enterprise"] else ""]) + " |")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines_out) + "\n")


def main(argv=None):
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Écrit le classeur GO / NO GO d'un cahier des charges.")
    parser.add_argument("verdicts")
    parser.add_argument("out")
    parser.add_argument("--md", help="écrit aussi le tableau en Markdown dans ce fichier")
    args = parser.parse_args(argv)
    try:
        doc = load(args.verdicts)
        for target in [args.out] + ([args.md] if args.md else []):
            parent = os.path.dirname(os.path.abspath(target))
            if not os.path.isdir(parent):
                raise VerdictError("Dossier de sortie introuvable : {}".format(parent))
        for target, writer in [(args.out, write_xlsx)] + ([(args.md, write_md)] if args.md else []):
            try:
                writer(doc, target)
            except PermissionError:
                raise VerdictError("Impossible d'écrire {} : fichier ouvert dans un autre programme (Excel ?) "
                                   "ou dossier protégé en écriture.".format(target))
    except VerdictError as exc:
        log(str(exc))
        return 1
    table, total = counts(doc["requirements"])
    log("Classeur écrit : {} ({}).".format(args.out, ", ".join("{} {}".format(total[v], v) for v in VERDICTS)))
    if args.md:
        log("Markdown écrit : {}".format(args.md))
    return 0


if __name__ == "__main__":
    sys.exit(main())
