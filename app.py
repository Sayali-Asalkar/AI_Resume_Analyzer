import html
import streamlit as st

from resume_parser import extract_text
from text_cleaner import clean_text
from skill_extractor import extract_skills
from job_matcher import match_jobs
from roadmap_generator import generate_roadmap

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Smart Career Assistant",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# HELPER FUNCTIONS
def safe(value):
    """Safely display dynamic text inside HTML."""
    return html.escape(str(value))

def display_topics(value):
    """Display roadmap topics whether they are text or a list."""
    if isinstance(value, (list, tuple)):
        return ", ".join(str(item) for item in value)
    return str(value)

def metric_card(label, value, note, icon):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-top">
                <span class="metric-icon">{icon}</span>
                <span class="metric-label">{safe(label)}</span>
            </div>
            <div class="metric-value">{safe(value)}</div>
            <div class="metric-note">{safe(note)}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

def section_heading(eyebrow, title, description=None):
    description_html = (
        f'<p class="section-description">{safe(description)}</p>'
        if description else ""
    )
    st.markdown(
        f"""
        <div class="section-heading">
            <div class="section-eyebrow">{safe(eyebrow)}</div>
            <div class="section-title">{safe(title)}</div>
            {description_html}
        </div>
        """,
        unsafe_allow_html=True
    )

# CUSTOM CSS - PREMIUM LIGHT UI
st.markdown("""
<style>

/* ---------- Global ---------- */

/* =====================================================
   RESUMEIQ - CLEAN PREMIUM LIGHT UI
   ===================================================== */

:root {
    --ink: #17233f;
    --muted: #71809b;
    --blue: #4263eb;
    --purple: #7958d8;
    --line: #e8ecf5;
    --surface: #ffffff;
}

/* GLOBAL */

/* BODY TOP MARGIN */
            
[data-testid="stAppViewContainer"] .main .block-container {
    margin-top: 20px;
}
.stApp {
    background:
        radial-gradient(circle at 88% 4%, rgba(117, 102, 232, 0.08), transparent 24%),
        #f6f8fd;
    color: var(--ink);
    font-size: 16px;
}

.block-container {
    max-width: 1320px;
    padding-top: 20px !important;
    padding-bottom: 2rem;
}

[data-testid="stHeader"] {
    background: rgba(246, 248, 253, 0.85);
}

h1, h2, h3, h4, p, label {
    font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: #ffffff;
    border-right: 1px solid #e9edf5;
}

[data-testid="stSidebar"] > div {
    padding-top: 1.2rem;
}

.brand-logo {
    width: 46px;
    height: 46px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 14px;
    color: white;
    font-size: 23px;
    background: linear-gradient(135deg, #4263eb, #8865df);
    box-shadow: 0 8px 18px rgba(66, 99, 235, 0.22);
}

.brand-name {
    color: #21345f;
    font-size: 27px;
    font-weight: 850;
    letter-spacing: -0.8px;
}

.brand-caption {
    color: #8995aa;
    font-size: 13px;
    margin-top: -3px;
}

.sidebar-label {
    color: #7c89a0;
    font-size: 20px;
    font-weight: 800;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin: 18px 2px 10px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] > div {
    gap: 5px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    color: #53627c !important;
    font-size: 16px !important;
    font-weight: 600;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {
    background: #eef2ff;
    border-radius: 10px;
}

/* PAGE HEADINGS */

.page-kicker {
    color: #536ee0;
    font-size: 13px;
    font-weight: 800;
    letter-spacing: 1.5px;
    margin-bottom: 5px;
}

.page-title {
    color: #1d2d50;
    font-size: clamp(34px, 3.6vw, 48px);
    line-height: 1.15;
    font-weight: 850;
    letter-spacing: -1.5px;
    margin: 0;
}

.page-subtitle {
    color: #7a879e;
    font-size: 16px;
    line-height: 1.6;
    margin: 7px 0 16px;
}

.section-heading {
    margin: 22px 0 12px;
}

.section-eyebrow {
    color: #7184d9;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 1.4px;
    margin-bottom: 4px;
}

.section-title {
    color: #23365c;
    font-size: 25px;
    font-weight: 800;
    letter-spacing: -0.5px;
}

.section-description {
    color: #8792a7;
    font-size: 15px;
    margin-top: 4px;
}

/* HERO SECTION */

.hero {
    position: relative;
    overflow: hidden;
    background: linear-gradient(115deg, #eaf0ff, #f0edff 55%, #f8efff);
    border: 1px solid #e0e6fb;
    border-radius: 21px;
    padding: 27px 30px;
    margin: 10px 0 18px;
}

.hero:after {
    content: "";
    position: absolute;
    width: 210px;
    height: 210px;
    right: -65px;
    top: -105px;
    border-radius: 50%;
    background: rgba(255,255,255,0.38);
}

.hero-tag {
    display: inline-block;
    background: rgba(255,255,255,0.72);
    color: #5268c7;
    border: 1px solid rgba(100,120,210,0.16);
    border-radius: 30px;
    padding: 6px 12px;
    font-size: 13px;
    font-weight: 800;
    margin-bottom: 12px;
}

.hero h2 {
    color: #243d79;
    font-size: clamp(28px, 3vw, 38px);
    font-weight: 850;
    letter-spacing: -0.9px;
    line-height: 1.2;
    margin: 0 0 8px;
}

.hero p {
    color: #68799d;
    font-size: 16px;
    line-height: 1.7;
    max-width: 720px;
    margin: 0;
}

/* CARDS */

.metric-card,
.feature-card {
    background: #ffffff;
    border: 1px solid #e8ecf4;
    border-radius: 16px;
    box-shadow: 0 5px 18px rgba(39, 57, 100, 0.045);
}

.metric-card {
    padding: 17px;
    min-height: 135px;
}

.metric-top {
    display: flex;
    align-items: center;
    gap: 10px;
}

.metric-icon {
    width: 36px;
    height: 36px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    border-radius: 11px;
    background: #eef2ff;
    font-size: 17px;
}

.metric-label {
    color: #7c89a0;
    font-size: 14px;
    font-weight: 700;
}

.metric-value {
    color: #263d76;
    font-size: 30px;
    font-weight: 850;
    margin-top: 10px;
}

.metric-note {
    color: #98a2b4;
    font-size: 13px;
    margin-top: 2px;
}

.feature-card {
    padding: 19px;
    min-height: 175px;
    height: 100%;
}

.feature-icon {
    width: 43px;
    height: 43px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: #eef2ff;
    border-radius: 13px;
    font-size: 21px;
    margin-bottom: 12px;
}

.feature-card h3 {
    color: #2a3e69;
    font-size: 19px;
    font-weight: 800;
    margin: 0 0 6px;
}

.feature-card p {
    color: #7c899f;
    font-size: 15px;
    line-height: 1.6;
    margin: 0;
}

/* RESUME UPLOAD */

.upload-panel {
    background: #ffffff;
    border: 1px solid #e4e9f4;
    border-radius: 17px;
    padding: 18px;
    box-shadow: 0 5px 18px rgba(39, 57, 100, 0.04);
    margin-bottom: 10px;
}

.upload-heading {
    color: #2b3f68;
    font-size: 19px;
    font-weight: 800;
    margin-bottom: 4px;
}

.upload-hint {
    color: #8a96aa;
    font-size: 14px;
    margin-bottom: 8px;
}

[data-testid="stFileUploader"] {
    background: #f9faff;
    border: 1.5px dashed #b9c6ee;
    border-radius: 14px;
    padding: 10px;
}

[data-testid="stFileUploader"] section {
    background: transparent;
}

/* SKILL BADGES */

.skill-badge {
    display: inline-block;
    background: #edf2ff;
    color: #405bc2;
    border: 1px solid #dce5ff;
    border-radius: 30px;
    padding: 8px 13px;
    margin: 3px 4px;
    font-size: 14px;
    font-weight: 700;
}

/* BEST MATCH */

.best-match {
    background: linear-gradient(115deg, #eaf0ff, #f1edff);
    border: 1px solid #dce4ff;
    border-radius: 18px;
    padding: 22px;
    margin: 8px 0 15px;
}

.best-match-label {
    color: #6679c9;
    font-size: 13px;
    font-weight: 800;
    letter-spacing: 1.3px;
}

.best-match h2 {
    color: #263d78;
    font-size: 28px;
    font-weight: 850;
    margin: 8px 0;
}

.best-match-score {
    color: #4b63d4;
    font-size: 38px;
    font-weight: 900;
}

.best-match p {
    color: #7886a3;
    font-size: 15px;
    margin-top: 5px;
}

/* JOB MATCHING */

.job-match-label {
    color: #6679c9;
    font-size: 15px;
    font-weight: 800;
}

/* ROADMAP */

.roadmap-card {
    background: #ffffff;
    border: 1px solid #e7ebf4;
    border-left: 4px solid #7186e7;
    border-radius: 14px;
    padding: 16px;
    margin-bottom: 10px;
    box-shadow: 0 4px 14px rgba(39, 57, 100, 0.035);
}

.roadmap-step {
    color: #8290a8;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 1.2px;
}

.roadmap-card h3 {
    color: #344e91;
    font-size: 19px;
    font-weight: 800;
    margin: 5px 0 9px;
}

.roadmap-card p {
    color: #71809a;
    font-size: 15px;
    line-height: 1.6;
    margin: 5px 0;
}

/* BUTTONS */

div.stButton > button {
    background: linear-gradient(105deg, #4568e8, #765bd7);
    color: #ffffff;
    border: 0;
    border-radius: 11px;
    min-height: 44px;
    font-size: 15px;
    font-weight: 750;
    box-shadow: 0 5px 14px rgba(76, 98, 211, 0.17);
    transition: all 0.2s ease;
}

div.stButton > button:hover {
    color: #ffffff;
    border: 0;
    transform: translateY(-1px);
    box-shadow: 0 8px 18px rgba(76, 98, 211, 0.24);
}

/* STREAMLIT METRICS */

[data-testid="stMetric"] {
    background: #ffffff;
    border: 1px solid #e8ecf4;
    border-radius: 14px;
    padding: 13px 15px;
    box-shadow: 0 4px 14px rgba(39, 57, 100, 0.035);
}

[data-testid="stMetricLabel"] {
    color: #7b88a0;
    font-size: 14px;
}

[data-testid="stMetricValue"] {
    color: #2c447e;
    font-size: 28px;
    font-weight: 850;
}

.stProgress > div > div > div > div {
    background: linear-gradient(90deg, #4568e8, #8a6de3);
    border-radius: 20px;
}

/* TEXT READABILITY */

[data-testid="stMain"] div[data-testid="stMarkdownContainer"] > p,
[data-testid="stMain"] div[data-testid="stMarkdownContainer"] li {
    color: #263653 !important;
    font-size: 16px;
    line-height: 1.6;
}

[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] *,
[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] *,
[data-testid="stHelp"],
[data-testid="stAlert"] * {
    color: #344563 !important;
    font-size: 15px;
}

.stTextInput input,
.stTextArea textarea,
.stNumberInput input,
[data-baseweb="select"] *,
[data-baseweb="input"] input {
    color: #263653 !important;
    font-size: 16px !important;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #8995aa !important;
    opacity: 1 !important;
}

[data-testid="stRadio"] label,
[data-testid="stCheckbox"] label,
[data-testid="stSelectbox"] label {
    color: #344563 !important;
    font-size: 15px !important;
}

[data-testid="stAlert"] {
    border-radius: 12px;
}

/* DIVIDERS */

hr {
    border-color: #e7ebf3;
    margin: 14px 0;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #9aa4b6;
    font-size: 13px;
    line-height: 1.6;
    padding: 18px 0 4px;
}
            
/* MAIN BODY TOP SPACING */
[data-testid="stMainBlockContainer"] {
    padding-top: 20px !important;
    margin-top: 20px !important;
}
</style>
""", unsafe_allow_html=True)

# SIDEBAR
if "navigation" not in st.session_state:
    st.session_state["navigation"] = "Dashboard"

with st.sidebar:

    st.markdown("""
    <div style="display:flex; align-items:center; gap:11px;">
        <div class="brand-logo">R</div>
        <div>
            <div class="brand-name">ResumeIQ</div>
            <div class="brand-caption">SMART CAREER ASSISTANT</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="sidebar-label">Workspace</div>',
                unsafe_allow_html=True)

    page = st.radio(
        "Navigation",
        ["Dashboard", "Resume Analyzer", "About Project"],
        key="navigation",
        label_visibility="collapsed"
    )

# DASHBOARD
if page == "Dashboard":
    st.markdown('<div class="page-title">SMART CAREER PLATFORM</div>',
                unsafe_allow_html=True)

    st.markdown("""
    <div class="page-subtitle">
        Turn your resume into a clearer picture of your skills,
        opportunities and learning goals.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="hero">
        <div class="hero-tag">✦ YOUR CAREER, REIMAGINED</div>
        <h2>Discover what your resume<br>can do for your future.</h2>
        <p>
            Analyze your technical skills, explore suitable job roles
            and get a learning roadmap designed around your skill gaps.
        </p>
    </div>
    """, unsafe_allow_html=True)

    section_heading(
        "THE RESUMEIQ EXPERIENCE",
        "Everything you need to move forward",
        "A simple workflow to understand your current career readiness."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">📄</div>
            <h3>Resume intelligence</h3>
            <p>Extract technical skills from your PDF or DOCX resume
            and understand what your profile highlights.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🎯</div>
            <h3>Career matching</h3>
            <p>Compare your detected skills with predefined
            technical job-role requirements.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🗺️</div>
            <h3>Personal roadmap</h3>
            <p>Identify missing skills and get topics and practice
            project suggestions to guide your learning.</p>
        </div>
        """, unsafe_allow_html=True)

# RESUME ANALYZER
elif page == "Resume Analyzer":

    st.markdown('<div class="page-title">Resume Analyzer</div>',
                unsafe_allow_html=True)

    st.markdown("""
    <div class="page-subtitle">
        Upload your resume to reveal your skills, job-role matches
        and personalized learning opportunities.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="upload-panel">
        <div class="upload-heading">Start with your resume</div>
        <div class="upload-hint">
            Choose a PDF or DOCX file. The system will extract its text
            and analyze your technical skills.
        </div>
    </div>
    """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Choose your resume",
        type=["pdf", "docx"],
        help="Supported formats: PDF and DOCX."
    )

    if uploaded_file is not None:

        st.success(f"Uploaded: {uploaded_file.name}")

        if st.button("✨  Analyze my resume", use_container_width=True):

            try:
                with st.spinner("Reading your resume and analyzing your skills..."):

                    resume_text = extract_text(uploaded_file)
                    cleaned_text = clean_text(resume_text)

                    if not cleaned_text:
                        st.session_state["analysis_done"] = False
                        st.warning(
                            "No readable text was found. Try another "
                            "PDF or DOCX file."
                        )
                    else:
                        skills = extract_skills(cleaned_text)
                        job_results = match_jobs(skills) if skills else []

                        st.session_state["skills"] = skills
                        st.session_state["job_results"] = job_results
                        st.session_state["analysis_done"] = True

            except Exception as error:
                st.error(f"Analysis failed: {error}")

    # RESULTS
    if st.session_state.get("analysis_done", False):

        skills = st.session_state.get("skills", [])
        job_results = st.session_state.get("job_results", [])

        st.divider()

        if not skills:
            st.warning(
                "No matching technical skills were detected. "
                "Try a resume that includes technical skills."
            )

        elif not job_results:
            st.warning(
                "Skills were detected, but no matching job roles "
                "were returned by the current job-matching dataset."
            )

            section_heading("EXTRACTED PROFILE", "Your detected skills")

            skill_html = "".join(
                f'<span class="skill-badge">{safe(skill)}</span>'
                for skill in skills
            )
            st.markdown(skill_html, unsafe_allow_html=True)

        else:
            best_match = job_results[0]

            section_heading(
                "YOUR RESULTS",
                "Analysis overview",
                "A snapshot of the skills and job roles identified from your resume."
            )

            col1, col2, col3 = st.columns(3)

            with col1:
                metric_card(
                    "Skills detected",
                    len(skills),
                    "Technical skills found",
                    "✦"
                )

            with col2:
                metric_card(
                    "Roles analyzed",
                    len(job_results),
                    "Predefined job roles compared",
                    "▦"
                )

            with col3:
                metric_card(
                    "Top role match",
                    f"{best_match['match_percentage']}%",
                    "Highest skills overlap",
                    "◎"
                )

            section_heading(
                "YOUR SKILL SET",
                "Extracted skills",
                "These are the technical skills identified in your resume."
            )

            skill_html = "".join(
                f'<span class="skill-badge">{safe(skill)}</span>'
                for skill in skills
            )
            st.markdown(skill_html, unsafe_allow_html=True)

            section_heading(
                "CAREER MATCH",
                "Your strongest job-role match",
                "The role with the highest match percentage in this analysis."
            )

            st.markdown(f"""
            <div class="best-match">
                <div class="best-match-label">BEST MATCH FOR YOUR SKILLS</div>
                <h2>{safe(best_match['role'])}</h2>
                <div class="best-match-score">
                    {safe(best_match['match_percentage'])}% Match
                </div>
                <p>
                    Based on the overlap between your detected skills
                    and the predefined requirements for this role.
                </p>
            </div>
            """, unsafe_allow_html=True)

            section_heading(
                "COMPARE YOUR SKILLS",
                "Job-role analysis",
                "Review matched and missing skills for each role."
            )

            for index, result in enumerate(job_results, start=1):

                with st.container(border=True):

                    top_col, score_col = st.columns([3, 1])

                    with top_col:
                        st.markdown(f"### {safe(result['role'])}")

                    with score_col:
                        st.markdown(
                            f'<div class="job-match-label">'
                            f'{safe(result["match_percentage"])}% MATCH'
                            f'</div>',
                            unsafe_allow_html=True
                        )

                    try:
                        percentage = max(
                            0, min(100, int(float(result.get("match_percentage", 0))))
                        )
                    except (TypeError, ValueError):
                        percentage = 0

                    st.progress(percentage)

                    matched_col, missing_col = st.columns(2)

                    with matched_col:
                        st.markdown("**✓ Matched skills**")
                        matched = result.get("matched_skills", [])
                        if matched:
                            st.write(", ".join(map(str, matched)))
                        else:
                            st.caption("No matched skills.")

                    with missing_col:
                        st.markdown("**＋ Skills to develop**")
                        missing = result.get("missing_skills", [])
                        if missing:
                            st.write(", ".join(map(str, missing)))
                        else:
                            st.caption("No missing skills.")

            section_heading(
                "YOUR NEXT STEPS",
                "Personalized learning roadmap",
                "Focus on these missing skills to strengthen your profile for the top matching role."
            )

            missing_for_best_match = best_match.get("missing_skills", [])
            roadmap = generate_roadmap(missing_for_best_match) if missing_for_best_match else []

            if roadmap:

                for index, item in enumerate(roadmap, start=1):

                    st.markdown(f"""
                    <div class="roadmap-card">
                        <div class="roadmap-step">LEARNING STEP {index}</div>
                        <h3>{safe(item['skill'])}</h3>
                        <p><b>Topics to learn:</b>
                        {safe(display_topics(item['topics']))}</p>
                        <p><b>Practice project:</b>
                        {safe(item['practice'])}</p>
                    </div>
                    """, unsafe_allow_html=True)

            else:
                st.success(
                    "You have all the required skills for your "
                    "best matching role according to the current dataset."
                )

            st.caption(
                "Note: Match percentages are calculated using the project's "
                "predefined skill requirements. They are not predictions "
                "of hiring probability."
            )

# ABOUT PROJECT
elif page == "About Project":

    st.markdown('<div class="page-kicker">GET TO KNOW THE PLATFORM</div>',
                unsafe_allow_html=True)

    st.markdown('<div class="page-title">About ResumeIQ</div>',
                unsafe_allow_html=True)

    st.markdown("""
    <div class="page-subtitle">
        A resume analysis and career guidance project built to help
        users understand their technical skills and learning needs.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="hero">
        <div class="hero-tag">✦ PROJECT OVERVIEW</div>
        <h2>Technology meets career planning.</h2>
        <p>
            ResumeIQ extracts technical skills from resumes, compares
            them with predefined job requirements and suggests learning
            topics for skills that are missing.
        </p>
    </div>
    """, unsafe_allow_html=True)

    section_heading("THE PURPOSE", "Project Objective")

    st.write(
        "The AI Resume Analyzer is designed to extract technical "
        "skills from resumes, compare them with predefined job "
        "requirements, and suggest learning topics for missing skills."
    )

    section_heading("BUILT WITH", "Technologies used")

    technologies = [
        ("Python", "Core programming language"),
        ("Streamlit", "Web application framework"),
        ("Pandas", "Data handling"),
        ("PyPDF", "PDF text extraction"),
        ("Python-Docx", "DOCX text extraction"),
        ("Regular Expressions", "Text processing")
    ]

    tech_cols = st.columns(3)

    for index, (technology, description) in enumerate(technologies):
        with tech_cols[index % 3]:
            st.markdown(f"""
            <div class="feature-card" style="min-height:125px;margin-bottom:14px;">
                <h3>{safe(technology)}</h3>
                <p>{safe(description)}</p>
            </div>
            """, unsafe_allow_html=True)

    section_heading("WHAT IT OFFERS", "Main features")

    features = [
        "Resume upload and text extraction",
        "Technical skill identification",
        "Job-role matching",
        "Match percentage calculation",
        "Missing skill identification",
        "Personalized learning roadmap"
    ]

    for feature in features:
        st.markdown(f"- {feature}")

    st.markdown("""
    <div class="footer">
        ResumeIQ · AI Resume Analyzer · Version 1.0
        <br>
        Built to support smarter career decisions.
    </div>
    """, unsafe_allow_html=True)

# FOOTER
if page != "About Project":
    st.markdown("""
    <div class="footer">
        ResumeIQ · Smart Career Assistant
        <br>
        Analyze your skills. Explore your opportunities. Keep growing.
    </div>
    """, unsafe_allow_html=True)