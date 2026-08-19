
import io
import os
import tempfile
from pathlib import Path

import streamlit as st
from pypdf import PdfReader, PdfWriter, Transformation
from pypdf.errors import PdfReadError

st.set_page_config(
    page_title="PDF Organiser",
    page_icon="📚",
    layout="wide",
)

st.title("📚 PDF Organiser")
st.caption("Merge, split, reorder, rotate, extract, and inspect PDF files — locally in your browser.")

def read_pdf(uploaded):
    try:
        return PdfReader(io.BytesIO(uploaded.getvalue()))
    except Exception as e:
        raise PdfReadError(str(e))

def make_download(writer, filename):
    out = io.BytesIO()
    writer.write(out)
    return out.getvalue(), filename

def page_label(i):
    return f"Page {i + 1}"

with st.sidebar:
    st.header("Tools")
    tool = st.radio(
        "Choose an operation",
        [
            "Merge PDFs",
            "Reorder / Delete Pages",
            "Rotate Pages",
            "Split PDF",
            "Extract Pages",
            "PDF Information",
        ],
    )
    st.divider()
    st.info("Files are processed in this Streamlit session. No external upload service is required.")

if tool == "Merge PDFs":
    st.header("Merge PDFs")
    files = st.file_uploader(
        "Upload two or more PDFs",
        type=["pdf"],
        accept_multiple_files=True,
        key="merge",
    )
    if files:
        st.write("**Merge order:**")
        for i, f in enumerate(files, 1):
            st.write(f"{i}. {f.name}")

        if st.button("Merge PDFs", type="primary"):
            writer = PdfWriter()
            try:
                for f in files:
                    reader = read_pdf(f)
                    for page in reader.pages:
                        writer.add_page(page)
                data, _ = make_download(writer, "merged.pdf")
                st.success(f"Merged {len(files)} PDF(s) successfully.")
                st.download_button(
                    "⬇️ Download merged PDF",
                    data=data,
                    file_name="merged.pdf",
                    mime="application/pdf",
                )
            except Exception as e:
                st.error(f"Could not merge the PDFs: {e}")

elif tool == "Reorder / Delete Pages":
    st.header("Reorder / Delete Pages")
    file = st.file_uploader("Upload a PDF", type=["pdf"], key="reorder")
    if file:
        try:
            reader = read_pdf(file)
            n = len(reader.pages)
            st.write(f"**{file.name}** — {n} page(s)")

            default_order = ", ".join(str(i) for i in range(1, n + 1))
            order_text = st.text_input(
                "Enter the desired page order",
                value=default_order,
                help="Example: 3,1,2,5. Omit pages you want to delete. Each page number must be unique.",
            )

            if st.button("Apply page order", type="primary"):
                try:
                    raw = [x.strip() for x in order_text.split(",") if x.strip()]
                    order = [int(x) for x in raw]
                    if not order:
                        raise ValueError("Enter at least one page number.")
                    if len(order) != len(set(order)):
                        raise ValueError("Duplicate page numbers are not allowed.")
                    if any(x < 1 or x > n for x in order):
                        raise ValueError(f"Page numbers must be between 1 and {n}.")

                    writer = PdfWriter()
                    for p in order:
                        writer.add_page(reader.pages[p - 1])

                    data, _ = make_download(writer, "reordered.pdf")
                    st.success(f"Created PDF with {len(order)} page(s).")
                    st.download_button(
                        "⬇️ Download reordered PDF",
                        data=data,
                        file_name="reordered.pdf",
                        mime="application/pdf",
                    )
                except ValueError as e:
                    st.error(str(e))
        except Exception as e:
            st.error(f"Could not read the PDF: {e}")

elif tool == "Rotate Pages":
    st.header("Rotate Pages")
    file = st.file_uploader("Upload a PDF", type=["pdf"], key="rotate")
    if file:
        try:
            reader = read_pdf(file)
            n = len(reader.pages)
            pages_text = st.text_input(
                "Pages to rotate",
                value=f"1-{n}",
                help="Use 1-3,5,8-10. Leave blank to rotate all pages.",
            )
            degrees = st.selectbox("Rotation", [90, 180, 270], index=0)

            if st.button("Rotate pages", type="primary"):
                def parse_pages(text, total):
                    if not text.strip():
                        return set(range(1, total + 1))
                    result = set()
                    for part in text.split(","):
                        part = part.strip()
                        if "-" in part:
                            a, b = part.split("-", 1)
                            a, b = int(a), int(b)
                            if a > b:
                                raise ValueError("Range start cannot exceed range end.")
                            result.update(range(a, b + 1))
                        else:
                            result.add(int(part))
                    if any(p < 1 or p > total for p in result):
                        raise ValueError(f"Page numbers must be between 1 and {total}.")
                    return result

                try:
                    selected = parse_pages(pages_text, n)
                    writer = PdfWriter()
                    for i, page in enumerate(reader.pages, 1):
                        if i in selected:
                            page.rotate(degrees)
                        writer.add_page(page)

                    data, _ = make_download(writer, "rotated.pdf")
                    st.success(f"Rotated {len(selected)} page(s) by {degrees}°.")
                    st.download_button(
                        "⬇️ Download rotated PDF",
                        data=data,
                        file_name="rotated.pdf",
                        mime="application/pdf",
                    )
                except Exception as e:
                    st.error(str(e))
        except Exception as e:
            st.error(f"Could not read the PDF: {e}")

elif tool == "Split PDF":
    st.header("Split PDF")
    file = st.file_uploader("Upload a PDF", type=["pdf"], key="split")
    if file:
        try:
            reader = read_pdf(file)
            n = len(reader.pages)
            st.write(f"**{file.name}** — {n} page(s)")
            mode = st.radio(
                "Split mode",
                ["Every page", "Page ranges"],
                horizontal=True,
            )

            if mode == "Every page":
                if st.button("Create individual PDFs", type="primary"):
                    zip_buffer = io.BytesIO()
                    with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as z:
                        for i, page in enumerate(reader.pages, 1):
                            writer = PdfWriter()
                            writer.add_page(page)
                            data, _ = make_download(writer, f"page_{i}.pdf")
                            z.writestr(f"page_{i}.pdf", data)
                    st.success(f"Created {n} individual PDF files.")
                    st.download_button(
                        "⬇️ Download ZIP",
                        data=zip_buffer.getvalue(),
                        file_name="split_pages.zip",
                        mime="application/zip",
                    )
            else:
                ranges = st.text_input(
                    "Ranges",
                    value="1-3,4-6",
                    help="Example: 1-3,4-6,7",
                )
                if st.button("Split into ranges", type="primary"):
                    try:
                        groups = []
                        for part in ranges.split(","):
                            part = part.strip()
                            if not part:
                                continue
                            if "-" in part:
                                a, b = map(int, part.split("-", 1))
                            else:
                                a = b = int(part)
                            if a < 1 or b > n or a > b:
                                raise ValueError("Invalid page range.")
                            groups.append((a, b))

                        if not groups:
                            raise ValueError("Enter at least one range.")

                        zip_buffer = io.BytesIO()
                        with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as z:
                            for idx, (a, b) in enumerate(groups, 1):
                                writer = PdfWriter()
                                for p in range(a, b + 1):
                                    writer.add_page(reader.pages[p - 1])
                                data, _ = make_download(writer, f"part_{idx}_{a}-{b}.pdf")
                                z.writestr(f"part_{idx}_{a}-{b}.pdf", data)

                        st.success(f"Created {len(groups)} PDF part(s).")
                        st.download_button(
                            "⬇️ Download ZIP",
                            data=zip_buffer.getvalue(),
                            file_name="split_ranges.zip",
                            mime="application/zip",
                        )
                    except Exception as e:
                        st.error(str(e))
        except Exception as e:
            st.error(f"Could not read the PDF: {e}")

elif tool == "Extract Pages":
    st.header("Extract Pages")
    file = st.file_uploader("Upload a PDF", type=["pdf"], key="extract")
    if file:
        try:
            reader = read_pdf(file)
            n = len(reader.pages)
            st.write(f"**{file.name}** — {n} page(s)")
            pages = st.text_input(
                "Pages to extract",
                value="1,3-5",
                help="Example: 1,3-5,8",
            )

            if st.button("Extract pages", type="primary"):
                try:
                    selected = set()
                    for part in pages.split(","):
                        part = part.strip()
                        if "-" in part:
                            a, b = map(int, part.split("-", 1))
                            if a > b:
                                raise ValueError("Range start cannot exceed range end.")
                            selected.update(range(a, b + 1))
                        elif part:
                            selected.add(int(part))

                    if not selected:
                        raise ValueError("Enter at least one page.")
                    if any(p < 1 or p > n for p in selected):
                        raise ValueError(f"Page numbers must be between 1 and {n}.")

                    writer = PdfWriter()
                    for p in sorted(selected):
                        writer.add_page(reader.pages[p - 1])

                    data, _ = make_download(writer, "extracted_pages.pdf")
                    st.success(f"Extracted {len(selected)} page(s).")
                    st.download_button(
                        "⬇️ Download extracted PDF",
                        data=data,
                        file_name="extracted_pages.pdf",
                        mime="application/pdf",
                    )
                except Exception as e:
                    st.error(str(e))
        except Exception as e:
            st.error(f"Could not read the PDF: {e}")

elif tool == "PDF Information":
    st.header("PDF Information")
    file = st.file_uploader("Upload a PDF", type=["pdf"], key="info")
    if file:
        try:
            reader = read_pdf(file)
            meta = reader.metadata
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Pages", len(reader.pages))
                st.metric("File size", f"{len(file.getvalue()) / 1024:.1f} KB")
            with col2:
                st.write("**Metadata**")
                st.write(f"Title: {meta.title or '—'}")
                st.write(f"Author: {meta.author or '—'}")
                st.write(f"Subject: {meta.subject or '—'}")
                st.write(f"Creator: {meta.creator or '—'}")
        except Exception as e:
            st.error(f"Could not read the PDF: {e}")

st.divider()
st.caption("PDF Organiser • Built with Streamlit + pypdf")
