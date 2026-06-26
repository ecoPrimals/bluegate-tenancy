from fpdf import FPDF
import os

FILING_DIR = os.path.dirname(os.path.abspath(__file__))

class LegalPDF(FPDF):
    def footer(self):
        self.set_y(-15)
        self.set_font("Courier", size=9)
        self.cell(0, 10, f"Page {self.page_no()}", align="C")

def txt_to_pdf(txt_filename):
    txt_path = os.path.join(FILING_DIR, txt_filename)
    pdf_filename = txt_filename.replace(".txt", ".pdf")
    pdf_path = os.path.join(FILING_DIR, pdf_filename)

    with open(txt_path, "r", encoding="utf-8") as f:
        text = f.read()

    pdf = LegalPDF(orientation="P", unit="mm", format="Letter")
    pdf.set_auto_page_break(auto=True, margin=25)
    pdf.add_page()
    pdf.set_font("Courier", size=11)

    for line in text.split("\n"):
        line = line.replace("\u2014", "--").replace("\u2013", "-")
        line = line.replace("\u201c", '"').replace("\u201d", '"')
        line = line.replace("\u2018", "'").replace("\u2019", "'")
        pdf.cell(0, 5, line.rstrip(), new_x="LMARGIN", new_y="NEXT")

    pdf.output(pdf_path)
    print(f"  Created: {pdf_filename}")

files_to_convert = [
    "01_ANSWER.txt",
    "02_COUNTERCLAIM.txt",
    "03_VENUE_MOTION.txt",
    "04_TEMP_CUSTODY_MOTION.txt",
    "05_PROOF_OF_SERVICE.txt",
    "06_FEE_WAIVER_CONTENT.txt",
]

print("Converting filing documents to PDF...")
for f in files_to_convert:
    if os.path.exists(os.path.join(FILING_DIR, f)):
        txt_to_pdf(f)
    else:
        print(f"  MISSING: {f}")

print("\nDone. PDFs ready for e-filing.")
