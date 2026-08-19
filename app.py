"""
app.py
------
Premium AI Document Workspace UI for the PDF RAG Assistant.

This file is UI-only. All RAG logic lives in rag.py and is used as-is:

    load_pdf(pdf_path, filename)
    split_documents(documents)
    create_vectorstore(chunks)
    search_documents(vectorstore, question, selected_pdfs)
    generate_answer(question, documents)
"""

import os
import tempfile

import streamlit as st
from dotenv import load_dotenv

import rag

# ===========================================================================
# Setup
# ===========================================================================
load_dotenv()
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

st.set_page_config(
    page_title="PDF RAG Assistant",
    page_icon="◉",
    layout="wide",
    initial_sidebar_state="collapsed",
)

UPLOAD_DIR = os.path.join(tempfile.gettempdir(), "pdf_rag_assistant_uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

# ===========================================================================
# Session state
# ===========================================================================
defaults = {
    "uploaded_files": {},      # {filename: saved_path}
    "vectorstore": None,
    "kb_ready": False,
    "chunk_count": 0,
    "processed_files": [],     # filenames included in the current vectorstore
    "answer": None,
    "source_docs": [],
    "question_input": "",
    "last_error": None,
}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ===========================================================================
# 1. Custom CSS — dark AI workspace theme
# ===========================================================================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&display=swap');

    :root {
        --bg: #0B0D0F;
        --panel: #14171A;
        --panel-soft: #191D21;
        --border: rgba(255,255,255,0.08);
        --border-strong: rgba(255,255,255,0.14);
        --accent: #A3E635;
        --accent-soft: rgba(163,230,53,0.12);
        --text: #F2F3F5;
        --text-secondary: #9AA0A6;
        --danger: #F87171;
    }

    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
    .stApp { background: var(--bg); color: var(--text); }

    #MainMenu, footer, header { visibility: hidden; }

    .block-container { padding-top: 1.5rem; padding-bottom: 3rem; max-width: 1200px; }

    h1, h2, h3, h4 { font-family: 'Space Grotesk', sans-serif !important; color: var(--text) !important; }

    /* Header bar */
    .app-header {
        display: flex; align-items: center; justify-content: space-between;
        padding: 0.75rem 0 1.25rem 0; border-bottom: 1px solid var(--border);
        margin-bottom: 1.5rem;
    }
    .app-header .brand { display: flex; align-items: center; gap: 12px; }
    .app-header .brand-icon {
        width: 38px; height: 38px; border-radius: 11px;
        background: linear-gradient(135deg, var(--accent), #6ee7b7);
        display: flex; align-items: center; justify-content: center;
        font-size: 18px; font-weight: 700; color: #0B0D0F;
    }
    .app-header .brand-title { font-family: 'Space Grotesk', sans-serif; font-weight: 600; font-size: 18px; line-height: 1.2; }
    .app-header .brand-subtitle { color: var(--text-secondary); font-size: 12.5px; }
    .status-chip {
        display: inline-flex; align-items: center; gap: 6px;
        background: var(--accent-soft); color: var(--accent);
        border: 1px solid rgba(163,230,53,0.25);
        padding: 5px 12px; border-radius: 999px; font-size: 12px; font-weight: 500;
    }
    .status-chip.offline { background: rgba(248,113,113,0.1); color: var(--danger); border-color: rgba(248,113,113,0.25); }
    .dot { width: 6px; height: 6px; border-radius: 50%; background: currentColor; display: inline-block; }

    /* Section labels */
    .section-label {
        font-size: 11px; letter-spacing: 0.08em; text-transform: uppercase;
        color: var(--text-secondary); font-weight: 600; margin-bottom: 2px;
    }
    .section-sub { color: var(--text-secondary); font-size: 12.5px; margin-bottom: 1rem; }

    /* Glass panel */
    .panel {
        background: var(--panel);
        border: 1px solid var(--border);
        border-radius: 16px;
        padding: 1.1rem 1.2rem;
        backdrop-filter: blur(6px);
    }

    /* Document card */
    .doc-card {
        border: 1px solid var(--border); border-radius: 13px;
        background: var(--panel-soft);
        padding: 0.55rem 0.85rem; margin-bottom: 6px;
        transition: border-color 0.15s ease, background 0.15s ease;
    }
    .doc-card.selected { border-color: rgba(163,230,53,0.4); background: var(--accent-soft); }
    .doc-card .doc-name { font-size: 13px; font-weight: 500; color: var(--text); }
    .doc-card .doc-meta { font-size: 10.5px; color: var(--text-secondary); }

    /* Status panel rows */
    .stat-row { display: flex; justify-content: space-between; padding: 5px 0; font-size: 12.5px; }
    .stat-row .label { color: var(--text-secondary); }
    .stat-row .value { font-weight: 600; color: var(--text); font-family: 'Space Grotesk', sans-serif; }

    /* Response card */
    .response-card {
        border: 1px solid rgba(163,230,53,0.22);
        background: linear-gradient(180deg, rgba(163,230,53,0.05), rgba(20,23,26,0.4));
        border-radius: 18px; padding: 1.4rem 1.5rem; margin-top: 0.5rem;
    }
    .response-card .response-header {
        display: flex; align-items: center; gap: 8px;
        color: var(--accent); font-weight: 600; font-size: 13px;
        letter-spacing: 0.04em; text-transform: uppercase; margin-bottom: 0.75rem;
    }

    /* Source card */
    .source-card {
        border: 1px solid var(--border); border-radius: 14px;
        background: var(--panel-soft); padding: 0.9rem 1.05rem; margin-bottom: 10px;
    }
    .source-card .source-file { font-weight: 500; font-size: 13px; color: var(--text); }
    .source-card .source-page {
        font-size: 10.5px; color: var(--accent); font-weight: 600;
        letter-spacing: 0.04em; text-transform: uppercase;
    }

    /* Empty state */
    .empty-state { text-align: center; padding: 3.5rem 1rem; color: var(--text-secondary); }
    .empty-state .glyph {
        width: 52px; height: 52px; margin: 0 auto 1.1rem auto; border-radius: 15px;
        background: var(--accent-soft); border: 1px solid rgba(163,230,53,0.25);
        display: flex; align-items: center; justify-content: center; font-size: 22px; color: var(--accent);
    }
    .empty-state h3 { color: var(--text) !important; margin-bottom: 0.3rem; }

    /* Buttons */
    .stButton > button {
        border-radius: 10px !important; font-weight: 500 !important;
        border: 1px solid var(--border-strong) !important;
        background: var(--panel-soft) !important; color: var(--text) !important;
        transition: all 0.15s ease !important;
    }
    .stButton > button:hover { border-color: var(--accent) !important; color: var(--accent) !important; }
    .stButton > button[kind="primary"] {
        background: var(--accent) !important; color: #0B0D0F !important;
        border: none !important; font-weight: 600 !important;
    }
    .stButton > button[kind="primary"]:hover { filter: brightness(1.08); }

    /* Text area */
    .stTextArea textarea {
        background: var(--panel-soft) !important; color: var(--text) !important;
        border: 1px solid var(--border) !important; border-radius: 14px !important;
        font-size: 14.5px !important;
    }
    .stTextArea textarea:focus { border-color: var(--accent) !important; box-shadow: 0 0 0 1px var(--accent) !important; }

    /* File uploader */
    [data-testid="stFileUploaderDropzone"] {
        background: var(--panel-soft) !important; border: 1.5px dashed var(--border-strong) !important;
        border-radius: 14px !important;
    }

    hr { border-color: var(--border) !important; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ===========================================================================
# 2. Header
# ===========================================================================
status_class = "status-chip" if OPENROUTER_API_KEY else "status-chip offline"
status_text = "RAG ONLINE" if OPENROUTER_API_KEY else "API KEY MISSING"

st.markdown(
    f"""
    <div class="app-header">
        <div class="brand">
            <div class="brand-icon">◉</div>
            <div>
                <div class="brand-title">PDF RAG Assistant</div>
                <div class="brand-subtitle">Intelligent Document Workspace</div>
            </div>
        </div>
        <span class="{status_class}"><span class="dot"></span>{status_text}</span>
    </div>
    """,
    unsafe_allow_html=True,
)

# ===========================================================================
# Layout: Documents (left) | AI Workspace (right)
# ===========================================================================
left, right = st.columns([1, 2.3], gap="large")

# ---------------------------------------------------------------------
# 3. Documents panel
# ---------------------------------------------------------------------
with left:
    st.markdown('<div class="section-label">Documents</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Manage your knowledge base</div>', unsafe_allow_html=True)

    uploaded = st.file_uploader(
        "＋ Upload PDF",
        type=["pdf"],
        accept_multiple_files=True,
        label_visibility="visible",
    )

    if uploaded:
        for file in uploaded:
            if file.name not in st.session_state.uploaded_files:
                save_path = os.path.join(UPLOAD_DIR, file.name)
                with open(save_path, "wb") as f:
                    f.write(file.getbuffer())
                st.session_state.uploaded_files[file.name] = save_path

    st.markdown("<br>", unsafe_allow_html=True)

    selected_pdfs = []

    if not st.session_state.uploaded_files:
        st.markdown(
            '<div class="doc-card"><span class="doc-meta">No documents uploaded yet.</span></div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown('<div class="section-label">Your Files</div>', unsafe_allow_html=True)
        for filename in list(st.session_state.uploaded_files.keys()):
            checked_key = f"chk_{filename}"
            is_checked = st.session_state.get(checked_key, True)

            card_class = "doc-card selected" if is_checked else "doc-card"
            st.markdown(
                f'<div class="{card_class}"><span class="doc-name">📄 {filename}</span><br>'
                f'<span class="doc-meta">PDF Document</span></div>',
                unsafe_allow_html=True,
            )
            c1, c2 = st.columns([3, 1])
            with c1:
                checked = st.checkbox("Selected", value=is_checked, key=checked_key)
            with c2:
                if st.button("🗑️", key=f"del_{filename}", help=f"Remove {filename}"):
                    os.remove(st.session_state.uploaded_files[filename])
                    del st.session_state.uploaded_files[filename]
                    if filename in st.session_state.processed_files:
                        st.session_state.processed_files.remove(filename)
                    st.rerun()
            if checked:
                selected_pdfs.append(filename)

    st.markdown("<hr>", unsafe_allow_html=True)

    # -------------------------------------------------------------
    # 4. RAG status panel — only real, calculable numbers
    # -------------------------------------------------------------
    kb_state = "READY" if st.session_state.kb_ready else "NOT BUILT"
    st.markdown(
        f"""
        <div class="panel">
            <div class="section-label" style="margin-bottom:8px;">RAG Status</div>
            <div class="stat-row"><span class="label">Documents</span><span class="value">{len(st.session_state.uploaded_files)}</span></div>
            <div class="stat-row"><span class="label">Selected</span><span class="value">{len(selected_pdfs)}</span></div>
            <div class="stat-row"><span class="label">Chunks</span><span class="value">{st.session_state.chunk_count if st.session_state.kb_ready else "—"}</span></div>
            <div class="stat-row"><span class="label">Vector Database</span><span class="value">{kb_state}</span></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # -------------------------------------------------------------
    # 5. Build Knowledge Base
    # -------------------------------------------------------------
    build_clicked = st.button("⚡ Build Knowledge Base", type="primary", use_container_width=True)

    if build_clicked:
        if not st.session_state.uploaded_files:
            st.error("⚠ Please upload at least one PDF.")
        else:
            try:
                with st.status("Building knowledge base...", expanded=True) as status:
                    st.write("◌ Loading PDFs...")
                    all_documents = []
                    for fname, fpath in st.session_state.uploaded_files.items():
                        docs = rag.load_pdf(fpath, fname)
                        all_documents.extend(docs)

                    st.write("◌ Splitting text...")
                    chunks = rag.split_documents(all_documents)

                    st.write("◌ Creating embeddings...")
                    st.write("◌ Storing vectors...")
                    vectorstore = rag.create_vectorstore(chunks)

                    status.update(label="Knowledge Base Ready ✓", state="complete")

                st.session_state.vectorstore = vectorstore
                st.session_state.kb_ready = True
                st.session_state.chunk_count = len(chunks)
                st.session_state.processed_files = list(st.session_state.uploaded_files.keys())
                st.success("✓ Knowledge base built successfully.")
            except Exception as e:
                st.session_state.kb_ready = False
                st.error("Something went wrong while building the knowledge base. Please try again.")
                st.session_state.last_error = str(e)

    if st.session_state.kb_ready:
        st.markdown(
            '<div class="status-chip" style="width:100%; justify-content:center; margin-top:8px;">'
            '<span class="dot"></span>RAG Ready</div>',
            unsafe_allow_html=True,
        )

# ---------------------------------------------------------------------
# 6. AI workspace (right column)
# ---------------------------------------------------------------------
with right:
    st.markdown("### Ask Your Documents")
    st.markdown(
        '<div class="section-sub">Get accurate answers from your selected PDFs.</div>',
        unsafe_allow_html=True,
    )

    question = st.text_area(
        "Question",
        value=st.session_state.question_input,
        placeholder="Ask anything about your documents...",
        label_visibility="collapsed",
        height=110,
        key="question_box",
    )

    # -------------------------------------------------------------
    # 7. Suggested questions
    # -------------------------------------------------------------
    suggestions = [
        "Summarize this document",
        "Explain the main concept",
        "What are the key points?",
        "What is supervised learning?",
    ]
    sug_cols = st.columns(len(suggestions))
    for col, suggestion in zip(sug_cols, suggestions):
        with col:
            if st.button(suggestion, key=f"sug_{suggestion}", use_container_width=True):
                st.session_state.question_input = suggestion
                st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)
    ask_clicked = st.button("Ask Question →", type="primary")

    # -------------------------------------------------------------
    # 8. Ask flow with validation, in order
    # -------------------------------------------------------------
    if ask_clicked:
        st.session_state.question_input = question

        if not st.session_state.uploaded_files:
            st.warning("⚠ Please upload at least one PDF.")
        elif not selected_pdfs:
            st.warning("⚠ Select at least one document to search.")
        elif not st.session_state.kb_ready or st.session_state.vectorstore is None:
            st.warning("⚠ Build the knowledge base before asking questions.")
        elif not question.strip():
            st.warning("⚠ Enter a question first.")
        else:
            try:
                with st.spinner("◌ Searching knowledge base..."):
                    retrieved_docs = rag.search_documents(
                        st.session_state.vectorstore, question, selected_pdfs
                    )
                with st.spinner("◌ Generating AI response..."):
                    answer = rag.generate_answer(question, retrieved_docs)

                st.session_state.answer = answer
                st.session_state.source_docs = retrieved_docs
            except Exception as e:
                st.error("Something went wrong while generating the answer. Please try again.")
                st.session_state.last_error = str(e)
                st.session_state.answer = None
                st.session_state.source_docs = []

    # -------------------------------------------------------------
    # 9. Answer + sources, or empty state
    # -------------------------------------------------------------
    if st.session_state.answer:
        st.markdown(
            f"""
            <div class="response-card">
                <div class="response-header">✦ AI Response</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        # Rendered as real markdown so headings/bullets/code blocks from the
        # LLM display correctly (can't be nested inside the raw HTML above).
        st.markdown(st.session_state.answer)

        with st.expander("📋 Copy Answer"):
            st.code(st.session_state.answer, language=None)

        st.markdown('<div class="section-label" style="margin-top:1.5rem;">Sources</div>', unsafe_allow_html=True)

        if not st.session_state.source_docs:
            st.caption("No source chunks were returned for this answer.")
        else:
            for doc in st.session_state.source_docs:
                filename = doc.metadata.get("filename") or doc.metadata.get("source") or "Unknown document"
                page = doc.metadata.get("page")
                page_label = f"Page {page + 1}" if isinstance(page, int) else "Page —"
                excerpt = doc.page_content.strip()

                st.markdown(
                    f"""
                    <div class="source-card">
                        <div class="source-file">📄 {filename}</div>
                        <div class="source-page">{page_label}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                with st.expander("View source →"):
                    st.write(excerpt)
    else:
        if not st.session_state.uploaded_files:
            st.markdown(
                """
                <div class="empty-state">
                    <div class="glyph">◇</div>
                    <h3>Your AI Document Workspace</h3>
                    <p>Upload PDFs and start asking questions.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )