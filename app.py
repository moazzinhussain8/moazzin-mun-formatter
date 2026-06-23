import streamlit as st
from formatter.cleaner import clean_text
from formatter.classifier import classify_text
from formatter.ai_enhancer import enhance_text_ai
from formatter.formatter import (
    format_document
)
from formatter.exporter import (
    generate_docx
)
# -----------------------------------
# PAGE CONFIG
# -----------------------------------

st.set_page_config(
    page_title="MUN Formatter",
    layout="wide"
)

# -----------------------------------
# TITLE
# -----------------------------------

st.title("🌍 MUN Document Formatter")

st.caption(
    "Convert messy MUN text into structured diplomatic documents."
)

st.divider()

# -----------------------------------
# SELECTORS
# -----------------------------------

committee = st.selectbox(
    "Select Committee",
    [
        "UNSC",
        "UNHRC",
        "UNCSW",
        "DISEC",
        "UNICEF",
        "CRISIS"
    ]
)

document_type = st.selectbox(
    "Select Document Type",
    [
        "Draft Resolution",
        "Joint Public Directive (JPD)",
        "PNA Bill"
    ]
)

# -----------------------------------
# INPUTS
# -----------------------------------

preambles = st.text_area(
    "Paste Preambulatory Content",
    height=180,
    placeholder="Paste messy preambles here..."
)

clauses = st.text_area(
    "Paste Operative Clauses",
    height=250,
    placeholder="Paste messy clauses here..."
)

# -----------------------------------
# BUTTON
# -----------------------------------

generate = st.button(
    "🚀 Generate Document",
    use_container_width=True
)

# -----------------------------------
# OUTPUT
# -----------------------------------

# -----------------------------------
# OUTPUT
# -----------------------------------

if generate:

    if not preambles and not clauses:
        st.error("Please enter at least preambles or clauses.")
        st.stop()

    clean_preambles = enhance_text_ai(clean_text(preambles))
    clean_clauses = enhance_text_ai(clean_text(clauses))

    classified_preambles, classified_clauses = classify_text(
        clean_preambles,
        clean_clauses
    )

    output = format_document(
        committee,
        document_type,
        classified_preambles,
        classified_clauses
    )

    st.success("Document generated successfully.")

    st.subheader("Preview")

    st.code(output)

    doc_file = generate_docx(output)

    st.download_button(
        "📄 Download Word Document",
        data=doc_file,
        file_name=f"{committee}_{document_type}.docx",
        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    )