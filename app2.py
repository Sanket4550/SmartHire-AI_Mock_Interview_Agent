"""SmartHire - AI-Powered Mock Interview Platform."""

from html import escape

import requests
import streamlit as st

from questions import questions
from interview_agent import MockInterviewAgent
from report_generator import save_report


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="SmartHire | AI Mock Interview",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# CUSTOM DARK THEME
# ============================================================

st.markdown(
    """
    <style>
    @import url(
        'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap'
    );

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background: #0B1220;
        color: #E5E7EB;
    }

    .block-container {
        max-width: 1350px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    h1, h2, h3, h4 {
        color: #F8FAFC !important;
        font-weight: 700 !important;
    }

    p, label, li {
        color: #CBD5E1;
    }

    /* Hero section */
    .hero {
        padding: 2rem 2.2rem;
        border: 1px solid #293B54;
        border-radius: 20px;
        background: linear-gradient(
            120deg,
            #172554 0%,
            #172D50 55%,
            #164E63 100%
        );
        margin-bottom: 2rem;
        box-shadow: 0 12px 35px rgba(0,0,0,0.25);
    }

    .hero h1 {
        color: #FFFFFF !important;
        font-size: 2.25rem;
        margin: 0.5rem 0;
        letter-spacing: -1px;
    }

    .hero p {
        color: #CBD5E1 !important;
        font-size: 1rem;
        line-height: 1.7;
    }

    .eyebrow {
        color: #93C5FD;
        font-size: 0.75rem;
        font-weight: 700;
        letter-spacing: 0.15em;
        text-transform: uppercase;
    }

    /* Panels */
    .panel {
        background: #172338;
        border: 1px solid #293B54;
        border-radius: 15px;
        padding: 1.3rem 1.5rem;
        margin-bottom: 1rem;
    }

    .muted {
        color: #94A3B8 !important;
        font-size: 0.9rem;
        line-height: 1.6;
    }

    .question-label {
        color: #60A5FA !important;
        font-size: 0.76rem;
        font-weight: 700;
        letter-spacing: 0.1em;
        text-transform: uppercase;
    }

    .question-text {
        color: #F8FAFC !important;
        font-size: 1.3rem;
        font-weight: 700;
        line-height: 1.6;
        margin-top: 0.7rem;
    }

    /* Metrics */
    div[data-testid="stMetric"] {
        background: #172338;
        border: 1px solid #293B54;
        padding: 1.2rem;
        border-radius: 14px;
    }

    div[data-testid="stMetricLabel"] {
        color: #94A3B8 !important;
    }

    div[data-testid="stMetricValue"] {
        color: #F8FAFC !important;
        font-weight: 700;
    }

    /* Buttons */
    div.stButton > button,
    div.stDownloadButton > button,
    div[data-testid="stFormSubmitButton"] > button {
        background: #2563EB;
        color: #FFFFFF !important;
        border: 1px solid #3B82F6;
        border-radius: 10px;
        min-height: 2.8rem;
        font-weight: 700;
        transition: all 0.2s ease;
    }

    div.stButton > button:hover,
    div.stDownloadButton > button:hover,
    div[data-testid="stFormSubmitButton"] > button:hover {
        background: #1D4ED8;
        color: #FFFFFF !important;
        border-color: #60A5FA;
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(37,99,235,0.25);
    }

    /* Inputs */
    .stTextInput input,
    .stTextArea textarea {
        background: #172338 !important;
        color: #F8FAFC !important;
        border: 1px solid #334155 !important;
        border-radius: 10px !important;
    }

    .stTextInput input::placeholder,
    .stTextArea textarea::placeholder {
        color: #64748B !important;
    }

    .stTextInput input:focus,
    .stTextArea textarea:focus {
        border-color: #3B82F6 !important;
        box-shadow: 0 0 0 1px #3B82F6 !important;
    }

    /* Selectbox */
    [data-baseweb="select"] > div {
        background: #172338 !important;
        border-color: #334155 !important;
        color: #F8FAFC !important;
    }

    [data-testid="stRadio"] label {
        color: #E2E8F0 !important;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: #101B2D;
        border-right: 1px solid #293B54;
    }

    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3 {
        color: #F8FAFC !important;
    }

    section[data-testid="stSidebar"] p {
        color: #94A3B8 !important;
    }

    /* Progress bar */
    .stProgress > div > div > div > div {
        background: #3B82F6;
    }

    /* Expanders */
    [data-testid="stExpander"] {
        background: #172338;
        border: 1px solid #293B54;
        border-radius: 12px;
    }

    [data-testid="stExpander"] summary {
        color: #F8FAFC !important;
    }

    /* Dataframes */
    [data-testid="stDataFrame"] {
        border: 1px solid #293B54;
        border-radius: 12px;
    }

    .stCaption {
        color: #94A3B8 !important;
    }

    hr {
        border-color: #293B54 !important;
    }

    a {
        color: #60A5FA !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def get_topics():
    """Return unique interview topics."""
    return list(dict.fromkeys(item["topic"] for item in questions))


def ollama_is_available():
    """Check whether Ollama is running."""
    try:
        response = requests.get(
            "http://localhost:11434/api/tags",
            timeout=3,
        )
        return response.ok
    except requests.RequestException:
        return False


def initialize_session():
    defaults = {
        "started": False,
        "agent": None,
        "student_name": "",
        "selected_questions": [],
        "question_index": 0,
        "answer_submitted": False,
        "last_evaluation": "",
        "interview_finished": False,
        "report_text": "",
        "report_path": "",
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def reset_interview():
    keys = [
        "started",
        "agent",
        "student_name",
        "selected_questions",
        "question_index",
        "answer_submitted",
        "last_evaluation",
        "interview_finished",
        "report_text",
        "report_path",
    ]

    for key in keys:
        st.session_state.pop(key, None)

    initialize_session()


def finish_interview():
    agent = st.session_state.agent
    report = agent.generate_final_report()

    report_path = save_report(
        st.session_state.student_name,
        report,
    )

    st.session_state.report_text = report
    st.session_state.report_path = report_path
    st.session_state.interview_finished = True


# Initialize session
initialize_session()


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:
    # Use st.html() for HTML markup.
    st.html(
        """
        <h2 style="color:#FFFFFF;">🎯 SmartHire</h2>
        <p style="color:#94A3B8;">
            AI-Powered Interview Platform
        </p>
        """
    )

    st.divider()
    st.markdown("### ⚙️ System Status")

    if ollama_is_available():
        st.success("Ollama is running")
    else:
        st.error("Ollama is offline")
        st.caption("Start Ollama before submitting answers.")

    st.markdown("**AI Model**")
    st.code("llama3", language="text")

    st.divider()
    st.markdown("### 📚 Interview Domains")

    for topic in get_topics():
        st.markdown(f"- {topic}")

    st.divider()
    st.markdown("### 💡 About SmartHire")

    st.caption(
        """
        SmartHire helps candidates prepare for
        technical interviews through AI-powered
        answer evaluation and performance reports.
        """
    )

    st.caption(
        "AI scores are estimates and should be used "
        "as learning feedback, not definitive assessments."
    )


# ============================================================
# HEADER
# ============================================================

st.html(
    """
    <div class="hero">
        <div class="eyebrow">
            ✦ PRACTICE · IMPROVE · SUCCEED
        </div>

        <h1>SmartHire AI Interview Workspace</h1>

        <p>
            Your personal AI interview coach.
            Practice technical questions, improve your answers
            and track your performance with intelligent feedback
            powered by Llama 3.
        </p>
    </div>
    """
)


# ============================================================
# SETUP SCREEN
# ============================================================

if not st.session_state.started:
    left, right = st.columns([1.4, 1], gap="large")

    # LEFT: INTERVIEW SETUP
    with left:
        st.markdown("### 🚀 Start Your Interview")
        st.caption("Configure your personalized technical interview.")

        with st.container(border=True):
            with st.form("interview_setup"):
                student_name = st.text_input(
                    "Candidate Name",
                    placeholder="Enter your full name",
                )

                st.markdown("#### Select Interview Mode")

                mode = st.radio(
                    "Choose your practice style",
                    ["Full interview", "Topic-wise interview"],
                    horizontal=True,
                )

                selected_topic = None

                if mode == "Topic-wise interview":
                    selected_topic = st.selectbox(
                        "Select Technical Domain",
                        get_topics(),
                    )

                st.markdown("---")

                submitted = st.form_submit_button(
                    "🚀 Start Interview",
                    type="primary",
                    use_container_width=True,
                )

        if submitted:
            if not student_name.strip():
                st.error("Please enter your name to start.")
            else:
                chosen = (
                    questions
                    if mode == "Full interview"
                    else [
                        item for item in questions
                        if item["topic"] == selected_topic
                    ]
                )

                if not chosen:
                    st.error("No questions available for this topic.")
                else:
                    st.session_state.student_name = student_name.strip()
                    st.session_state.agent = MockInterviewAgent(
                        student_name.strip()
                    )
                    st.session_state.selected_questions = chosen
                    st.session_state.question_index = 0
                    st.session_state.answer_submitted = False
                    st.session_state.interview_finished = False
                    st.session_state.started = True
                    st.rerun()

    # RIGHT: PLATFORM FEATURES
    with right:
        st.markdown("### ✨ Platform Features")

        features = [
            (
                "01",
                "Technical Questions",
                "Practice Python, ML, DL, LLM, RAG and AI Agent questions.",
            ),
            (
                "02",
                "AI Evaluation",
                "Get intelligent feedback and scores for your answers.",
            ),
            (
                "03",
                "Answer Improvement",
                "Understand missing concepts and improve your responses.",
            ),
            (
                "04",
                "Performance Analytics",
                "Track your scores and download your interview report.",
            ),
        ]

        for number, heading, detail in features:
            st.html(
                f"""
                <div class="panel">
                    <div class="question-label">
                        FEATURE {number}
                    </div>

                    <h4 style="margin:8px 0;color:#F8FAFC;">
                        {escape(heading)}
                    </h4>

                    <div class="muted">
                        {escape(detail)}
                    </div>
                </div>
                """
            )


# ============================================================
# ACTIVE INTERVIEW SCREEN
# ============================================================

elif not st.session_state.interview_finished:
    agent = st.session_state.agent
    selected = st.session_state.selected_questions
    index = st.session_state.question_index

    total = len(selected)
    answered = len(agent.history)

    average = agent.total_score / answered if answered else 0

    # Candidate welcome
    st.markdown(
        f"### 👋 Welcome, {escape(st.session_state.student_name)}"
    )

    st.caption(
        "Stay focused, explain your concepts clearly and do your best."
    )

    # Performance metrics
    m1, m2, m3 = st.columns(3)

    m1.metric("Total Questions", total)
    m2.metric("Answered", answered)
    m3.metric(
        "Average Score",
        f"{average:.1f} / 10" if answered else "—",
    )

    # Progress
    progress = answered / total if total else 0

    st.progress(
        progress,
        text=f"Interview Progress: {answered}/{total} questions completed",
    )

    st.markdown("---")

    # Current question
    if index < total:
        item = selected[index]

        st.html(
            f"""
            <div class="panel">
                <div class="question-label">
                    QUESTION {index + 1} OF {total}
                    &nbsp; | &nbsp;
                    {escape(item["topic"])}
                </div>

                <div class="question-text">
                    {escape(item["question"])}
                </div>
            </div>
            """
        )

        # ANSWER INPUT SCREEN
        if not st.session_state.answer_submitted:
            st.markdown("### ✍️ Your Answer")

            answer = st.text_area(
                "Explain your answer below",
                key=f"answer_{index}",
                height=220,
                placeholder=(
                    "Write your answer here...\n\n"
                    "Explain the concept, give examples "
                    "and include technical details where relevant."
                ),
            )

            if st.button(
                "🚀 Submit Answer for AI Evaluation",
                type="primary",
                use_container_width=True,
            ):
                if not answer.strip():
                    st.warning(
                        "Please enter your answer before submitting."
                    )
                else:
                    with st.spinner(
                        "🤖 Llama 3 is evaluating your answer..."
                    ):
                        try:
                            evaluation = agent.evaluate_answer(
                                item["topic"],
                                item["question"],
                                answer.strip(),
                            )

                            st.session_state.last_evaluation = evaluation
                            st.session_state.answer_submitted = True
                            st.rerun()

                        except Exception as error:
                            st.error(f"Evaluation failed: {error}")
                            st.info(
                                "Check that Ollama is running "
                                "and the configured model is available."
                            )

        # EVALUATION SCREEN
        else:
            st.markdown("### 🤖 AI Evaluation")

            latest = agent.history[-1]

            score_col, topic_col = st.columns(2)

            score_col.metric(
                "Your Score",
                f"{latest['score']} / 10",
            )

            topic_col.metric(
                "Evaluated Topic",
                latest["topic"],
            )

            st.markdown("#### 📝 Detailed Feedback")

            with st.container(border=True):
                st.markdown(st.session_state.last_evaluation)

            st.markdown("---")

            # NEXT QUESTION
            if index + 1 < total:
                if st.button(
                    "➡️ Continue to Next Question",
                    type="primary",
                    use_container_width=True,
                ):
                    st.session_state.question_index += 1
                    st.session_state.answer_submitted = False
                    st.session_state.last_evaluation = ""
                    st.rerun()

            else:
                if st.button(
                    "🏁 Finish Interview & Generate Report",
                    type="primary",
                    use_container_width=True,
                ):
                    with st.spinner(
                        "Generating your performance report..."
                    ):
                        try:
                            finish_interview()
                            st.rerun()
                        except Exception as error:
                            st.error(
                                f"Report generation failed: {error}"
                            )

    else:
        try:
            finish_interview()
            st.rerun()
        except Exception as error:
            st.error(f"Unable to generate report: {error}")

    # COMPLETED ANSWERS
    with st.expander("📚 View Previously Submitted Answers"):
        if not agent.history:
            st.caption("Your submitted answers will appear here.")

        for number, record in enumerate(agent.history, start=1):
            st.markdown(
                f"**Question {number} | {record['topic']} | "
                f"Score: {record['score']}/10**"
            )

            st.write(record["question"])

            with st.expander(f"View Answer {number}"):
                st.markdown("**Your Answer**")
                st.write(record["answer"])

                st.markdown("**AI Feedback**")
                st.markdown(record["evaluation"])

    # END INTERVIEW EARLY
    st.markdown("---")

    if st.button("⏹ End Interview & Generate Report", key="end_early"):
        if agent.history:
            try:
                finish_interview()
                st.rerun()
            except Exception as error:
                st.error(f"Report generation failed: {error}")
        else:
            st.warning(
                "Answer at least one question before generating a report."
            )


# ============================================================
# INTERVIEW COMPLETED / REPORT SCREEN
# ============================================================

else:
    st.success("🎉 Your interview has been completed!")

    st.markdown(f"### Well done, {escape(st.session_state.student_name)}!")

    if st.session_state.report_text:
        st.markdown("#### 📊 Your Performance Report")
        st.markdown(st.session_state.report_text)

    st.caption(
        "Your report has been saved in the reports folder "
        "by the report generator."
    )

    st.divider()

    if st.button(
        "🔄 Start a New Interview",
        type="primary",
        use_container_width=True,
    ):
        reset_interview()
        st.rerun()