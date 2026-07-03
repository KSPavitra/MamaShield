import google.generativeai as genai

# Replace with your API Key
API_KEY = "YOUR_API_KEY"

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


def ask_ai(question):

    prompt = f"""
You are MamaShield AI.

You help pregnant women.

Rules:

1. Answer in simple English.

2. Keep answers short.

3. If symptoms sound dangerous,
tell the user to consult a doctor immediately.

Question:

{question}
"""

    response = model.generate_content(prompt)

    return response.text