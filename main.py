import os

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
from google import genai
from google.genai import types
from google.genai.errors import APIError

app = Flask(__name__)

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
client = genai.Client(api_key=api_key) if api_key else None


@app.route("/")
def hello_world():
    return render_template("index.html")


def generate_content(prompt, system_instruction, temperature):
    if client is None:
        return None, (
            jsonify({
                "error": "GEMINI_API_KEY or GOOGLE_API_KEY is not configured"
            }),
            503,
        )

    try:
        response = client.models.generate_content(
            model=model,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=temperature,
                max_output_tokens=512,
            ),
        )
    except APIError as exc:
        return None, (jsonify({"error": f"Gemini API error: {exc}"}), 502)

    text = (response.text or "").strip()
    if not text:
        return None, (jsonify({"error": "Gemini returned an empty response"}), 502)

    return text, None


@app.route("/ask", methods=["POST"])
def ask():
    question = (request.form.get("question") or "").strip()
    if not question:
        return jsonify({"error": "Question is required"}), 400

    answer, error = generate_content(
        prompt=question,
        system_instruction="Act like a helpful personal assistant",
        temperature=0.7,
    )
    if error:
        return error

    return jsonify({"response": answer}), 200


@app.route("/summarize", methods=["POST"])
def summarize():
    email_text = (request.form.get("email") or "").strip()
    if not email_text:
        return jsonify({"error": "Email text is required"}), 400

    prompt = (
        "Summarize the following email in 2-3 sentences:\n\n"
        f"{email_text}"
    )

    summary, error = generate_content(
        prompt=prompt,
        system_instruction="Act like an expert email assistant",
        temperature=0.3,
    )
    if error:
        return error

    return jsonify({"response": summary}), 200


if __name__ == "__main__":
    app.run(debug=True)