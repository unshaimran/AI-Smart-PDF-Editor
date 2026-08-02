import streamlit as st
import fitz
import os
from PIL import Image
from pdf_utils import (
    merge_pdfs,
    split_pdf,
    rotate_pdf,
    delete_pages,
    extract_text
)

from pypdf import PdfReader

st.set_page_config(
    page_title="AI Smart PDF Editor",
    page_icon="📄",
    layout="wide"
)

# Create folders
os.makedirs("uploads", exist_ok=True)
os.makedirs("outputs", exist_ok=True)



logo = Image.open("assets/logo.png")

col1, col2 = st.columns([1,5])

with col1:
    st.image(logo, width=90)

with col2:
    st.title("📄 AI Smart PDF Editor")
    st.write("Upload, Edit, Merge, Split and Manage PDFs")


# Sidebar
menu = st.sidebar.selectbox(
    "Select Feature",
    [
        "Home",
        "Upload PDF",
        "Merge PDFs",
        "Split PDF",
        "Rotate PDF",
        "Delete Pages",
        "Extract Text"
    ]
)

# ---------------- HOME ---------------- #

if menu == "Home":

    st.header("🏠 Welcome")

    st.info(
        """
        AI Smart PDF Editor

        ✔ Upload PDF
        ✔ Preview PDF
        ✔ Merge PDFs
        ✔ Split PDFs
        ✔ Rotate Pages
        ✔ Delete Pages
        ✔ Extract Text
        """
    )

# ---------------- UPLOAD ---------------- #

elif menu == "Upload PDF":

    st.header("📤 Upload PDF")

    uploaded_pdf = st.file_uploader(
        "Choose PDF",
        type="pdf"
    )

    if uploaded_pdf is not None:

        pdf_path = os.path.join(
            "uploads",
            uploaded_pdf.name
        )

        with open(pdf_path, "wb") as f:
            f.write(uploaded_pdf.getbuffer())

        st.success("PDF Uploaded Successfully!")

        # Open PDF
        pdf = fitz.open(pdf_path)

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("📑 PDF Information")

            st.write("📄 Name:", uploaded_pdf.name)
            st.write("📚 Total Pages:", pdf.page_count)
            st.write(
                "💾 Size:",
                round(uploaded_pdf.size / 1024, 2),
                "KB"
            )

        with col2:

            st.subheader("👀 Preview")

            page = pdf.load_page(0)

            pix = page.get_pixmap(matrix=fitz.Matrix(2,2))

            preview_path = "uploads/preview.png"

            pix.save(preview_path)

            image = Image.open(preview_path)

            st.image(
                image,
                use_container_width=True
            )

        pdf.close()

        with open(pdf_path, "rb") as file:

            st.download_button(
                "⬇ Download Uploaded PDF",
                file,
                uploaded_pdf.name,
                "application/pdf"
            )

# ---------------- MERGE PDFs ---------------- #
elif menu == "Merge PDFs":

    st.header("📚 Merge PDF Files")

    uploaded_files = st.file_uploader(
        "Upload two or more PDF files",
        type="pdf",
        accept_multiple_files=True
    )

    if uploaded_files:

        if st.button("Merge PDFs"):

            output = merge_pdfs(uploaded_files)

            st.success("✅ PDFs Merged Successfully!")

            with open(output, "rb") as file:

                st.download_button(
                    "⬇ Download Merged PDF",
                    file,
                    "Merged_PDF.pdf",
                    "application/pdf"
                )

# ---------------- OTHER FEATURES ---------------- #

elif menu == "Split PDF":

    st.header("✂ Split PDF")

    uploaded_pdf = st.file_uploader(
        "Upload PDF",
        type="pdf"
    )

    if uploaded_pdf:

        reader = PdfReader(uploaded_pdf)

        total_pages = len(reader.pages)

        st.write(f"📄 Total Pages: {total_pages}")

        split_page = st.number_input(
            "Split After Page",
            min_value=1,
            max_value=total_pages-1,
            value=1
        )

        if st.button("Split PDF"):

            uploaded_pdf.seek(0)

            file1, file2 = split_pdf(
                uploaded_pdf,
                split_page
            )

            st.success("PDF Split Successfully!")

            col1, col2 = st.columns(2)

            with col1:
                with open(file1, "rb") as f:
                    st.download_button(
                        "⬇ Download Part 1",
                        f,
                        "Part1.pdf"
                    )

            with col2:
                with open(file2, "rb") as f:
                    st.download_button(
                        "⬇ Download Part 2",
                        f,
                        "Part2.pdf"
                    )

elif menu == "Rotate PDF":

    st.header("🔄 Rotate PDF")

    uploaded_pdf = st.file_uploader(
        "Upload PDF",
        type=["pdf"]
    )

    if uploaded_pdf:

        angle = st.selectbox(
            "Select Rotation",
            [90, 180, 270]
        )

        if st.button("Rotate PDF"):

            uploaded_pdf.seek(0)

            output = rotate_pdf(uploaded_pdf, angle)

            st.success("✅ PDF Rotated Successfully!")

            with open(output, "rb") as f:

                st.download_button(
                    "⬇ Download Rotated PDF",
                    f,
                    "Rotated_PDF.pdf",
                    "application/pdf"
                )

elif menu == "Delete Pages":

    st.header("🗑 Delete PDF Pages")

    uploaded_pdf = st.file_uploader(
        "Upload PDF",
        type=["pdf"]
    )

    if uploaded_pdf:

        from pypdf import PdfReader

        reader = PdfReader(uploaded_pdf)

        total_pages = len(reader.pages)

        st.write(f"📄 Total Pages: {total_pages}")

        pages = st.text_input(
            "Enter page numbers to delete (Example: 2,4,6)"
        )

        if st.button("Delete Pages"):

            uploaded_pdf.seek(0)

            delete_list = [
                int(x.strip())
                for x in pages.split(",")
                if x.strip().isdigit()
            ]

            output = delete_pages(
                uploaded_pdf,
                delete_list
            )

            st.success("✅ Pages Deleted Successfully!")

            with open(output, "rb") as f:

                st.download_button(
                    "⬇ Download PDF",
                    f,
                    "Deleted_Pages.pdf",
                    "application/pdf"
                )

elif menu == "Extract Text":

    st.header("📄 Extract Text From PDF")

    uploaded_pdf = st.file_uploader(
        "Upload PDF",
        type=["pdf"]
    )

    if uploaded_pdf:

        if st.button("Extract Text"):

            uploaded_pdf.seek(0)

            text = extract_text(uploaded_pdf)

            st.success("✅ Text Extracted Successfully!")

            st.subheader("📖 PDF Text")

            st.text_area(
                "Extracted Text",
                text,
                height=400
            )

            st.download_button(
                "⬇ Download Text",
                text,
                "Extracted_Text.txt",
                "text/plain"
            )