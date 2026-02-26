from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
# from google import genai
import google.generativeai as genai
import os
from dotenv import load_dotenv  
            

load_dotenv()
key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=key)

# ---------------- FastAPI ----------------
app = FastAPI(title="AI Study Buddy API")

# Allow all origins (for Streamlit frontend)   <--extra
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# ---------------- Pydantic Model ----------------
class Question(BaseModel):
    question: str

# ---------------- Routes ----------------
@app.get("/")
def home():
    return {"message": "AI Study Buddy API running"}

@app.post("/ABC")
def ask_question(data: Question):
    
    model=genai.GenerativeModel("gemini-3-flash-preview")
    response = model.generate_content(data.question)
    
    return {
        "question": data.question,
        "answer": response.text
    }

