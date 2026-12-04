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
                alt = re.sub(r"\*\*", "", l)  # R00-10: alt text = figure legend
                for dp in doc.paragraphs[-1]._p.iter(qn("wp:docPr")):
                    dp.set("descr", alt[:1000]); dp.set("title", m.group(1))
        i += 1
    out = M / "Final_Manuscript.docx"; doc.save(out); print("written", out)


def supplement():
    """Supplementary_Material.docx: SM1 + Tables S1-S11 + Figure S1 (R00-4)."""
    import subprocess
    pdf = M / "Final_Manuscript.pdf"
    txt = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True).stdout if pdf.exists() else ""
    def line_of(head):
        for l in txt.splitlines():
            mm = re.match(r"\s*(\d+)\s+(.*)", l)
            if mm and mm.group(2).strip().startswith(head):
                return mm.group(1)
        return "?"
    heads = {"Abstract": "Abstract", "1 Introduction": "1 Introduction", "2.1": "2.1 Design", "2.2": "2.2 Estimand", "2.3": "2.3 Partial",
             "2.4": "2.4 Uncertainty", "2.6": "2.6 Agreement", "2.7": "2.7 Forecasting", "2.8": "2.8 Deviations", "2.9": "2.9 Sensitivity",
             "3.1": "3.1 How", "3.2": "3.2 Coverage", "3.3": "3.3 Change", "3.4": "3.4 Agreement", "3.5": "3.5 Forecasting", "3.6": "3.6 Sensitivity",
             "4 Discussion": "4 Discussion", "Data availability": "Data availability", "Funding": "Funding"}
    L = {k: line_of(v) for k, v in heads.items()}
    sup = ROOT / "supplementary"
    chk = (sup / "S1_STROBE_RECORD_checklist.md").read_text()
    for k in sorted(L, key=len, reverse=True):
        chk = re.sub(rf"(?<![\w.]){re.escape(k)}(?![\w.])", f"{k} (line {L[k]})", chk) if k[0].isdigit() else chk
    chk = chk.replace("data/DATASETS.md", "Data availability").replace("data/LEAKAGE_AUDIT.md", "Supplementary Material 1").replace("scripts/get_data.py", "code repository")
    doc = Document(); st = doc.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(9)
    doc.add_heading("Supplementary Material", level=0)
    parts = [("SM1_protocol_and_deviations.md", None), ("SM2_forecasting_models.md", None), ("SM3_worked_example.md", None), ("S1_STROBE_RECORD_checklist.md", chk)] + [(f.name, None) for f in sorted(sup.glob("TableS*.md"), key=lambda f: int(re.match(r"TableS(\d+)", f.name).group(1)))]
    for name, override in parts:
        md = (override if override is not None else (sup / name).read_text()).splitlines()
        i = 0
        while i < len(md):
            l = md[i]
            if l.startswith("|"):
                blk = []
                while i < len(md) and md[i].startswith("|"):
                    blk.append(md[i]); i += 1
                table(doc, blk); continue
            if l.startswith("#"):
                doc.add_heading(l.lstrip("#").strip(), level=1 if l.startswith("# ") else 2)
            elif l.strip():
                add_runs(doc.add_paragraph(), l)
            i += 1
        doc.add_page_break()
    doc.add_heading("Supplementary Figure S1", level=1)
    doc.add_paragraph("All-pathogen 3GC coverage (pre-registered estimand) against 3GC-resistant E. coli; every country-year lies below 90%, so the coverage rule flags all of them.")
    doc.add_picture(str(ROOT / "figures/supplementary/FigS1_rule_agreement_all_pathogen.png"), width=Inches(5.5))
    for dp in doc.paragraphs[-1]._p.iter(qn("wp:docPr")):
        dp.set("descr", "Scatter plot of all-pathogen third-generation cephalosporin coverage against the proportion of 3GC-resistant E. coli by country-year; all points lie below 90% coverage."); dp.set("title", "Figure S1")
    out = M / "Supplementary_Material.docx"; doc.save(out); print("written", out, "lines:", L)


if __name__ == "__main__":
    main()
    supplement()
