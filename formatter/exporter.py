from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from io import BytesIO


def generate_docx(document_text):

    doc = Document()

    lines = document_text.split("\n")

    for line in lines:

        line = line.strip()

        if not line:
            continue

        # MAIN TITLE
        if line in ["DRAFT RESOLUTION", "JOINT PUBLIC DIRECTIVE", "PNA BILL"]:

            p = doc.add_paragraph()
            run = p.add_run(line)
            run.bold = True
            run.font.size = Pt(18)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            continue

        # SECTION HEADERS
        if line.endswith(":") or line in ["PREAMBULATORY CLAUSES", "OPERATIVE CLAUSES", "Committee"]:

            p = doc.add_paragraph()
            run = p.add_run(line)
            run.bold = True
            run.font.size = Pt(14)
            continue

        # NORMAL TEXT
        p = doc.add_paragraph()
        run = p.add_run(line)
        run.font.size = Pt(11)

    file_stream = BytesIO()
    doc.save(file_stream)
    file_stream.seek(0)

    return file_stream