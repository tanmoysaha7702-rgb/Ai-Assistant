
from groq import Groq
import os
from dotenv import load_dotenv
load_dotenv()
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
LANGUAGE = {
    "python" : "python",
    "java"   : "java",
    "c++"    : "c++",
    "ruby"   : "ruby",
    "javascript": "javascript",
    "c":"c"
}

def language(problem):
    resp = client.chat.completions.create(
        model = "llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": f"What programming language is requested in this problem? Reply with ONE lowercase word only (python, javascript, go, ruby, bash, java, c, c++). If none specified, reply: python\n\n{problem}"}],
        max_tokens = 10
    )

    lang = resp.choices[0].message.content.strip().lower();
    return lang if lang in LANGUAGE else "python";

def detect_problem(text):
    resp = client.chat.completions.create(
        model= "llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": f"Is this a coding/programming problem that needs code to solve? Reply only YES or NO:\n{text}"}],
        max_tokens=5
    )
    return "yes" in resp.choices[0].message.content.lower();

def generate_code(problem):
    lang = language(problem)
    
    resp = client.chat.completions.create(
        model = "llama-3.3-70b-versatile",
        messages= [
            {
                "role": "system",
                "content": "You are an expert programmer. Write clean, well-commented code. Always return complete, working code inside markdown fences."
            },
            {
                "role": "user",
                "content": f"Write a {lang} program for the following:\n\n{problem}\n\nReturn ONLY the code inside ```{lang}``` fences."
            }
        ],
        max_tokens= 2048
    )

    reply = resp.choices[0].message.content.strip()
    return reply