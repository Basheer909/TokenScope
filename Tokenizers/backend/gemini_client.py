import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-1.5-flash")

def improve_prompt(trimmed_prompt):

    prompt = f"""
Rewrite the following prompt so it is clearer and better structured.

Prompt:
{trimmed_prompt}
"""

    try:
        response = model.generate_content(prompt)

        return response.text.strip()

    except Exception as e:
        print("Gemini error:", e)

        return trimmed_prompt