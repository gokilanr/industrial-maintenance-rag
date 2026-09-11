import time

import requests
import streamlit as st


# ============================================================
# Configuration
# ============================================================

API_URL = st.secrets["API_URL"]


# ============================================================
# Page configuration
# ============================================================

st.set_page_config(
    page_title="Industrial Maintenance Assistant",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# Session state
# ============================================================

if "question_input" not in st.session_state:
    st.session_state.question_input = ""


# ============================================================
# Custom CSS
# ============================================================

st.markdown(
    """
<style>

/* ============================================================
   GLOBAL
   ============================================================ */

.stApp {
    background-color: #f8fafc;
}

.main .block-container {
    max-width: 1200px;
    padding-top: 1.5rem;
    padding-bottom: 2.5rem;
}


/* ============================================================
   SIDEBAR
   ============================================================ */

[data-testid="stSidebar"] {
    background-color: #f1f5f9;
    border-right: 1px solid #dbe3ec;
}

.sidebar-subtitle {
    color: #64748b;
    font-size: 0.82rem;
    line-height: 1.5;
}

.sidebar-section {
    color: #64748b;
    font-size: 0.72rem;
    font-weight: 750;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    margin-top: 1.15rem;
    margin-bottom: 0.45rem;
}

.sidebar-item {
    color: #334155;
    font-size: 0.87rem;
    padding: 0.35rem 0;
}

.sidebar-status {
    margin-top: 1.1rem;
    padding: 0.65rem 0.8rem;
    background-color: #ecfdf3;
    border: 1px solid #c7ead1;
    border-radius: 9px;
    color: #237a3b;
    font-size: 0.8rem;
    font-weight: 650;
}

.sidebar-tip {
    margin-top: 1rem;
    padding: 0.85rem;
    background-color: #ffffff;
    border: 1px solid #dbe3ec;
    border-radius: 10px;
    color: #475569;
    font-size: 0.8rem;
    line-height: 1.5;
}


/* ============================================================
   HEADER
   ============================================================ */

.hero-title {
    background-color: #ffffff;
    border: 1px solid #dbe3ec;
    border-radius: 14px 14px 0 0;
    padding: 1.15rem 1.4rem 0.25rem 1.4rem;
    color: #172b4d;
    font-size: 1.9rem;
    font-weight: 780;
    line-height: 1.2;
}

.hero-subtitle {
    background-color: #ffffff;
    border-left: 1px solid #dbe3ec;
    border-right: 1px solid #dbe3ec;
    padding: 0.25rem 1.4rem 0.2rem 1.4rem;
    color: #64748b;
    font-size: 0.93rem;
    line-height: 1.5;
}

.hero-badges {
    background-color: #ffffff;
    border: 1px solid #dbe3ec;
    border-top: none;
    border-radius: 0 0 14px 14px;
    padding: 0.1rem 1.4rem 1.1rem 1.4rem;
    margin-bottom: 1.35rem;
}

.badge {
    display: inline-block;
    margin-top: 0.55rem;
    margin-right: 0.3rem;
    padding: 0.22rem 0.55rem;
    background-color: #eff6ff;
    border: 1px solid #cfe2ff;
    border-radius: 20px;
    color: #1456a0;
    font-size: 0.7rem;
    font-weight: 650;
}


/* ============================================================
   QUESTION
   ============================================================ */

.question-title {
    color: #172b4d;
    font-size: 1.03rem;
    font-weight: 750;
    margin-bottom: 0.25rem;
}

.question-description {
    color: #64748b;
    font-size: 0.82rem;
    margin-bottom: 0.6rem;
}

div[data-testid="stTextArea"] textarea {
    background-color: #ffffff !important;
    border: 1px solid #b8cce3 !important;
    border-radius: 9px !important;
    color: #172b4d !important;
    font-size: 0.94rem !important;
    line-height: 1.5 !important;
}

div[data-testid="stTextArea"] textarea:focus {
    border: 2px solid #2f80ed !important;
    box-shadow: 0 0 0 2px rgba(47, 128, 237, 0.10) !important;
}


/* ============================================================
   BUTTONS
   ============================================================ */

div.stButton > button {
    border-radius: 8px;
    font-weight: 650;
    min-height: 2.3rem;
}

div.stButton > button[kind="primary"] {
    background-color: #1769d1;
    color: #ffffff;
    border: none;
}

div.stButton > button[kind="primary"]:hover {
    background-color: #1258b0;
    color: #ffffff;
}


/* ============================================================
   EXAMPLE QUESTIONS
   ============================================================ */

.examples-title {
    color: #64748b;
    font-size: 0.75rem;
    font-weight: 700;
    margin-top: 0.55rem;
    margin-bottom: 0.4rem;
}


/* ============================================================
   ANSWER
   ============================================================ */

.answer-title {
    color: #237a3b;
    font-size: 1.1rem;
    font-weight: 750;
}

.grounded-badge {
    display: inline-block;
    margin-left: 0.4rem;
    padding: 0.18rem 0.5rem;
    background-color: #ecfdf3;
    border: 1px solid #c7ead1;
    border-radius: 20px;
    color: #237a3b;
    font-size: 0.68rem;
    font-weight: 700;
}


/* ============================================================
   METRICS
   ============================================================ */

.metrics-container {
    margin-top: 0.7rem;
    margin-bottom: 1rem;
}

.metric-card {
    background-color: #ffffff;
    border: 1px solid #dbe3ec;
    border-radius: 10px;
    padding: 0.7rem 0.8rem;
    min-height: 68px;
}

.metric-label {
    color: #64748b;
    font-size: 0.7rem;
    font-weight: 650;
    margin-bottom: 0.15rem;
}

.metric-value {
    color: #172b4d;
    font-size: 1rem;
    font-weight: 750;
}


/* ============================================================
   SOURCES
   ============================================================ */

.sources-header {
    color: #172b4d;
    font-size: 1.08rem;
    font-weight: 750;
    margin-top: 1rem;
    margin-bottom: 0.55rem;
}

.source-count {
    display: inline-block;
    margin-left: 0.3rem;
    padding: 0.18rem 0.5rem;
    background-color: #eef2ff;
    border: 1px solid #d9ddff;
    border-radius: 20px;
    color: #4c51bf;
    font-size: 0.68rem;
    font-weight: 650;
}

.source-section {
    color: #64748b;
    font-size: 0.8rem;
    margin-top: 0.15rem;
}

.excerpt-text {
    background-color: #f8fafc;
    border-left: 3px solid #8bb8e8;
    border-radius: 0 6px 6px 0;
    padding: 0.6rem 0.75rem;
    margin-top: 0.45rem;
    margin-bottom: 0.45rem;
    color: #475569;
    font-size: 0.8rem;
    line-height: 1.5;
}


/* ============================================================
   DIAGNOSTICS
   ============================================================ */

.diagnostic-note {
    color: #64748b;
    font-size: 0.79rem;
    line-height: 1.5;
    margin-bottom: 0.7rem;
}

.trace-step {
    background-color: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 7px;
    padding: 0.4rem 0.6rem;
    margin-bottom: 0.35rem;
    color: #334155;
    font-size: 0.78rem;
}


/* ============================================================
   INFO
   ============================================================ */

.info-card {
    background-color: #ffffff;
    border: 1px solid #dbe3ec;
    border-radius: 10px;
    padding: 0.85rem;
    color: #475569;
    font-size: 0.84rem;
}


/* ============================================================
   FOOTER
   ============================================================ */

.footer {
    border-top: 1px solid #dbe3ec;
    margin-top: 2.3rem;
    padding-top: 0.8rem;
    color: #94a3b8;
    font-size: 0.74rem;
    text-align: center;
}

</style>
""",
    unsafe_allow_html=True,
)


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown("🏭 **Industrial Maintenance**")

    st.markdown(
        """
        <div class="sidebar-subtitle">
            AI-assisted document intelligence for industrial
            maintenance and machine safety.
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.divider()

    st.markdown(
        '<div class="sidebar-section">Knowledge sources</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="sidebar-item">📄 FANUC / CNC Manuals</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="sidebar-item">🛡️ OSHA Machine Safety</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="sidebar-item">⚙️ Maintenance Procedures</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="sidebar-section">Application</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="sidebar-item">✓ Grounded Answers</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="sidebar-item">🔎 Agentic Retrieval</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="sidebar-item">🛡️ Guardrail Protection</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="sidebar-item">☁️ AWS Bedrock</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="sidebar-status">● System ready</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="sidebar-tip">
            <b>💡 Ask specific questions</b><br><br>
            Try alarm codes, diagnostic codes, troubleshooting
            checks, machine hazards, or safeguarding methods.
            Answers are grounded in approved documents.
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# HEADER
# ============================================================

st.markdown(
    '<div class="hero-title">🏭 Industrial Maintenance & Safety Assistant</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="hero-subtitle">Ask questions about approved FANUC, CNC maintenance, troubleshooting, and machine-safety documents.</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="hero-badges">'
    '<span class="badge">AWS Bedrock</span>'
    '<span class="badge">Agentic RAG</span>'
    '<span class="badge">Grounded Answers</span>'
    '<span class="badge">Safety Guardrails</span>'
    '</div>',
    unsafe_allow_html=True,
)


# ============================================================
# QUESTION SECTION
# ============================================================

st.markdown(
    '<div class="question-title">Ask a maintenance or safety question</div>',
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="question-description">
        The assistant searches the approved knowledge base and
        generates an answer using retrieved technical evidence.
    </div>
    """,
    unsafe_allow_html=True,
)

st.text_area(
    "Question",
    placeholder="Example: What does FANUC Alarm 950 indicate?",
    height=105,
    label_visibility="collapsed",
    key="question_input",
)


# ============================================================
# EXAMPLE QUESTIONS
# ============================================================

st.markdown(
    '<div class="examples-title">Example questions</div>',
    unsafe_allow_html=True,
)

col1, col2, col3 = st.columns(3)


with col1:

    if st.button(
        "Alarm 950",
        use_container_width=True,
    ):

        st.session_state.question_input = (
            "What does FANUC Alarm 950 indicate?"
        )

        st.rerun()


with col2:

    if st.button(
        "Machine safeguarding",
        use_container_width=True,
    ):

        st.session_state.question_input = (
            "What are the main methods used to safeguard machinery?"
        )

        st.rerun()


with col3:

    if st.button(
        "PMC diagnostic PC050",
        use_container_width=True,
    ):

        st.session_state.question_input = (
            "What information does PMC diagnostic code PC050 provide?"
        )

        st.rerun()


# ============================================================
# ASK BUTTON
# ============================================================

st.write("")

ask_clicked = st.button(
    "🔎  Ask Assistant",
    type="primary",
)


# ============================================================
# PROCESS REQUEST
# ============================================================

if ask_clicked:

    question = st.session_state.question_input

    if not question.strip():

        st.warning("Please enter a question.")

    else:

        request_start = time.perf_counter()

        with st.spinner(
            "Searching technical documents and generating a grounded answer..."
        ):

            try:

                response = requests.post(
                    API_URL,
                    json={
                        "question": question.strip()
                    },
                    timeout=120,
                )

                response_time = round(
                    time.perf_counter() - request_start,
                    2,
                )


                # ====================================================
                # API ERROR
                # ====================================================

                if response.status_code != 200:

                    try:

                        error_data = response.json()

                    except ValueError:

                        error_data = {
                            "error": response.text
                        }

                    st.error(
                        error_data.get(
                            "error",
                            "The request could not be processed.",
                        )
                    )


                else:

                    data = response.json()

                    answer = data.get(
                        "answer",
                        "",
                    )

                    citations = data.get(
                        "citations",
                        [],
                    )

                    observability = data.get(
                        "observability",
                        {},
                    )


                    # ====================================================
                    # ANSWER
                    # ====================================================

                    with st.container(border=True):

                        st.markdown(
                            """
                            <span class="answer-title">
                                ✓ Grounded Answer
                            </span>
                            <span class="grounded-badge">
                                Document-based
                            </span>
                            """,
                            unsafe_allow_html=True,
                        )

                        st.write("")

                        if answer.strip():

                            # IMPORTANT:
                            # Render the model response as Markdown.
                            # Do NOT escape it or inject HTML here.
                            st.markdown(
                                answer
                            )

                        else:

                            st.markdown(
                                "The available documents do not contain "
                                "enough information to answer this question."
                            )


                    # ====================================================
                    # OBSERVABILITY
                    # ====================================================

                    backend_latency_ms = observability.get(
                        "backend_latency_ms"
                    )

                    if backend_latency_ms is not None:

                        backend_seconds = round(
                            backend_latency_ms / 1000,
                            2,
                        )

                    else:

                        backend_seconds = "—"


                    retrieved_results = observability.get(
                        "retrieved_results",
                        0,
                    )

                    trace_event_count = observability.get(
                        "trace_event_count",
                        0,
                    )

                    trace_failures = observability.get(
                        "trace_failures",
                        0,
                    )

                    trace_warnings = observability.get(
                        "trace_warnings",
                        0,
                    )


                    # ====================================================
                    # DOCUMENT COUNT
                    # ====================================================

                    document_names = set()

                    for source in citations:

                        document_title = source.get(
                            "document_title"
                        )

                        if document_title:

                            document_names.add(
                                document_title
                            )

                    document_count = len(
                        document_names
                    )


                    # ====================================================
                    # METRICS
                    # ====================================================

                    st.markdown(
                        '<div class="metrics-container">',
                        unsafe_allow_html=True,
                    )

                    metric_col1, metric_col2, metric_col3, metric_col4 = (
                        st.columns(4)
                    )


                    with metric_col1:

                        st.markdown(
                            f"""
                            <div class="metric-card">
                                <div class="metric-label">
                                    ⚡ Response time
                                </div>
                                <div class="metric-value">
                                    {response_time} sec
                                </div>
                            </div>
                            """,
                            unsafe_allow_html=True,
                        )


                    with metric_col2:

                        st.markdown(
                            f"""
                            <div class="metric-card">
                                <div class="metric-label">
                                    ⚙️ Backend latency
                                </div>
                                <div class="metric-value">
                                    {backend_seconds} sec
                                </div>
                            </div>
                            """,
                            unsafe_allow_html=True,
                        )


                    with metric_col3:

                        st.markdown(
                            f"""
                            <div class="metric-card">
                                <div class="metric-label">
                                    🔎 Retrieved chunks
                                </div>
                                <div class="metric-value">
                                    {retrieved_results}
                                </div>
                            </div>
                            """,
                            unsafe_allow_html=True,
                        )


                    with metric_col4:

                        st.markdown(
                            f"""
                            <div class="metric-card">
                                <div class="metric-label">
                                    📚 Documents used
                                </div>
                                <div class="metric-value">
                                    {document_count}
                                </div>
                            </div>
                            """,
                            unsafe_allow_html=True,
                        )

                    st.markdown(
                        "</div>",
                        unsafe_allow_html=True,
                    )


                    # ====================================================
                    # PIPELINE DIAGNOSTICS
                    # ====================================================

                    with st.expander(
                        "🔍 Pipeline diagnostics",
                        expanded=False,
                    ):

                        st.markdown(
                            """
                            <div class="diagnostic-note">
                                Operational information from the AWS
                                Bedrock RAG pipeline.
                                Hidden prompts and model reasoning are
                                not exposed.
                            </div>
                            """,
                            unsafe_allow_html=True,
                        )


                        d1, d2, d3 = st.columns(3)


                        with d1:

                            st.metric(
                                "Trace events",
                                trace_event_count,
                            )


                        with d2:

                            st.metric(
                                "Trace failures",
                                trace_failures,
                            )


                        with d3:

                            st.metric(
                                "Trace warnings",
                                trace_warnings,
                            )


                        trace_steps = observability.get(
                            "trace_steps",
                            [],
                        )


                        if trace_steps:

                            st.markdown(
                                "**Agentic trace steps**"
                            )

                            for trace in trace_steps:

                                step = trace.get(
                                    "step",
                                    "UNKNOWN",
                                )

                                status = trace.get(
                                    "status",
                                    "UNKNOWN",
                                )

                                st.markdown(
                                    f"""
                                    <div class="trace-step">
                                        <b>
                                            {step}
                                        </b>
                                        &nbsp; — &nbsp;
                                        {status}
                                    </div>
                                    """,
                                    unsafe_allow_html=True,
                                )


                        request_id = observability.get(
                            "request_id"
                        )


                        if request_id:

                            st.caption(
                                f"Request ID: {request_id}"
                            )


                    # ====================================================
                    # GROUP SOURCES
                    # ====================================================

                    grouped_sources = {}

                    for source in citations:

                        document_title = source.get(
                            "document_title",
                            "Unknown document",
                        )

                        grouped_sources.setdefault(
                            document_title,
                            [],
                        ).append(
                            source
                        )


                    # ====================================================
                    # SOURCES
                    # ====================================================

                    if grouped_sources:

                        source_count = len(
                            grouped_sources
                        )

                        source_word = (
                            "document"
                            if source_count == 1
                            else "documents"
                        )

                        st.markdown(
                            f"""
                            <div class="sources-header">
                                📚 Sources
                                <span class="source-count">
                                    {source_count} {source_word}
                                </span>
                            </div>
                            """,
                            unsafe_allow_html=True,
                        )


                        for (
                            document_title,
                            source_list,
                        ) in grouped_sources.items():

                            with st.expander(
                                f"📄 {document_title}",
                                expanded=False,
                            ):

                                sections = []

                                for source in source_list:

                                    section = source.get(
                                        "section"
                                    )

                                    if (
                                        section
                                        and section not in sections
                                    ):

                                        sections.append(
                                            section
                                        )


                                if sections:

                                    st.markdown(
                                        f"""
                                        <div class="source-section">
                                            <b>Section:</b>
                                            {" • ".join(sections)}
                                        </div>
                                        """,
                                        unsafe_allow_html=True,
                                    )


                                with st.expander(
                                    "Supporting evidence",
                                    expanded=False,
                                ):

                                    seen_excerpts = set()


                                    for source in source_list:

                                        excerpt = source.get(
                                            "excerpt"
                                        )

                                        if not excerpt:

                                            continue

                                        excerpt = excerpt.strip()


                                        if excerpt in seen_excerpts:

                                            continue


                                        seen_excerpts.add(
                                            excerpt
                                        )


                                        # Use Streamlit Markdown here
                                        # so evidence formatting remains
                                        # readable without raw HTML.
                                        st.markdown(
                                            excerpt
                                        )


                    else:

                        st.markdown(
                            """
                            <div class="info-card">
                                No source citations were returned.
                                The assistant may not have found enough
                                document evidence for this question.
                            </div>
                            """,
                            unsafe_allow_html=True,
                        )


            # ========================================================
            # ERROR HANDLING
            # ========================================================

            except requests.exceptions.Timeout:

                st.error(
                    "The request timed out. "
                    "The AWS backend may still be processing the request."
                )


            except requests.exceptions.ConnectionError:

                st.error(
                    "Could not connect to the AWS API. "
                    "Please check the API Gateway endpoint."
                )


            except requests.exceptions.RequestException as e:

                st.error(
                    f"Request failed: {str(e)}"
                )


            except ValueError:

                st.error(
                    "The API returned an invalid response."
                )


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div class="footer">
        Industrial Maintenance & Safety Document Intelligence
        &nbsp;•&nbsp;
        AWS Bedrock RAG
        &nbsp;•&nbsp;
        Guardrail Protected
        &nbsp;•&nbsp;
        v1.0
    </div>
    """,
    unsafe_allow_html=True,
)