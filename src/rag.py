import google.generativeai as genai
genai.configure(api_key=""xxxxxxxxxxxxxxxx"")
model = genai.GenerativeModel("gemini-2.5-flash")


def generate_answer(context, question):

    prompt = f"""
You are a study assistant.

Answer ONLY from the textbook context provided below.

If the answer is not available in the context,
reply exactly:

Information not found in textbook.

Context:
{context}

Question:
{question}
"""

    response = model.generate_content(prompt)

    return response.text