# import streamlit as st
# import os
# from dotenv import load_dotenv

# # -------- LangChain Gemini --------
# from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain_core.messages import HumanMessage
# from langchain_core.output_parsers import StrOutputParser
# from langchain_core.prompts import ChatPromptTemplate

# st.set_page_config(
#     page_title="AI Study Buddy",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# # -------- Load .env --------
# load_dotenv()
# # -------- LangSmith Tracing --------
# os.environ["LANGCHAIN_KEY"] = os.getenv('LANGSMITH_API_KEY')
# os.environ["LANGCHAIN_TRACING_V2"] = "true"
# os.environ['GEMINI_API_KEY']=os.getenv('GEMINI_API_KEY')
            

# prompt=ChatPromptTemplate.from_messages([
#     ("system","You are a helpful assistanet. Please respond calmly"),
#     ("user","Question:{question}")
# ])

# # -------- LLM --------
# llm = ChatGoogleGenerativeAI(
#     model="gemini-3-flash-preview",
#     # google_api_key=GEMINI_KEY,
#     temperature=0.7
# )

# output_parser=StrOutputParser()
# chain=prompt|llm|output_parser

# input_text=st.text_input("Type your question here...")

# if input_text:
#     response=chain.invoke({"question":input_text})
#     st.success(response)



import streamlit as st
import os
from dotenv import load_dotenv

# -------- LangChain Gemini --------
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate


# ---------------- Page Config ----------------
st.set_page_config(page_title="AI Study Buddy", layout="wide")


# ---------------- Stunning CSS ----------------
st.markdown("""
<style>

/* Background */
body {
    background: linear-gradient(135deg, #0f172a, #020617);
    color: white;
}

/* Title Glow */
.title {
    text-align: center;
    font-size: 56px;
    font-weight: 900;
    background: linear-gradient(90deg, #38bdf8, #818cf8, #22c55e);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    text-shadow: 0px 0px 20px rgba(56,189,248,0.6);
    margin-bottom: 10px;
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #94a3b8;
    margin-bottom: 30px;
}

/* Chat container */
.chat-box {
    max-height: 520px;
    overflow-y: auto;
    padding: 10px;
}

/* User bubble */
.user-bubble {
    background: linear-gradient(135deg, #2563eb, #3b82f6);
    color: white;
    padding: 14px 18px;
    border-radius: 16px;
    margin: 8px 0;
    text-align: right;
    box-shadow: 0px 4px 15px rgba(59,130,246,0.4);
    font-size: 16px;
}

/* Bot bubble */
.bot-bubble {
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(12px);
    padding: 16px 18px;
    border-radius: 16px;
    margin: 8px 0;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.4);
    font-size: 16px;
    border: 1px solid rgba(255,255,255,0.08);
}

/* Input box */
.stTextInput input {
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid #38bdf8 !important;
    color: white !important;
    border-radius: 12px !important;
    padding: 12px !important;
}

/* Clear button */
.stButton button {
    background: linear-gradient(90deg, #ef4444, #dc2626);
    color: white;
    border-radius: 10px;
    border: none;
    padding: 8px 12px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- Title ----------------
st.markdown("<div class='title'>✨AI Study Buddy✨</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Your Smart Learning Partner — Ask anything about study, coding, or concepts</div>", unsafe_allow_html=True)


# ---------------- Load ENV ----------------
load_dotenv()
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGSMITH_API_KEY")
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["GEMINI_API_KEY"] = os.getenv("GEMINI_API_KEY")


# ---------------- Prompt ----------------
prompt = ChatPromptTemplate.from_messages([
    ("system", """You are an intelligent AI Study Buddy.
    Explain clearly like a teacher. Use simple language. Help in coding, exams, concepts and problem solving.
    Be motivating and friendly."""),
    ("user", "Question: {question}")
])


# ---------------- LLM ----------------
llm = ChatGoogleGenerativeAI(
    model="gemini-3-flash-preview",
    temperature=0.6
)

parser = StrOutputParser()
chain = prompt | llm | parser


# ---------------- Memory ----------------
if "history" not in st.session_state:
    st.session_state.history = []

user_input = st.text_input("💬 Ask your question...", key="input")

# ---------------- Generate ----------------
if user_input:
    st.session_state.history.append(("user", user_input))

    with st.spinner("🤖 Thinking..."):
        reply = chain.invoke({"question": user_input})

    st.session_state.history.append(("bot", reply))


# ---------------- Chat Display ----------------
st.markdown("<div class='chat-box'>", unsafe_allow_html=True)

for role, msg in st.session_state.history:
    if role == "user":
        st.markdown(f"<div class='user-bubble'>🧑 {msg}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='bot-bubble'>🤖 {msg}</div>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)
