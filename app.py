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
    page_title="Moazzin MUN Formatter",
    page_icon="🌍",
    layout="wide"
)

st.markdown("""
<style>

/* MAIN */

.stApp{
background:
linear-gradient(
180deg,
#071427,
#0D2340
);
}

/* TITLE */

.main-title{
font-size:52px;
font-weight:800;

color:#C9A227;

text-align:center;

margin-bottom:10px;
}

/* SUBTITLE */

.subtitle{

text-align:center;

color:white;

font-size:18px;

margin-bottom:40px;

}

/* BOX */

[data-testid="stTextArea"]{

border-radius:18px;

border:
1px solid #C9A227;

}

/* BUTTON */

.stButton button{

width:100%;

height:60px;

font-size:20px;

font-weight:700;

background:#C9A227;

color:#071427;

border-radius:14px;

}

/* SIDEBAR */

section[data-testid="stSidebar"]{

background:#06101F;

}

/* SELECT */

.stSelectbox{

border-radius:12px;

}

</style>
""",
unsafe_allow_html=True)

with st.sidebar:

    st.markdown(
        """
# ⚜️ Control Center

Version 1.0

Built & Designed by

### Moazzin Hussain

---

### Supported Formats

• Draft Resolution  
• Joint Public Directive  
• PNA Bill  

---

Official Conference Formatter
"""
    )

# -----------------------------------
# TITLE
# -----------------------------------

st.markdown(
"""
<div class='main-title'>
🌍 Moazzin MUN Formatter
</div>

<div class='subtitle'>

Convert raw delegate text into
conference-ready diplomatic documents

</div>
""",
unsafe_allow_html=True
)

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
    st.markdown("---")

st.markdown(
"""
<div style='
text-align:center;
color:#C9A227;
padding-top:20px;
padding-bottom:20px;
'>

Built & Designed by Moazzin Hussain

<br>

Moazzin MUN Formatter • Version 1.0

</div>
""",
unsafe_allow_html=True
)