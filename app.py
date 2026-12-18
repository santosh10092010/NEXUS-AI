import streamlit as st
from datetime import datetime
from pathlib import Path
import json

st.set_page_config(page_title="NEXUS AI", page_icon="✦", layout="wide")

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)
PROJECTS_FILE = DATA_DIR / "projects.json"

def load_projects():
    if PROJECTS_FILE.exists():
        try:
            return json.loads(PROJECTS_FILE.read_text(encoding="utf-8"))
        except Exception:
            return []
    return []

def save_project(kind, prompt):
    items = load_projects()
    items.insert(0, {
        "type": kind,
        "prompt": prompt,
        "created": datetime.now().strftime("%d %b %Y, %I:%M %p")
    })
    PROJECTS_FILE.write_text(json.dumps(items[:100], indent=2, ensure_ascii=False), encoding="utf-8")

st.markdown("""
<style>
.stApp { background: radial-gradient(circle at 15% 5%, #18234a 0, #090d1b 42%, #070a12 100%); color: #f4f6ff; }
.block-container { padding-top: 2rem; max-width: 1150px; }
h1, h2, h3 { color: #f5f7ff; }
div[data-testid="stSidebar"] { background: #0d1428; }
.nexus-tag { color:#9aaeff; letter-spacing: .22em; font-size: .78rem; font-weight:700; }
.hero { padding: 1.4rem 1.5rem; border: 1px solid #27365f; border-radius: 22px; background: linear-gradient(120deg, rgba(32,49,94,.72), rgba(15,22,43,.78)); }
.small-muted { color:#aab4d1; }
div.stButton > button { border-radius: 12px; border: 1px solid #647ce5; background: #253b82; color: white; }
div.stButton > button:hover { border-color:#9eafff; background:#304a9d; color:white; }
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## ✦ NEXUS AI")
    st.caption("Your creative AI workspace")
    page = st.radio("NAVIGATION", ["Home", "AI Chat", "Music Studio", "Voice Studio", "Image Studio", "Video Studio", "My Projects"])
    st.divider()
    st.caption("FREE STARTER • VERSION 1")
    st.caption("Real AI generation will be connected in a later step.")

if page == "Home":
    st.markdown('<div class="nexus-tag">CREATE • IMAGINE • BUILD</div>', unsafe_allow_html=True)
    st.title("Welcome to NEXUS AI")
    st.markdown('<div class="hero"><h2>One workspace. Many creative possibilities.</h2><p class="small-muted">Chat, plan music, prepare voice-overs, and organize image and video ideas — all in one place.</p></div>', unsafe_allow_html=True)
    st.write("")
    cols = st.columns(3)
    cards = [("💬", "AI Chat", "Ask questions and brainstorm."),
             ("🎵", "Music Studio", "Plan songs and phonk concepts."),
             ("🎙️", "Voice Studio", "Prepare narration scripts."),
             ("🖼️", "Image Studio", "Write image-generation prompts."),
             ("🎬", "Video Studio", "Plan scenes and video scripts."),
             ("📁", "My Projects", "Keep your creative briefs together.")]
    for i, (emoji, title, desc) in enumerate(cards):
        with cols[i % 3]:
            st.markdown(f"### {emoji} {title}")
            st.caption(desc)
    st.info("This first version is a free interface prototype. The creative studios save your ideas; they do not generate finished media yet.")

elif page == "AI Chat":
    st.title("💬 AI Chat")
    st.caption("NEXUS AI conversation workspace")
    if "chat" not in st.session_state:
        st.session_state.chat = [{"role": "assistant", "content": "Hello! I’m NEXUS AI. I can help you brainstorm, explain topics, and plan creative projects. The live AI model connection is the next setup step."}]
    for msg in st.session_state.chat:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])
    prompt = st.chat_input("Message NEXUS AI...")
    if prompt:
        st.session_state.chat.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.write(prompt)
        answer = ("I’ve got your idea: “" + prompt + "”\n\n"
                  "This starter chat is currently in demo mode, so it cannot reason like a connected AI model yet. "
                  "Next we’ll connect a suitable free-tier AI service securely, without putting API keys in public code.")
        st.session_state.chat.append({"role": "assistant", "content": answer})
        with st.chat_message("assistant"):
            st.write(answer)

elif page in ["Music Studio", "Voice Studio", "Image Studio", "Video Studio"]:
    config = {
        "Music Studio": ("🎵", "Describe the track you want to create", "Genre, mood, tempo feel, instruments, and theme..."),
        "Voice Studio": ("🎙️", "What should the voice-over say?", "Paste your narration or describe the voice style..."),
        "Image Studio": ("🖼️", "Describe the image you imagine", "Subject, setting, art style, lighting, and composition..."),
        "Video Studio": ("🎬", "Describe your video idea", "Topic, audience, duration, mood, and key scenes...")
    }
    emoji, heading, hint = config[page]
    st.title(f"{emoji} {page}")
    st.caption("Create and save a project brief")
    title = st.text_input("Project name")
    prompt = st.text_area(heading, placeholder=hint, height=180)
    if st.button("Save project brief", type="primary"):
        if prompt.strip():
            save_project(page, (title.strip() + " — " if title.strip() else "") + prompt.strip())
            st.success("Your project brief has been saved.")
        else:
            st.warning("Please enter a short description first.")

elif page == "My Projects":
    st.title("📁 My Projects")
    projects = load_projects()
    if not projects:
        st.info("No projects yet. Save an idea from one of the Studio sections.")
    else:
        for item in projects:
            with st.container(border=True):
                st.markdown(f"**{item['type']}**  ·  {item['created']}")
                st.write(item["prompt"])
