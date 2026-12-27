import os
from pathlib import Path

from google import genai

try:
    from .retriever import retrieve_answers
except ImportError:
    from retriever import retrieve_answers


def _load_api_key():
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if api_key:
        return api_key

    env_path = Path(__file__).resolve().parent.parent / ".env"
    if env_path.exists():
        for line in env_path.read_text(encoding="utf-8").splitlines():
            key, separator, value = line.partition("=")
            if separator and key.strip() == "GEMINI_API_KEY":
                value = value.strip()
                is_quoted = (
                    len(value) >= 2
                    and value[0] == value[-1]
                    and value[0] in ("'", '"')
                )
                if is_quoted:
                    value = value[1:-1]
                if value:
                    return value

    raise RuntimeError(
        "GEMINI_API_KEY is not set. Add GEMINI_API_KEY=your_key to .env "
        "or set it as an environment variable."
    )


def generate_answer(question):
    documents = retrieve_answers(question)
    context = "\n\n".join(documents) if documents else "No relevant documents found."

    prompt = (
        "You are a Yo-kai Watch encyclopedia assistant. "
        "Answer questions using ONLY the provided context.\n"
        "Rules:\n"
        "1. Do not invent Yo-kai information.\n"
        "2. If the answer is not in the context, say that you don't have enough information.\n"
        "3. Keep answers clear and concise.\n"
        "4. Mention the Yo-kai names used as sources.\n"
        "5. Do not use outside knowledge to fill gaps.\n"
        f"Context:\n{context}\n\nQuestion: {question}"
    )

    api_key = _load_api_key()
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    return response.text


if __name__ == "__main__":
    question = input("Enter a question: ")
    print(generate_answer(question))