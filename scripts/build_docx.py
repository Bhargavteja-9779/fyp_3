#!/usr/bin/env python3
"""Build manuscript/Final_Manuscript.docx from manuscript/manuscript_rendered.md (K.3).
Single-spaced, continuous line numbers, page numbers, editable Word tables, figures after legends."""
import re
from pathlib import Path
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Inches

ROOT = Path(__file__).resolve().parents[1]
M = ROOT / "manuscript"
FIG = {f"Figure {i}.": p for i, p in enumerate(sorted((ROOT / "figures").glob("Fig[0-9]*.png"), key=lambda x: int(re.search(r"Fig(\d+)", x.name).group(1))), 1)}


def add_runs(par, text):
    for part in re.split(r"(\*\*[^*]+\*\*)", text):
        if part.startswith("**") and part.endswith("**"):
            par.add_run(part[2:-2]).bold = True
        elif part:
            par.add_run(part)


def line_numbers(doc):
    sect = doc.sections[0]._sectPr
    ln = OxmlElement("w:lnNumType"); ln.set(qn("w:countBy"), "1"); ln.set(qn("w:restart"), "continuous"); ln.set(qn("w:distance"), "360")
    sect.append(ln)


def page_numbers(doc):
    p = doc.sections[0].footer.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run()
    for kind, txt in (("begin", None), (None, "PAGE"), ("end", None)):
        if kind:
            e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), kind); r._r.append(e)
        else:
            e = OxmlElement("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = txt; r._r.append(e)


def table(doc, lines):
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines if not re.match(r"^\|?\s*:?-{3,}", l.strip())]
    ncol = max(len(r) for r in rows)
    t = doc.add_table(rows=len(rows), cols=ncol); t.style = "Table Grid"
    for i, r in enumerate(rows):
        for j in range(ncol):
            cell = t.cell(i, j); cell.text = r[j] if j < len(r) else ""
            for p in cell.paragraphs:
                for run in p.runs:
                    run.font.size = Pt(7.5); run.bold = (i == 0)
    doc.add_paragraph()


def main():
    md = (M / "manuscript_rendered.md").read_text().splitlines()
    doc = Document()
    st = doc.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(11)
    st.paragraph_format.space_after = Pt(4); st.paragraph_format.line_spacing = 1.0
    line_numbers(doc); page_numbers(doc)
    i = 0
    while i < len(md):
        l = md[i]
        if l.startswith("|"):
            blk = []
            while i < len(md) and md[i].startswith("|"):
                blk.append(md[i]); i += 1
            table(doc, blk); continue
        if l.startswith("# "):
            h = doc.add_heading(l[2:], level=0)
        elif l.startswith("### "):
            doc.add_heading(l[4:], level=2)
        elif l.startswith("## "):
            doc.add_heading(l[3:], level=1)
        elif l.strip():
            par = doc.add_paragraph(); add_runs(par, l)
            m = re.match(r"\*\*(Figure \d+\.)\*\*", l)
            if m and m.group(1) in FIG:
                doc.add_picture(str(FIG[m.group(1)]), width=Inches(6.0))
        i += 1
    out = M / "Final_Manuscript.docx"; doc.save(out); print("written", out)


if __name__ == "__main__":
    main()
