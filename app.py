
import streamlit as st
import html
from database import init_db, get_drafts, save_draft
from agent import run_agent

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="MailMind AI",
    page_icon="✉️",
    layout="wide",
    initial_sidebar_state="expanded"
)

init_db()

if "page_nav" not in st.session_state:
    st.session_state.page_nav = "Dashboard"

if "assistant_result" not in st.session_state:
    st.session_state.assistant_result = None

if "assistant_action" not in st.session_state:
    st.session_state.assistant_action = "Generate Email"


# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background: #101322;
    color: #f4f3ff;
    font-family: 'Inter', sans-serif;
}

[data-testid="stSidebar"] {
    background: #171a2c;
    border-right: 1px solid #2d3047;
}

[data-testid="stSidebar"] > div {
    padding: 25px 18px;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

/* BRAND */

.brand {
    font-size: 25px;
    font-weight: 800;
    color: #f5f3ff;
    margin-top: 12px;
}

.brand span {
    color: #9b82ff;
}

.brand-subtitle {
    color: #9295ae;
    font-size: 9px;
    letter-spacing: 2px;
    margin-top: 4px;
    margin-bottom: 38px;
}

/* SIDEBAR */

.section-label {
    color: #8589a5;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin-top: 25px;
    margin-bottom: 13px;
}

[data-testid="stSidebar"] .stButton > button {
    background: transparent;
    color: #b8bad0;
    border: 1px solid transparent;
    border-radius: 9px;
    text-align: left;
    padding: 10px 13px;
    font-size: 13px;
    font-weight: 600;
}

[data-testid="stSidebar"] .stButton > button[kind="primary"] {
    background: #302858;
    color: #c2b1ff;
    border: 1px solid #7256bb;
}

[data-testid="stSidebar"] .stButton > button:hover {
    background: #292641;
    color: white;
    border: 1px solid #514477;
}

[data-testid="stSidebar"] .stTextInput input {
    background: #20243a;
    color: white;
    border: 1px solid #777b98;
    border-radius: 8px;
}

/* STATUS CARD */

.status-card {
    background: #1c302b;
    border: 1px solid #315849;
    border-radius: 12px;
    padding: 15px;
    margin-top: 35px;
}

.status-title {
    color: #78dfa5;
    font-size: 13px;
    font-weight: 700;
}

.status-description {
    color: #b2c3bb;
    font-size: 11px;
    line-height: 1.7;
    margin-top: 7px;
}

.sidebar-footer {
    color: #737891;
    font-size: 10px;
    margin-top: 30px;
}

/* MAIN HEADER */

.main-heading {
    color: #f5f3ff;
    font-size: 30px;
    font-weight: 800;
    margin-bottom: 5px;
}

.main-subheading {
    color: #a1a5bd;
    font-size: 13px;
    margin-bottom: 25px;
}

/* HERO */

.hero {
    background: linear-gradient(110deg, #252b53, #39316e, #53388d);
    border: 1px solid #51458d;
    border-radius: 17px;
    padding: 29px 30px;
    margin: 15px 0 30px 0;
}

.hero h2 {
    color: white;
    font-size: 24px;
    font-weight: 800;
    margin: 0 0 10px 0;
}

.hero p {
    color: #dedcf5;
    font-size: 13px;
    line-height: 1.8;
    margin: 0;
}

/* SECTION HEADINGS */

.section-heading {
    color: #f3f1ff;
    font-size: 18px;
    font-weight: 700;
    margin: 28px 0 16px 0;
}

/* METRIC CARDS */

.metric-card {
    background: linear-gradient(145deg, #20243a, #191d30);
    border: 1px solid #343953;
    border-radius: 15px;
    padding: 21px;
    min-height: 130px;
}

.metric-icon {
    font-size: 24px;
    margin-bottom: 12px;
}

.metric-label {
    color: #a6a8be;
    font-size: 12px;
    margin-bottom: 7px;
}

.metric-value {
    color: white;
    font-size: 29px;
    font-weight: 800;
}

/* FEATURE CARDS */

.feature-card {
    background: #1b1f32;
    border: 1px solid #30344c;
    border-radius: 14px;
    padding: 20px;
    min-height: 145px;
}

.feature-icon {
    font-size: 24px;
    margin-bottom: 12px;
}

.feature-title {
    color: #f5f4ff;
    font-size: 15px;
    font-weight: 700;
    margin-bottom: 8px;
}

.feature-description {
    color: #a6a8be;
    font-size: 12px;
    line-height: 1.7;
}

/* DRAFT CARDS */

.draft-card {
    background: #1b1f32;
    border: 1px solid #30344c;
    border-radius: 12px;
    padding: 16px 19px;
    margin-bottom: 11px;
}

.draft-title {
    color: #f2f1ff;
    font-size: 14px;
    font-weight: 700;
}

.draft-meta {
    color: #969ab4;
    font-size: 11px;
    margin-top: 7px;
}

/* BUTTONS */

.stButton > button {
    background: linear-gradient(100deg, #7555e8, #9468ed);
    color: white;
    border: none;
    border-radius: 30px;
    padding: 10px 20px;
    font-weight: 700;
    min-height: 42px;
}

.stButton > button:hover {
    background: linear-gradient(100deg, #896af5, #a27af4);
    color: white;
    border: none;
}

/* INPUTS */

.stTextInput input,
.stTextArea textarea {
    background: #20243a;
    color: white;
    border-color: #414662;
}

.stTextInput label,
.stTextArea label,
.stSelectbox label {
    color: #c6c7d8 !important;
}

.stSelectbox div[data-baseweb="select"] {
    background: #20243a;
}

.stExpander {
    background: #1b1f32;
    border: 1px solid #343953;
    border-radius: 10px;
}

footer {
    visibility: hidden;
}
/* Download button visibility */
.stDownloadButton > button {
    background: linear-gradient(100deg, #7555e8, #9468ed) !important;
    color: #ffffff !important;
    border: 1px solid #9b82ff !important;
    border-radius: 30px !important;
    font-size: 14px !important;
    font-weight: 700 !important;
    min-height: 45px !important;
}

.stDownloadButton > button p {
    color: #ffffff !important;
}

.stDownloadButton > button:hover {
    background: #896af5 !important;
    color: #ffffff !important;
}

/* Remove unwanted top white header */
header[data-testid="stHeader"] {
    background: transparent !important;
}

.stApp {
    background-color: #0b1120 !important;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown("""
    <div style="
        background:#8e7cf5;
        width:39px;
        height:39px;
        border-radius:11px;
        display:flex;
        align-items:center;
        justify-content:center;
        font-size:22px;
        color:white;">
        ✉
    </div>

    <div class="brand">MailMind <span>AI</span></div>
    <div class="brand-subtitle">INTELLIGENT EMAIL WORKSPACE</div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-label">NAVIGATION</div>',
        unsafe_allow_html=True
    )

    navigation = [
        ("Dashboard", "▷"),
        ("Email Assistant", "✉"),
        ("Saved Drafts", "▣")
    ]

    for item, icon in navigation:

        selected = st.session_state.page_nav == item

        if st.button(
            f"{icon}   {item}",
            key=f"nav_{item}",
            use_container_width=True,
            type="primary" if selected else "secondary"
        ):
            st.session_state.page_nav = item
            st.rerun()

    page = st.session_state.page_nav

    st.markdown(
        '<div class="section-label">SETTINGS</div>',
        unsafe_allow_html=True
    )

    model = st.text_input(
        "Ollama model",
        value="llama3.2:1b",
        key="ollama_model"
    )

    st.markdown("""
    <div class="status-card">
        <div class="status-title">🟢 Local AI setup</div>
        <div class="status-description">
            Powered by Ollama.<br>
            No paid API key required.
        </div>
    </div>

    <div class="sidebar-footer">
        MailMind AI · Local AI Email Assistant
    </div>
    """, unsafe_allow_html=True)


# =====================================================
# DATABASE METRICS
# =====================================================

drafts = get_drafts()

total_drafts = len(drafts)

emails_generated = sum(
    1 for draft in drafts
    if draft.get("action") == "Generate Email"
)

replies_suggested = sum(
    1 for draft in drafts
    if draft.get("action") == "Suggest Reply"
)


# =====================================================
# DASHBOARD PAGE
# =====================================================

if page == "Dashboard":

    st.markdown("""
    <div class="main-heading">Your Email Workspace 👋</div>
    <div class="main-subheading">
        Manage your emails smarter with your personal AI assistant.
    </div>

    <div class="hero">
        <h2>✨ Your AI Email Assistant</h2>
        <p>
            Create professional emails, generate intelligent replies,
            and organize incoming messages — all powered by local AI.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-heading">Workspace Overview</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    metrics = [
        (col1, "📁", "Total Saved Drafts", total_drafts),
        (col2, "💌", "Emails Generated", emails_generated),
        (col3, "↩️", "Replies Suggested", replies_suggested)
    ]

    for col, icon, label, value in metrics:

        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-icon">{icon}</div>
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-heading">What would you like to do?</div>',
        unsafe_allow_html=True
    )

    f1, f2, f3 = st.columns(3)

    features = [
        (f1, "✨", "Generate Email",
         "Create professional emails in seconds."),
        (f2, "↩️", "Suggest Reply",
         "Generate suitable responses to messages."),
        (f3, "🏷️", "Categorize Email",
         "Identify Work, Personal or Urgent messages.")
    ]

    for col, icon, title, description in features:

        with col:
            st.markdown(f"""
            <div class="feature-card">
                <div class="feature-icon">{icon}</div>
                <div class="feature-title">{title}</div>
                <div class="feature-description">{description}</div>
            </div>
            """, unsafe_allow_html=True)

    if st.button("Open Email Assistant  →"):
        st.session_state.page_nav = "Email Assistant"
        st.rerun()

    st.markdown(
        '<div class="section-heading">Recent Drafts</div>',
        unsafe_allow_html=True
    )

    if drafts:

        for draft in drafts[:5]:

            subject = html.escape(
                str(draft.get("subject") or "Untitled Draft")
            )
            created = html.escape(str(draft.get("created_at", "")))
            action = html.escape(str(draft.get("action", "")))

            st.markdown(f"""
            <div class="draft-card">
                <div class="draft-title">{subject}</div>
                <div class="draft-meta">
                    {created} &nbsp; · &nbsp; {action}
                </div>
            </div>
            """, unsafe_allow_html=True)

    else:
        st.info("No saved drafts yet. Create your first email!")



# =====================================================
# EMAIL ASSISTANT PAGE
# =====================================================

elif page == "Email Assistant":

    st.markdown(
        '<div class="main-heading">Email Assistant ✨</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="main-subheading">'
        'Your personal AI workspace for smarter email communication.'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown("")

    # INPUT SECTION
    with st.container(border=True):

        st.markdown("### ✉️ Compose with AI")

        st.caption(
            "Choose what you want MailMind AI to do and provide your instructions."
        )

        col1, col2 = st.columns(2)

        with col1:
            action = st.selectbox(
                "Choose an action",
                [
                    "Generate Email",
                    "Suggest Reply",
                    "Categorize Email",
                    "Auto-detect"
                ]
            )

        with col2:
            tone = st.selectbox(
                "Select email tone",
                ["Professional", "Friendly", "Formal", "Casual"]
            )

        action_descriptions = {
            "Generate Email": "Create a new email from your instructions.",
            "Suggest Reply": "Generate a suitable reply to an email.",
            "Categorize Email": "Identify the category of an incoming email.",
            "Auto-detect": "Let AI automatically identify the email task."
        }

        st.info(action_descriptions[action])

        user_input = st.text_area(
            "Your instructions or email content",
            height=180,
            placeholder=(
                "Example: Write a professional email requesting "
                "two days of leave due to personal reasons..."
            )
        )

        st.markdown("")

        run_button = st.button(
            "✨ Run AI Assistant",
            use_container_width=True
        )

    # RUN AI
    if run_button:

        if not user_input.strip():
            st.warning("Please enter your instructions or email content.")

        elif not model.strip():
            st.warning("Please enter an Ollama model name.")

        else:

            with st.spinner("🤖 MailMind AI is processing your request..."):

                try:

                    result = run_agent(
                        user_input,
                        action,
                        tone,
                        model.strip()
                    )

                    st.session_state.assistant_result = result
                    st.session_state.assistant_action = action
                    st.session_state.assistant_request = user_input

                    if isinstance(result, dict):

                        st.session_state.edit_subject = result.get(
                            "subject", ""
                        )

                        st.session_state.edit_body = result.get(
                            "body", ""
                        )

                except Exception as error:
                    st.error(f"AI Error: {error}")


    # CLEAR PREVIOUS RESULT
    if st.button("➕ Start New Email", use_container_width=True):

        st.session_state.assistant_result = None
        st.session_state.assistant_action = "Generate Email"
        st.session_state.assistant_request = ""
        st.session_state.edit_subject = ""
        st.session_state.edit_body = ""

        st.rerun()
    # AI RESULT SECTION
    result = st.session_state.assistant_result

    if result is not None:

        st.markdown("")
        st.markdown("---")
        st.markdown("### ✨ AI Generated Result")

        if isinstance(result, dict):

            if result.get("category"):
                st.success(f"📁 Category: {result['category']}")

            if result.get("clarification"):
                st.info(result["clarification"])

            if (
                result.get("subject") is not None
                or result.get("body") is not None
            ):

                with st.container(border=True):

                    st.markdown("#### 📝 Edit Your Email")

                    subject = st.text_input(
                        "Email Subject",
                        key="edit_subject"
                    )

                    body = st.text_area(
                        "Email Body",
                        key="edit_body",
                        height=280
                    )

                    col1, col2 = st.columns(2)

                    with col1:
                        if st.button(
                            "💾 Save Draft",
                            use_container_width=True
                        ):

                            save_draft(
                                st.session_state.assistant_action,
                                st.session_state.assistant_request,
                                subject,
                                body
                            )

                            st.success("Draft saved successfully!")
                            st.rerun()

                    with col2:
                        st.download_button(
                            label="⬇️ Download Email",
                            data=f"Subject: {subject}\n\n{body}",
                            file_name="MailMind_AI_Email.txt",
                            mime="text/plain",
                            use_container_width=True,
                            key="download_generated_email"
                        )

            elif not result.get("category") and not result.get("clarification"):
                st.write(result)

        else:
            st.write(result)



# =====================================================
# SAVED DRAFTS PAGE
# =====================================================

elif page == "Saved Drafts":

    st.markdown(
        '<div class="main-heading">Saved Drafts 📁</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="main-subheading">'
        'Manage, review, and download your saved email drafts.'
        '</div>',
        unsafe_allow_html=True
    )

    # Draft summary
    st.markdown(
        '<div class="section-heading">Draft Overview</div>',
        unsafe_allow_html=True
    )

    draft_col1, draft_col2, draft_col3 = st.columns(3)

    summary = [
        (draft_col1, "📁", "Total Drafts", total_drafts),
        (draft_col2, "✉️", "Emails Generated", emails_generated),
        (draft_col3, "↩️", "Replies Suggested", replies_suggested)
    ]

    for col, icon, label, value in summary:
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-icon">{icon}</div>
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
            </div>
            """, unsafe_allow_html=True)

    # Draft history
    st.markdown(
        '<div class="section-heading">Your Draft History</div>',
        unsafe_allow_html=True
    )

    if drafts:

        search_text = st.text_input(
            "🔍 Search your drafts",
            placeholder="Search by email subject..."
        )

        filtered_drafts = [
            draft for draft in drafts
            if search_text.lower() in (
                draft.get("subject") or ""
            ).lower()
        ]

        if not filtered_drafts:
            st.info("No matching drafts found.")

        for draft in filtered_drafts:

            with st.expander(
                f"✉️ {draft.get('subject') or 'Untitled Draft'}"
            ):

                st.caption(
                    f"{draft.get('created_at', '')} · "
                    f"{draft.get('action', '')}"
                )

                st.markdown("**Original Request**")
                st.write(draft.get("request", ""))

                st.markdown("**Email Subject**")
                st.write(draft.get("subject", ""))

                st.markdown("**Email Body**")

                st.text_area(
                    "Draft content",
                    value=draft.get("body", ""),
                    height=180,
                    key=f"draft_body_{draft.get('id')}"
                )

                st.download_button(
                    "⬇️ Download Draft",
                    data=(
                        f"Subject: {draft.get('subject', '')}\n\n"
                        f"{draft.get('body', '')}"
                    ),
                    file_name=f"MailMind_Draft_{draft.get('id')}.txt",
                    mime="text/plain",
                    key=f"download_{draft.get('id')}"
                )

    else:
        st.info("You haven't saved any drafts yet.")
