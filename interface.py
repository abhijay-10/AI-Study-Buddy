import streamlit as st
from google import genai
#import google.generativeai as genai
import os
from dotenv import load_dotenv
import time

# API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    st.error("GEMINI_API_KEY not found in .env")
    st.stop()

# you can also do this with genai.configure(api_key=key)
client = genai.Client(api_key=api_key)

st.set_page_config(
    page_title="AI Study Buddy",
    page_icon="🤖",
    layout="wide",  # wide layout for sidebar
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>

/* Wrapper position */
.popup-wrapper {
    position: fixed;
    bottom: 24px;
    right: 24px;
    z-index: 999999;
    font-family: 'Segoe UI', sans-serif;
}
/* Bigger card style popup */
.popup-card {
    width: 340px;                     /* increased width */
    background: #1b1b1b;
    color: #ffffff;
    border-radius: 14px;
    padding: 20px 22px;               /* more padding */
    box-shadow: 0 10px 26px rgba(0,0,0,0.40);
    border: 1px solid rgba(255,255,255,0.06);
    animation: slideUp 0.45s ease, fadeOut 0.5s ease 5s forwards;
}
/* Bigger title */
.popup-title {
    font-weight: 700;
    font-size: 18px;                  /* bigger title */
    color: #a64dff;
    margin-bottom: 6px;
}

/* Bigger message */
.popup-msg {
    font-size: 15px;                  /* bigger text */
    color: #dddddd;
}

/* Animation */
@keyframes slideUp {
    from {opacity: 0; transform: translateY(35px);}
    to {opacity: 1; transform: translateY(0);}
}
@keyframes fadeOut {
    to {opacity: 0; transform: translateY(25px);}
}
</style>

<div class="popup-wrapper">
    <div class="popup-card">
        <div class="popup-title">Welcome 👋</div>
        <div class="popup-msg">AI Study Buddy is ready to help you 🚀</div>
        <div class="popup-msg">Model: gemini-3-flash-preview </div>
        <div class="popup-msg">Version: v1beta </div>
</div>
""", unsafe_allow_html=True)

# css UI
st.markdown("""
<style>
/* Body background */
body { background: linear-gradient(135deg, #74ebd5, #acb6e5); font-family: 'Segoe UI', sans-serif; }

/* Title style */
.stMarkdown h2 { text-align: center; font-size: 48px; font-weight: bold; color: #1b1464; text-shadow: 2px 2px #ffffff88; }

/* Input box style */
.stTextInput>div>div>input { height: 55px; font-size: 20px; border-radius: 12px; border: 2px solid #1b1464; padding: 10px; }



/* Smaller Gradient button style */
.stButton > button {
    background: linear-gradient(90deg, #a64dff, #d4af37);
    color: #ffffff;              /* Normal text = white */
    font-size: 16px;
    padding: 8px 20px;
    border-radius: 8px;
    border: none;
    transition: transform 0.2s, box-shadow 0.2s, color 0.2s;
}

/* Hover effect */
.stButton > button:hover {
    transform: scale(1.05);
    box-shadow: 0px 3px 15px rgba(220, 180, 255, 0.35);
    color: #ffffff;              /* FIX: no red on hover */
}

.stButton > button:active {
    transform: scale(0.98);
    color: #d6b3ff;   /* light purple */
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>

/* Plain answer text — visible on black background */
.answer-box {
    background: none;        /* no card */
    padding: 0;
    margin-top: 10px;
    font-size: 16px;
    color: #f1f1f1;          /* LIGHT text for black background */
    line-height: 1.5;
    white-space: normal;
}

/* Remove extra paragraph gaps */
.answer-box p {
    margin: 4px 0;
}

/* Smooth readable text */
.answer-box * {
    letter-spacing: 0.2px;
}

</style>
""", unsafe_allow_html=True)

# Sidebar 
with st.sidebar:
    st.markdown("""
<h2 style="
    color: #FFD700;
    background: linear-gradient(90deg, #000000, #1a1a1a);
    padding: 12px 18px;
    border-radius: 10px;
    border: 1px solid #FFD700;
    font-weight: 600;
    letter-spacing: 0.5px;
    box-shadow: 0 0 10px rgba(255, 215, 0, 0.4);
">
Information
</h2>
""", unsafe_allow_html=True)
    st.write(' ')

    st.markdown("""
**About this app**  
AI Study Buddy helps you get quick answers to your questions using Google Gemini AI. Perfect for students, learners, and curious minds!

**Tips to ask questions**  
- Be clear and specific  
- Use full sentences  
- Ask one question at a time  

""")

    clear=st.button("🧹 Clear Output", use_container_width=True)
    st.write(" ")
    # st.write("Built by Abhijay Parashar")
    st.markdown("""
<div style="
    text-align: center;
    font-size: 22px;
    font-weight: bold;
    color: #ffffff; /* solid base color for visibility */
    text-shadow:
        0 0 5px #00ffff,
        0 0 10px #ff00ff,
        0 0 15px #ffff00,
        0 0 20px #42f5e6,
        0 0 25px #00ffff;
    padding: 5px 15px;
    display: inline-block;
    border-radius: 5px;
    background: rgba(0,0,0,0.2); /* optional subtle dark backdrop for contrast */
    animation: neonGlow 1.5s ease-in-out infinite alternate;
">
Built by Abhijay Parashar
</div>

<style>
@keyframes neonGlow {
    0% {
        text-shadow: 0 0 5px #00ffff, 0 0 10px #ff00ff, 0 0 15px #ffff00, 0 0 20px #42f5e6, 0 0 25px #00ffff;
    }
    50% {
        text-shadow: 0 0 10px #00ffff, 0 0 15px #ff00ff, 0 0 20px #ffff00, 0 0 25px #42f5e6, 0 0 30px #00ffff;
    }
    100% {
        text-shadow: 0 0 5px #00ffff, 0 0 10px #ff00ff, 0 0 15px #ffff00, 0 0 20px #42f5e6, 0 0 25px #00ffff;
    }
}
</style>
""", unsafe_allow_html=True)
    # import streamlit as st

    st.markdown(
        "<p style='text-align:center; color:gray; font-size:14px;'>Using Streamlit</p>",
        unsafe_allow_html=True
    )


# st.markdown("## AI Study Buddy🤖")
st.markdown(""" 
<div style="
    text-align: center;
    font-size: 60px;
    font-weight: 900;
    letter-spacing: 1px;
    background: linear-gradient(90deg, #f7971e, #ffd200, #f7971e);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    text-shadow: 0 0 6px rgba(255, 215, 0, 0.35);
    animation: glow 2s ease-in-out infinite alternate;
">
AI Study Buddy
</div>

<style>
@keyframes glow {
    from {
        text-shadow: 0 0 4px rgba(255, 215, 0, 0.15);
    }
    to {
        text-shadow: 0 0 10px rgba(255, 215, 0, 0.40);
    }
}
</style>
""", unsafe_allow_html=True)

#input buttons
with st.container():
    st.write("### Ask me anything!")
    question = st.text_input("Type your question here...")

    # Create two equal columns
    col1, col2 = st.columns(2)

    # Make buttons full width
    # with col2:
    generate = st.button("Generate 💡", use_container_width=True)
    # with col2:
    #     clear = st.button("🧹 Clear Output", use_container_width=True)

# Generate Answer via Google Gemini
answer = ""
if generate and question:
    with st.spinner("Generating answer... ⏳"):
        try:
            response = client.models.generate_content(
                model="gemini-3-flash-preview",  # Your Gemini model
                contents=question
            )
            answer = response.text
        except Exception as e:
            if "RESOURCE_EXHAUSTED" in str(e):
                answer = "You have exceeded your daily API quota. Please wait for reset or upgrade your plan."
            else:
                answer = f"Error: {e}"
# Clear functinality
if clear:
    question = ""
    answer = ""
    st.experimental_rerun()

# ----------------------------
# Display Answer
# ----------------------------
if answer:
    st.markdown("### 💡 Answer:")
    st.markdown(f'<div class="answer-box">{answer}</div>', unsafe_allow_html=True)

st.markdown("---")  # line separator

st.markdown(
    """
    <div style='text-align:center; color:gray; font-size:13px;'>
        Powered by <b>Google-Gemini</b><br>
    </div>
    """,
    unsafe_allow_html=True
)
