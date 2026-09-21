"""
Build federal packet PDF for fax/email/mail deployment.
MD → HTML → PDF via xhtml2pdf, then merge with PACER exhibit PDFs.
"""
import os
import sys
from pathlib import Path
from io import BytesIO

import markdown2
from xhtml2pdf import pisa
from pypdf import PdfWriter, PdfReader

BASE = Path(r"c:\Users\mokke\jobHunt\bluegate-tenancy")
MONOLITH = BASE / "01-case" / "filing-ready" / "FEDERAL_PACKET_SEP22_MONOLITH.md"
DEPLOY = Path(r"c:\Users\mokke\Desktop\FEDERAL_DEPLOY")
DEPLOY.mkdir(exist_ok=True)

DOWNLOADS = Path(r"C:\Users\mokke\Downloads")

EXHIBIT_PDFS = [
    ("brianBanksICHAT.pdf", "Exhibit A: Banks ICHAT Criminal History (9 convictions)"),
    ("show_temp (10).pdf", "Exhibit B: Holland BK3 Full Schedules (14-51632, 45pg) — SCHEDULE A = NONE"),
    ("show_temp (9).pdf", "Exhibit C: Holland BK3 Amended Schedule F ($117K, 25 creditors)"),
    ("show_temp (7).pdf", "Exhibit D: Holland BK1 Schedules A-J + SOFA (09-46072, 30pg)"),
    ("show_temp (5).pdf", "Exhibit E: Holland BK1 Ch.13 Plan"),
    ("show_temp (6).pdf", "Exhibit F: Holland BK1 Form 22C"),
    ("show_temp (8).pdf", "Exhibit G: Holland BK1 Trustee Objection"),
    ("show_temp (4).pdf", "Exhibit H: Banks BK1 Docket (97-45020)"),
    ("show_temp (3).pdf", "Exhibit I: Holland BK2 Docket (14-46410)"),
    ("show_temp (2).pdf", "Exhibit J: Holland BK3 Cover Sheet (5 prior BKs)"),
    ("show_temp (1).pdf", "Exhibit K: Holland BK3 Docket (14-51632)"),
    ("show_temp.pdf", "Exhibit L: Holland BK1 Cover Sheet (09-46072)"),
    ("show_temp (11).pdf", "Exhibit M: Holland BK3 Exhibit D (credit counseling)"),
]

CSS = """
@page {
    size: letter;
    margin: 0.6in 0.65in 0.7in 0.65in;
    @frame footer {
        -pdf-frame-content: page-footer;
        bottom: 0.3in;
        height: 0.3in;
        margin-left: 0.65in;
        margin-right: 0.65in;
    }
}
body {
    font-family: Helvetica, Arial, sans-serif;
    font-size: 9pt;
    line-height: 1.35;
    color: #111;
}
h1 { font-size: 14pt; margin-top: 18pt; margin-bottom: 6pt; color: #000; border-bottom: 2px solid #000; padding-bottom: 3pt; }
h2 { font-size: 12pt; margin-top: 14pt; margin-bottom: 5pt; color: #111; border-bottom: 1px solid #666; padding-bottom: 2pt; }
h3 { font-size: 10pt; margin-top: 10pt; margin-bottom: 3pt; color: #222; }
h4 { font-size: 9pt; margin-top: 8pt; margin-bottom: 2pt; color: #333; }
table { width: 100%; margin: 6pt 0; }
th, td { border: 1px solid #999; padding: 2pt 4pt; text-align: left; vertical-align: top; font-size: 8pt; }
th { background-color: #ddd; font-weight: bold; }
blockquote { border-left: 3px solid #c00; padding-left: 8pt; margin: 6pt 0; color: #333; }
code { font-family: Courier; font-size: 8pt; background-color: #eee; }
pre { background-color: #f0f0f0; padding: 6pt; border: 1px solid #ccc; font-size: 7pt; }
hr { border: none; border-top: 2px solid #000; margin: 12pt 0; }
strong { color: #000; }
ul, ol { margin: 3pt 0; padding-left: 16pt; }
li { margin-bottom: 1pt; }
"""


def convert_md_to_pdf(md_path, pdf_path):
    print(f"Reading: {md_path}")
    md_text = md_path.read_text(encoding="utf-8")
    
    md_text = md_text.replace("\n---\n", "\n<hr>\n")
    
    print("Converting MD to HTML...")
    html_body = markdown2.markdown(
        md_text,
        extras=["tables", "fenced-code-blocks", "strike", "task_list",
                "cuddled-lists", "header-ids"]
    )
    
    full_html = f"""<!DOCTYPE html>
<html>
<head><meta charset="utf-8">
<style>{CSS}</style>
</head>
<body>
{html_body}
<div id="page-footer" style="font-size: 7pt; color: #888; text-align: center;">
FEDERAL REFERRAL — Cash for Kids 2: Operation Detroit Plantation — Kevin Mok — September 22, 2026
</div>
</body>
</html>"""
    
    html_path = pdf_path.with_suffix(".html")
    html_path.write_text(full_html, encoding="utf-8")
    print(f"  HTML: {html_path}")
    
    print("Converting HTML to PDF...")
    with open(str(pdf_path), "wb") as out_f:
        status = pisa.CreatePDF(full_html, dest=out_f, encoding="utf-8")
    
    if status.err:
        print(f"  ERROR: {status.err} errors during conversion")
    else:
        kb = pdf_path.stat().st_size // 1024
        reader = PdfReader(str(pdf_path))
        print(f"  PDF: {pdf_path} ({kb} KB, {len(reader.pages)} pages)")
    
    return pdf_path


def build_exhibit_index_pdf(index_path):
    html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<h1>EXHIBIT INDEX</h1>
<p><strong>The following PACER and ICHAT documents are attached as exhibits.</strong><br/>
All documents are public records obtained from PACER (pacer.gov) and Michigan ICHAT (apps.michigan.gov/ichat)
on September 20, 2026.</p>
<table>
<tr><th>Exhibit</th><th>Description</th><th>Source</th><th>Pages</th></tr>
"""
    for fname, desc in EXHIBIT_PDFS:
        fpath = DOWNLOADS / fname
        pages = "N/A"
        if fpath.exists():
            try:
                pages = str(len(PdfReader(str(fpath)).pages))
            except Exception:
                pages = "?"
        letter = desc.split(":")[0].replace("Exhibit ", "")
        html += f"<tr><td>{letter}</td><td>{desc}</td><td>PACER/ICHAT</td><td>{pages}</td></tr>\n"
    
    html += """</table>
<p><em>All exhibits follow this index page.</em></p>
</body></html>"""
    
    with open(str(index_path), "wb") as f:
        pisa.CreatePDF(html, dest=f, encoding="utf-8")
    print(f"  Exhibit index: {index_path}")
    return index_path


def merge_all():
    packet_pdf = DEPLOY / "FEDERAL_PACKET_SEP22_TEXT.pdf"
    convert_md_to_pdf(MONOLITH, packet_pdf)
    
    index_pdf = DEPLOY / "EXHIBIT_INDEX.pdf"
    build_exhibit_index_pdf(index_pdf)
    
    writer = PdfWriter()
    
    print("\n--- MERGING INTO SINGLE FAX PDF ---")
    
    reader = PdfReader(str(packet_pdf))
    for page in reader.pages:
        writer.add_page(page)
    print(f"  + Packet text: {len(reader.pages)} pages")
    
    reader = PdfReader(str(index_pdf))
    for page in reader.pages:
        writer.add_page(page)
    print(f"  + Exhibit index: {len(reader.pages)} page(s)")
    
    for fname, desc in EXHIBIT_PDFS:
        fpath = DOWNLOADS / fname
        if fpath.exists():
            try:
                reader = PdfReader(str(fpath))
                for page in reader.pages:
                    writer.add_page(page)
                print(f"  + {desc}: {len(reader.pages)} pages")
            except Exception as e:
                print(f"  ! SKIP {fname}: {e}")
        else:
            print(f"  ! MISSING: {fname}")
    
    fax_pdf = DEPLOY / "FEDERAL_PACKET_SEP22_COMPLETE.pdf"
    with open(str(fax_pdf), "wb") as f:
        writer.write(f)
    
    total_pages = len(writer.pages)
    size_mb = fax_pdf.stat().st_size / (1024 * 1024)
    print(f"\n{'='*60}")
    print(f"COMPLETE PDF: {fax_pdf}")
    print(f"  Total pages: {total_pages}")
    print(f"  File size: {size_mb:.1f} MB")
    print(f"  Use for: FAX (single PDF) + EMAIL attachment")
    print(f"{'='*60}")
    print(f"\nText-only PDF (no exhibits): {packet_pdf}")
    print(f"  Use for: Quick reference, printing text portion only")
    
    return fax_pdf


if __name__ == "__main__":
    merge_all()
