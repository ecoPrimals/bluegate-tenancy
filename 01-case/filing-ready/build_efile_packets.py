"""
Build the 4 e-filing PDFs for Wayne County 3rdcc.org Domestic Case Filings.

Upload 1: FEE_WAIVER.pdf        -> "Fee Waiver" button
Upload 2: PLEADING.pdf           -> "Pleading" button
Upload 3: MOTION_VENUE.pdf       -> "Motion" button (first)
Upload 4: MOTION_TEMP_CUSTODY.pdf -> "Motion" button (second)

Run this AFTER:
  - DaSean signs all docs and you scan them (replace unsigned PDFs with scans)
  - MC 416 is notarized and scanned
  - Exhibits are in place
"""

from fpdf import FPDF
import os
import sys

try:
    from PyPDF2 import PdfMerger
    HAS_PYPDF2 = True
except ImportError:
    HAS_PYPDF2 = False

FILING_DIR = os.path.dirname(os.path.abspath(__file__))
EVIDENCE_DIR = os.path.join(os.path.dirname(FILING_DIR), "..", "07-evidence", "photos")
RESUME_DIR = os.path.join(os.path.dirname(FILING_DIR), "..", "05-employment")
LEASE_DIR = os.path.join(os.path.dirname(FILING_DIR), "..", "records", "housing")

def md_to_pdf(md_path, pdf_path):
    """Convert a markdown/text file to a simple PDF."""
    with open(md_path, "r", encoding="utf-8") as f:
        text = f.read()

    pdf = FPDF(orientation="P", unit="mm", format="Letter")
    pdf.set_auto_page_break(auto=True, margin=25)
    pdf.add_page()
    pdf.set_font("Courier", size=10)

    for line in text.split("\n"):
        line = line.replace("\u2014", "--").replace("\u2013", "-")
        line = line.replace("\u201c", '"').replace("\u201d", '"')
        line = line.replace("\u2018", "'").replace("\u2019", "'")
        if line.startswith("# "):
            pdf.set_font("Courier", "B", 14)
            pdf.cell(0, 7, line[2:].strip(), new_x="LMARGIN", new_y="NEXT")
            pdf.set_font("Courier", size=10)
        elif line.startswith("## "):
            pdf.set_font("Courier", "B", 12)
            pdf.cell(0, 7, line[3:].strip(), new_x="LMARGIN", new_y="NEXT")
            pdf.set_font("Courier", size=10)
        elif line.startswith("### "):
            pdf.set_font("Courier", "B", 11)
            pdf.cell(0, 6, line[4:].strip(), new_x="LMARGIN", new_y="NEXT")
            pdf.set_font("Courier", size=10)
        elif line.startswith("---"):
            pdf.cell(0, 4, "", new_x="LMARGIN", new_y="NEXT")
            pdf.cell(0, 0.5, "", new_x="LMARGIN", new_y="NEXT", border="T")
            pdf.cell(0, 4, "", new_x="LMARGIN", new_y="NEXT")
        else:
            pdf.cell(0, 5, line.rstrip(), new_x="LMARGIN", new_y="NEXT")

    pdf.output(pdf_path)
    return pdf_path


def image_to_pdf(image_path, pdf_path, label=None):
    """Convert an image (jpeg/png) to a single-page PDF."""
    pdf = FPDF(orientation="P", unit="mm", format="Letter")
    pdf.set_auto_page_break(auto=False)
    pdf.add_page()

    if label:
        pdf.set_font("Courier", "B", 11)
        pdf.cell(0, 8, label, new_x="LMARGIN", new_y="NEXT")
        pdf.cell(0, 3, "", new_x="LMARGIN", new_y="NEXT")

    margin = 15
    max_w = 215.9 - 2 * margin
    max_h = 279.4 - 2 * margin - (15 if label else 0)

    from PIL import Image
    img = Image.open(image_path)
    w_px, h_px = img.size
    aspect = h_px / w_px

    if aspect > max_h / max_w:
        h = max_h
        w = h / aspect
    else:
        w = max_w
        h = w * aspect

    x = margin + (max_w - w) / 2
    pdf.image(image_path, x=x, y=pdf.get_y(), w=w, h=h)
    pdf.output(pdf_path)
    return pdf_path


def merge_pdfs(pdf_list, output_path):
    """Merge multiple PDFs into one."""
    if HAS_PYPDF2:
        merger = PdfMerger()
        for p in pdf_list:
            if os.path.exists(p):
                merger.append(p)
                print(f"    + {os.path.basename(p)}")
            else:
                print(f"    MISSING: {p}")
        merger.write(output_path)
        merger.close()
    else:
        print("  PyPDF2 not installed -- cannot merge. Install with: pip install PyPDF2")
        print("  Individual PDFs are ready, merge manually.")
        return False
    return True


def main():
    os.makedirs(os.path.join(FILING_DIR, "efile_uploads"), exist_ok=True)
    upload_dir = os.path.join(FILING_DIR, "efile_uploads")

    print("=" * 60)
    print("BUILDING E-FILE PACKETS")
    print("=" * 60)

    # --- Build exhibit PDFs from images ---
    print("\n[1] Converting exhibits to PDF...")

    exhibit_files = {}

    # Exhibit A: Lease
    lease_pdf = os.path.join(LEASE_DIR, "BluegateLease_641Samantha.pdf")
    lease_img = os.path.join(EVIDENCE_DIR, "thursday_june26", "lease_and_smoking", "image0.jpeg")
    if os.path.exists(lease_pdf):
        exhibit_files["A_lease"] = lease_pdf
        print(f"    Exhibit A (lease PDF): FOUND")
    elif os.path.exists(lease_img):
        out = os.path.join(upload_dir, "exhibit_A_lease.pdf")
        image_to_pdf(lease_img, out, label="EXHIBIT A -- Residential Lease, 641 Samantha Ave, Lansing MI 48910")
        exhibit_files["A_lease"] = out
        print(f"    Exhibit A (lease photo): CONVERTED")
    else:
        print(f"    Exhibit A (lease): MISSING -- add lease scan/photo")

    # Exhibit B: Resume (residency evidence)
    resume_md = os.path.join(RESUME_DIR, "RESUME_DASEAN_MITCHELL.md")
    if os.path.exists(resume_md):
        out = os.path.join(upload_dir, "exhibit_B_resume.pdf")
        md_to_pdf(resume_md, out)
        exhibit_files["B_resume"] = out
        print(f"    Exhibit B (resume): CONVERTED")
    else:
        print(f"    Exhibit B (resume): MISSING")

    # Exhibit C: Shayla "until the 12th" / crisis message
    crisis_candidates = [
        os.path.join(EVIDENCE_DIR, "wednesday625", "shayla_response_thursday_crisis.png"),
        os.path.join(EVIDENCE_DIR, "friday_june27", "shayla_response_friday_myplan.png"),
    ]
    for c in crisis_candidates:
        if os.path.exists(c):
            out = os.path.join(upload_dir, f"exhibit_C_{os.path.basename(c).replace('.png', '.pdf')}")
            image_to_pdf(c, out, label="EXHIBIT C -- Plaintiff's message demonstrating retention intent")
            exhibit_files["C_crisis"] = out
            print(f"    Exhibit C (Shayla message): CONVERTED from {os.path.basename(c)}")
            break
    else:
        print(f"    Exhibit C (Shayla crisis message): MISSING")

    # Exhibit D: DSDT enrollment
    dsdt_txt = os.path.join(upload_dir, "exhibit_D_dsdt_enrollment.txt")
    dsdt_pdf_candidates = [
        os.path.join(EVIDENCE_DIR, "..", "..", "records", "education", "dsdt_enrollment.pdf"),
    ]
    found_dsdt = False
    for c in dsdt_pdf_candidates:
        if os.path.exists(c):
            exhibit_files["D_dsdt"] = c
            print(f"    Exhibit D (DSDT enrollment PDF): FOUND")
            found_dsdt = True
            break
    if not found_dsdt and os.path.exists(dsdt_txt):
        out_text = os.path.join(upload_dir, "exhibit_D_dsdt_text.pdf")
        md_to_pdf(dsdt_txt, out_text)
        # Check for screenshot to append as proof
        dsdt_screenshot = os.path.join(EVIDENCE_DIR, "..", "photos", "dsdt_enrollment_email_screenshot.png")
        if not os.path.exists(dsdt_screenshot):
            dsdt_screenshot = os.path.join(os.path.dirname(EVIDENCE_DIR), "photos", "dsdt_enrollment_email_screenshot.png")
        if os.path.exists(dsdt_screenshot):
            out_screenshot = os.path.join(upload_dir, "exhibit_D_dsdt_screenshot.pdf")
            image_to_pdf(dsdt_screenshot, out_screenshot, label="EXHIBIT D (continued) -- Screenshot of original email")
            # Merge text + screenshot
            out_combined = os.path.join(upload_dir, "exhibit_D_dsdt_enrollment.pdf")
            merge_pdfs([out_text, out_screenshot], out_combined)
            exhibit_files["D_dsdt"] = out_combined
            print(f"    Exhibit D (DSDT enrollment): TEXT + SCREENSHOT combined")
        else:
            exhibit_files["D_dsdt"] = out_text
            print(f"    Exhibit D (DSDT enrollment): TEXT only (no screenshot found)")
        found_dsdt = True
    if not found_dsdt:
        print(f"    Exhibit D (DSDT enrollment): MISSING")

    # Exhibit E: Shayla's Verified Statement (IMG_5397)
    img5397 = os.path.join(EVIDENCE_DIR, "custody_papers", "IMG_5397.jpeg")
    if os.path.exists(img5397):
        out = os.path.join(upload_dir, "exhibit_E_shayla_verified_statement.pdf")
        image_to_pdf(img5397, out, label="EXHIBIT E -- Plaintiff's Verified Statement showing blank income/employer fields")
        exhibit_files["E_verified"] = out
        print(f"    Exhibit E (Shayla Verified Statement): CONVERTED")
    else:
        print(f"    Exhibit E (IMG_5397): MISSING")

    # Exhibit F: Shayla July 4th message (bonus -- shows pattern)
    july4_img = os.path.join(EVIDENCE_DIR, "friday_626_morning_shayla_4th.png")
    if os.path.exists(july4_img):
        out = os.path.join(upload_dir, "exhibit_F_shayla_4th_message.pdf")
        image_to_pdf(july4_img, out, label="EXHIBIT F -- Plaintiff's message re: July 4th pickup (transportation burden pattern)")
        exhibit_files["F_july4"] = out
        print(f"    Exhibit F (July 4th message): CONVERTED")

    print(f"\n    Total exhibits ready: {len(exhibit_files)}")

    # --- Build the 4 upload packets ---
    print("\n[2] Building upload packets...")

    # UPLOAD 1: Fee Waiver
    print("\n  UPLOAD 1: FEE_WAIVER.pdf")
    fw_source = os.path.join(FILING_DIR, "MC20_Fee_Waiver.pdf")
    fw_output = os.path.join(upload_dir, "UPLOAD_1_FEE_WAIVER.pdf")
    if os.path.exists(fw_source):
        import shutil
        shutil.copy2(fw_source, fw_output)
        print(f"    -> {fw_output}")
        print(f"    NOTE: Make sure MC 20 is FILLED and SIGNED before uploading")
    else:
        print(f"    MC20 not found!")

    # UPLOAD 2: Pleading (Answer + Counterclaim + FOC 23 + MC 416 + DHS-1201D)
    print("\n  UPLOAD 2: PLEADING.pdf")
    pleading_parts = [
        os.path.join(FILING_DIR, "01_ANSWER.pdf"),
        os.path.join(FILING_DIR, "02_COUNTERCLAIM.pdf"),
        os.path.join(FILING_DIR, "FOC23_Verified_Statement.pdf"),
        os.path.join(FILING_DIR, "MC416_UCCJEA_Affidavit.pdf"),
        os.path.join(FILING_DIR, "DHS1201D_IV-D_Application.pdf"),
    ]
    pleading_output = os.path.join(upload_dir, "UPLOAD_2_PLEADING.pdf")
    merge_pdfs(pleading_parts, pleading_output)
    print(f"    -> {pleading_output}")
    print(f"    NOTE: Replace FOC23 + MC416 + DHS1201D with FILLED/SIGNED scans before uploading")

    # UPLOAD 3: Motion - Venue + exhibits
    print("\n  UPLOAD 3: MOTION_VENUE.pdf")
    venue_parts = [os.path.join(FILING_DIR, "03_VENUE_MOTION.pdf")]
    if "A_lease" in exhibit_files:
        venue_parts.append(exhibit_files["A_lease"])
    if "B_resume" in exhibit_files:
        venue_parts.append(exhibit_files["B_resume"])
    venue_output = os.path.join(upload_dir, "UPLOAD_3_MOTION_VENUE.pdf")
    merge_pdfs(venue_parts, venue_output)
    print(f"    -> {venue_output}")

    # UPLOAD 4: Motion - Temp Custody + exhibits
    print("\n  UPLOAD 4: MOTION_TEMP_CUSTODY.pdf")
    custody_parts = [os.path.join(FILING_DIR, "04_TEMP_CUSTODY_MOTION.pdf")]
    if "C_crisis" in exhibit_files:
        custody_parts.append(exhibit_files["C_crisis"])
    if "D_dsdt" in exhibit_files:
        custody_parts.append(exhibit_files["D_dsdt"])
    if "E_verified" in exhibit_files:
        custody_parts.append(exhibit_files["E_verified"])
    if "F_july4" in exhibit_files:
        custody_parts.append(exhibit_files["F_july4"])
    custody_output = os.path.join(upload_dir, "UPLOAD_4_MOTION_TEMP_CUSTODY.pdf")
    merge_pdfs(custody_parts, custody_output)
    print(f"    -> {custody_output}")

    # Summary
    print("\n" + "=" * 60)
    print("E-FILE UPLOAD SUMMARY")
    print("=" * 60)
    for f in sorted(os.listdir(upload_dir)):
        if f.startswith("UPLOAD_"):
            fpath = os.path.join(upload_dir, f)
            size_kb = os.path.getsize(fpath) / 1024
            print(f"  {f:45s} {size_kb:>8.1f} KB")

    print("\nBEFORE UPLOADING:")
    print("  1. Replace unsigned PDFs with scanned SIGNED copies")
    print("  2. Replace MC416 with scanned NOTARIZED copy")
    print("  3. Replace FOC23 with version that has SSN='ON FILE'")
    print("  4. Add DSDT enrollment email when available")
    print("  5. Re-run this script to rebuild packets")
    print("  6. Pay fees at allpaid.com (code 6223) or submit fee waiver first")


if __name__ == "__main__":
    main()
