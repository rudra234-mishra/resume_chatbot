import streamlit as st
import base64
from pathlib import Path
from chat import chatbot

# ---------------- Page Config ----------------

st.set_page_config(
    page_title="Resume AI Assistant",
    page_icon="🤖",
    layout="wide"
)

# ---------------- Image Path ----------------

current_dir = Path(__file__).parent
image_path = current_dir / "liku_pic.jpeg"   # Change if your filename is different

def get_base64_image(path: Path) -> str:
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()

# ---------------- Global Styling ----------------

st.markdown("""
<style>

/* Overall app background - deep slate, less purple, more neutral/professional */
.stApp {
    background: radial-gradient(circle at 20% 10%, #1c2530 0%, #10151c 45%, #0b0e13 100%);
    color: #dfe6ee;
}

/* Sidebar styling */
section[data-testid="stSidebar"] {
    background: #12181f;
    border-right: 1px solid rgba(0, 200, 180, 0.12);
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2 {
    color: #4fd1c5;
}

section[data-testid="stSidebar"] li:hover {
    color: #ffffff;
    transform: translateX(3px);
    transition: all 0.2s ease-in-out;
}

/* Title - teal/gold accent instead of purple */
h1 {
    background: linear-gradient(90deg, #4fd1c5, #f2c94c);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: 800;
}

hr {
    border-color: rgba(79, 209, 197, 0.15) !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #0f9b8e, #14b8a6);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 0.5rem 1rem;
    font-weight: 600;
    transition: all 0.25s ease-in-out;
}

.stButton > button:hover {
    transform: translateY(-2px) scale(1.03);
    box-shadow: 0 6px 18px rgba(20, 184, 166, 0.4);
}

/* Chat bubbles */
div[data-testid="stChatMessage"] {
    background: rgba(255, 255, 255, 0.035);
    border-radius: 14px;
    padding: 0.6rem 1rem;
    margin-bottom: 0.5rem;
    border: 1px solid rgba(79, 209, 197, 0.1);
    transition: all 0.2s ease-in-out;
}

div[data-testid="stChatMessage"]:hover {
    background: rgba(255, 255, 255, 0.06);
}

/* Profile image - sharp rendering + clean framing */
.profile-img-wrapper {
    width: 100%;
    display: flex;
    justify-content: center;
    align-items: center;
}

.profile-img-wrapper img {
    width: 100%;
    max-width: 300px;
    height: auto;
    max-height: 460px;
    object-fit: contain;      /* shows full image, no ugly cropping */
    image-rendering: -webkit-optimize-contrast;
    image-rendering: crisp-edges;
    border-radius: 16px;
    border: 2px solid rgba(79, 209, 197, 0.4);
    box-shadow: 0 10px 28px rgba(0, 0, 0, 0.55);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
    background: #0b0e13;
}

.profile-img-wrapper img:hover {
    transform: scale(1.03);
    box-shadow: 0 14px 36px rgba(79, 209, 197, 0.35);
}

</style>
""", unsafe_allow_html=True)

# ---------------- Header ----------------

col1, col2 = st.columns([3, 2])

with col1:
    st.title("🤖 Resume Chatbot")
    st.caption("Powered by LangChain + PostgreSQL + pgvector")

with col2:
    if image_path.exists():
        img_b64 = get_base64_image(image_path)
        st.markdown(
            f"""
            <div class="profile-img-wrapper">
                <img src="data:image/jpeg;base64,{img_b64}" alt="Candidate Photo">
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        st.warning("Image Not Found")
        st.code(str(image_path))

st.divider()

# ---------------- Sidebar ----------------

with st.sidebar:

    st.header("Resume AI")

    st.write("""
### Example Questions

- Tell me about the candidate

- What are the technical skills?

- Explain the projects

- What certifications are available?

- What is the education?
""")

    st.divider()

    if st.button("🗑 Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# ---------------- Chat History ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---------------- Chat Input ----------------

question = st.chat_input("Ask anything about the resume...")

if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Searching Resume..."):

            try:
                answer = chatbot(question)

            except Exception as e:
                answer = f"❌ Error:\n\n{e}"

            st.markdown(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )