from pypdf import PdfWriter
import os

def merge_pdfs(uploaded_files):

    merger = PdfWriter()

    for pdf in uploaded_files:

        temp_path = os.path.join("uploads", pdf.name)

        with open(temp_path, "wb") as f:
            f.write(pdf.getbuffer())

        merger.append(temp_path)

    output_path = os.path.join(
        "outputs",
        "Merged_PDF.pdf"
    )

    merger.write(output_path)
    merger.close()

    return output_path

from pypdf import PdfReader

def split_pdf(uploaded_file, split_page):

    reader = PdfReader(uploaded_file)
    writer1 = PdfWriter()
    writer2 = PdfWriter()

    total_pages = len(reader.pages)

    if split_page >= total_pages:
        return None, None

    # First PDF
    for i in range(split_page):
        writer1.add_page(reader.pages[i])

    # Second PDF
    for i in range(split_page, total_pages):
        writer2.add_page(reader.pages[i])

    output1 = os.path.join("outputs", "Part1.pdf")
    output2 = os.path.join("outputs", "Part2.pdf")

    with open(output1, "wb") as f:
        writer1.write(f)

    with open(output2, "wb") as f:
        writer2.write(f)

    return output1, output2

from pypdf import PdfReader, PdfWriter

def rotate_pdf(uploaded_file, angle):

    reader = PdfReader(uploaded_file)
    writer = PdfWriter()

    for page in reader.pages:
        page.rotate(angle)
        writer.add_page(page)

    output_path = os.path.join("outputs", "Rotated_PDF.pdf")

    with open(output_path, "wb") as f:
        writer.write(f)

    return output_path

from pypdf import PdfReader, PdfWriter
import os

def delete_pages(uploaded_file, pages_to_delete):

    reader = PdfReader(uploaded_file)
    writer = PdfWriter()

    for i in range(len(reader.pages)):

        # User pages 1 se start karega
        if (i + 1) not in pages_to_delete:
            writer.add_page(reader.pages[i])

    output_path = os.path.join(
        "outputs",
        "Deleted_Pages.pdf"
    )

    with open(output_path, "wb") as f:
        writer.write(f)

    return output_path

import fitz

def extract_text(pdf_file):

    doc = fitz.open(stream=pdf_file.read(), filetype="pdf")

    text = ""

    for page in doc:
        text += page.get_text()

    doc.close()

    return text