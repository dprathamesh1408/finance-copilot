"""
==================================================
Streamlit UI with:
  - Chat interface (message bubbles)
  - Dynamic user input via st.chat_input
  - Session management: named sessions + New Chat button
  - Sidebar: session list, session switcher, New Chat
  - Out-of-scope queries handled by agent's fallback instruction
  - DuckDuckGo search integrated transparently
"""

import streamlit as st
import uuid
from datetime import datetime
from langgraph.checkpoint.memory import InMemorySaver
from finbot_agent import create_finance_agent

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="FinBot — Personal Finance Advisor",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
/* ── Google Fonts ── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

/* ── Global reset ── */
*, *::before, *::after { box-sizing: border-box; }

html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"] {
    background-color: #FFFFFF !important;
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
    color: #0D0D0D !important;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background-color: #F9F9F9 !important;
    border-right: 1px solid #E5E5E5 !important;
    width: 260px !important;
}
[data-testid="stSidebar"] > div { padding: 12px 0 !important; }

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header,
[data-testid="stToolbar"],
[data-testid="stDecoration"] { display: none !important; }

/* ── Main content area ── */
[data-testid="stMainBlockContainer"] {
    max-width: 780px !important;
    margin: 0 auto !important;
    padding: 0 24px 120px 24px !important;
}

/* ── Chat messages ── */
[data-testid="stChatMessage"] {
    background: transparent !important;
    border: none !important;
    border-radius: 0 !important;
    padding: 20px 0 !important;
    gap: 16px !important;
}

/* User message */
[data-testid="stChatMessage"][data-testid*="user"],
[aria-label="user message"] {
    background: transparent !important;
}

/* Avatar */
[data-testid="stChatMessageAvatarUser"],
[data-testid="stChatMessageAvatarAssistant"] {
    width: 32px !important;
    height: 32px !important;
    border-radius: 50% !important;
    font-size: 14px !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    flex-shrink: 0 !important;
}

/* Message text */
[data-testid="stChatMessageContent"] p {
    font-size: 15px !important;
    line-height: 1.65 !important;
    color: #0D0D0D !important;
    margin: 0 0 10px 0 !important;
}

/* Code blocks */
[data-testid="stChatMessageContent"] pre {
    background-color: #F4F4F5 !important;
    border: 1px solid #E4E4E7 !important;
    border-radius: 8px !important;
    padding: 14px 16px !important;
    font-size: 13px !important;
    overflow-x: auto !important;
}
[data-testid="stChatMessageContent"] code {
    background-color: #F4F4F5 !important;
    color: #0D0D0D !important;
    font-size: 13px !important;
    padding: 2px 5px !important;
    border-radius: 4px !important;
}

/* ── Chat input container ── */
[data-testid="stBottom"] {
    background: linear-gradient(to top, #FFFFFF 80%, transparent) !important;
    padding: 16px 0 24px 0 !important;
}
[data-testid="stChatInput"] {
    border: 1px solid #E5E5E5 !important;
    border-radius: 16px !important;
    background: #FFFFFF !important;
    box-shadow: 0 2px 12px rgba(0,0,0,0.07) !important;
    padding: 4px 8px !important;
}
[data-testid="stChatInput"]:focus-within {
    border-color: #10A37F !important;
    box-shadow: 0 0 0 3px rgba(16,163,127,0.12) !important;
}
[data-testid="stChatInput"] textarea {
    font-family: 'Inter', sans-serif !important;
    font-size: 15px !important;
    color: #0D0D0D !important;
    background: transparent !important;
    border: none !important;
    outline: none !important;
    resize: none !important;
    padding: 10px 12px !important;
}
[data-testid="stChatInput"] textarea::placeholder {
    color: #9CA3AF !important;
}

/* ── Sidebar buttons (sessions) ── */
[data-testid="stSidebar"] .stButton > button {
    background: transparent !important;
    border: none !important;
    border-radius: 8px !important;
    color: #374151 !important;
    font-size: 13.5px !important;
    font-weight: 400 !important;
    text-align: left !important;
    padding: 8px 12px !important;
    width: 100% !important;
    transition: background 0.15s !important;
    white-space: nowrap !important;
    overflow: hidden !important;
    text-overflow: ellipsis !important;
}
[data-testid="stSidebar"] .stButton > button:hover {
    background: #EFEFEF !important;
    color: #0D0D0D !important;
}

/* New Chat button – teal accent */
[data-testid="stSidebar"] .stButton > button[kind="primary"] {
    background: #10A37F !important;
    color: #FFFFFF !important;
    font-weight: 600 !important;
    font-size: 14px !important;
    border-radius: 10px !important;
    padding: 10px 16px !important;
}
[data-testid="stSidebar"] .stButton > button[kind="primary"]:hover {
    background: #0E9270 !important;
}

/* Delete button (small icon) */
[data-testid="stSidebar"] .stButton > button[title="Delete session"] {
    width: 28px !important;
    min-width: 28px !important;
    padding: 4px !important;
    color: #9CA3AF !important;
    font-size: 13px !important;
}
[data-testid="stSidebar"] .stButton > button[title="Delete session"]:hover {
    background: #FEE2E2 !important;
    color: #EF4444 !important;
}

/* ── Sidebar text ── */
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] small {
    color: #374151 !important;
    font-size: 13px !important;
}
[data-testid="stSidebar"] .stCaption p {
    color: #9CA3AF !important;
    font-size: 11.5px !important;
}

/* Section labels in sidebar */
.sidebar-section-label {
    font-size: 11px !important;
    font-weight: 600 !important;
    letter-spacing: 0.08em !important;
    text-transform: uppercase !important;
    color: #9CA3AF !important;
    padding: 16px 16px 6px 16px !important;
}

/* ── Dividers ── */
hr { border: none !important; border-top: 1px solid #E5E5E5 !important; margin: 8px 0 !important; }

/* ── Text input (API key) ── */
[data-testid="stSidebar"] .stTextInput input {
    background: #FFFFFF !important;
    border: 1px solid #E5E5E5 !important;
    border-radius: 8px !important;
    font-size: 13px !important;
    color: #374151 !important;
    padding: 8px 10px !important;
}
[data-testid="stSidebar"] .stTextInput input:focus {
    border-color: #10A37F !important;
    box-shadow: 0 0 0 2px rgba(16,163,127,0.15) !important;
}

/* ── Spinner ── */
[data-testid="stSpinner"] p {
    color: #6B7280 !important;
    font-size: 14px !important;
}

/* ── Welcome card suggestions ── */
.suggestion-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
    margin-top: 16px;
}
.suggestion-card {
    background: #F9FAFB;
    border: 1px solid #E5E5E5;
    border-radius: 12px;
    padding: 14px 16px;
    cursor: pointer;
    transition: all 0.15s;
    font-size: 13.5px;
    color: #374151;
    line-height: 1.45;
}
.suggestion-card:hover {
    background: #F0FDF9;
    border-color: #10A37F;
}
.suggestion-card strong {
    display: block;
    color: #0D0D0D;
    font-weight: 600;
    margin-bottom: 2px;
    font-size: 13.5px;
}

/* ── Model badge in header ── */
.model-badge {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    background: #F3F4F6;
    border: 1px solid #E5E5E5;
    border-radius: 20px;
    padding: 3px 10px;
    font-size: 12px;
    font-weight: 500;
    color: #374151;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: #D1D5DB; border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: #9CA3AF; }

/* ── Selectbox in sidebar ── */
[data-testid="stSidebar"] .stSelectbox > div > div {
    background: #FFFFFF !important;
    border: 1px solid #E5E5E5 !important;
    border-radius: 8px !important;
    font-size: 13px !important;
    color: #374151 !important;
}
</style>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# SESSION STATE
# ══════════════════════════════════════════════════════════════════════════════

def _new_session_id() -> str:
    return str(uuid.uuid4())[:8]

def _session_label(sid: str) -> str:
    return st.session_state.session_meta.get(sid, {}).get("name", f"Chat {sid[:6]}")

if "sessions" not in st.session_state:
    st.session_state.sessions = {}
if "session_meta" not in st.session_state:
    st.session_state.session_meta = {}
if "active_session" not in st.session_state:
    st.session_state.active_session = None
if "checkpointer" not in st.session_state:
    st.session_state.checkpointer = InMemorySaver()
if "agent" not in st.session_state:
    st.session_state.agent = create_finance_agent(
        checkpointer=st.session_state.checkpointer
    )

def _create_new_session(name: str = None) -> str:
    sid = _new_session_id()
    count = len(st.session_state.sessions) + 1
    st.session_state.sessions[sid] = []
    st.session_state.session_meta[sid] = {
        "name": name or f"New chat",
        "created": datetime.now().strftime("%b %d, %H:%M"),
    }
    st.session_state.active_session = sid
    return sid

def _get_active_messages():
    sid = st.session_state.active_session
    return st.session_state.sessions.get(sid, []) if sid else []

def _append_message(role: str, content: str):
    sid = st.session_state.active_session
    if sid:
        st.session_state.sessions[sid].append({"role": role, "content": content})

def _auto_name_session(query: str):
    sid = st.session_state.active_session
    if sid:
        name = query[:38].strip() + ("…" if len(query) > 38 else "")
        st.session_state.session_meta[sid]["name"] = name

if not st.session_state.sessions:
    _create_new_session()


# ══════════════════════════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════════════════════════

with st.sidebar:
    # Logo + brand
    st.markdown("""
        <div style="padding: 16px 16px 8px 16px; display:flex; align-items:center; gap:10px;">
            <div style="width:34px;height:34px;background:#10A37F;border-radius:8px;
                        display:flex;align-items:center;justify-content:center;
                        font-size:18px;flex-shrink:0;">💰</div>
            <div>
                <div style="font-weight:700;font-size:15px;color:#0D0D0D;">FinBot</div>
                <div style="font-size:11px;color:#9CA3AF;">Finance Advisor</div>
            </div>
        </div>
    """, unsafe_allow_html=True)

    # New Chat
    if st.button("＋  New chat", type="primary", use_container_width=True, key="new_chat"):
        _create_new_session()
        st.rerun()

    st.divider()

    # Session list
    st.markdown('<div class="sidebar-section-label">Chats</div>', unsafe_allow_html=True)

    for sid in reversed(list(st.session_state.sessions.keys())):
        meta   = st.session_state.session_meta.get(sid, {})
        label  = meta.get("name", f"Chat {sid[:6]}")
        is_active = sid == st.session_state.active_session
        msg_count = len(st.session_state.sessions.get(sid, []))

        col1, col2 = st.columns([11, 2])
        with col1:
            btn_label = f"{'● ' if is_active else ''}{label}"
            btn_style = "primary" if is_active else "secondary"
            if st.button(btn_label, key=f"s_{sid}", use_container_width=True, type=btn_style):
                st.session_state.active_session = sid
                st.rerun()
        with col2:
            if st.button("✕", key=f"d_{sid}", help="Delete session"):
                del st.session_state.sessions[sid]
                del st.session_state.session_meta[sid]
                remaining = list(st.session_state.sessions.keys())
                if remaining:
                    st.session_state.active_session = remaining[-1]
                else:
                    _create_new_session()
                st.rerun()

    st.divider()

    # Model selector
    st.markdown('<div class="sidebar-section-label">Model</div>', unsafe_allow_html=True)
    model_choice = st.selectbox(
        label="model",
        options=["llama3.2"],
        label_visibility="collapsed",
        key="model_select",
    )

    st.divider()
    st.caption("FinBot")


# ══════════════════════════════════════════════════════════════════════════════
# MAIN AREA
# ══════════════════════════════════════════════════════════════════════════════

sid = st.session_state.active_session
messages = _get_active_messages()

# ── Empty state: welcome screen ───────────────────────────────────────────────
if not messages:
    st.markdown("""
        <div style="text-align:center; padding: 60px 0 32px 0;">
            <div style="width:52px;height:52px;background:#10A37F;border-radius:14px;
                        display:inline-flex;align-items:center;justify-content:center;
                        font-size:26px;margin-bottom:20px;">💰</div>
            <h1 style="font-size:28px;font-weight:700;color:#0D0D0D;
                       margin:0 0 8px 0;letter-spacing:-0.5px;">
                How can I help you today?
            </h1>
            <p style="font-size:15px;color:#6B7280;margin:0;">
                Ask me about your spending, savings, investments, or tax planning.
            </p>
        </div>
    """, unsafe_allow_html=True)

    # Suggestion cards using Streamlit columns
    col1, col2 = st.columns(2)
    suggestions = [
        ("📊 Full health check", "Give me a complete financial health check — spending, savings, and investments."),
        ("🚨 Find overspending", "Where am I overspending compared to my budget?"),
        ("🎯 Goal feasibility", "Am I on track to buy an apartment in 3 years?"),
        ("🏛️ Tax savings", "What are my tax saving opportunities this year?"),
    ]
    for i, (title, query) in enumerate(suggestions):
        col = col1 if i % 2 == 0 else col2
        with col:
            if st.button(
                f"{title}\n\n*{query[:55]}…*" if len(query) > 55 else f"{title}\n\n*{query}*",
                key=f"sug_{i}",
                use_container_width=True,
            ):
                if not _get_active_messages():
                    _auto_name_session(query)
                _append_message("user", query)
                st.rerun()

# ── Chat history ──────────────────────────────────────────────────────────────
else:
    for msg in messages:
        is_user = msg["role"] == "user"
        avatar = "👤" if is_user else "💰"
        with st.chat_message(msg["role"], avatar=avatar):
            st.markdown(msg["content"])


# ── Chat input ────────────────────────────────────────────────────────────────
user_input = st.chat_input("Message FinBot…")

if user_input and user_input.strip():
    if not st.session_state.active_session:
        _create_new_session()

    if not _get_active_messages():
        _auto_name_session(user_input)

    _append_message("user", user_input)
    with st.chat_message("user", avatar="👤"):
        st.markdown(user_input)

    with st.chat_message("assistant", avatar="💰"):
        with st.spinner("Thinking…"):
            try:
                # Update model based on sidebar selection
                import os
                model_map = {
                     "Meta": "llama3.2",
                }
                selected_model = model_map.get(
                    st.session_state.get("model_select", "llama3.2"),
                )

                result = st.session_state.agent.invoke(
                    {"messages": [("user", user_input)]},
                    config={"configurable": {"thread_id": st.session_state.active_session}},
                )
                response = result["messages"][-1].content

            except Exception as e: 
                response = f"**An error occurred:**  \n`{str(e)}`"

        st.markdown(response)

    _append_message("assistant", response)
    st.rerun()