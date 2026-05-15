from groq import Groq
import streamlit as st

# Read API key from Streamlit secrets
api_key = st.secrets["GROQ_API_KEY"]

# Create Groq client
client = Groq(api_key=api_key)


def generate_response(query, documents):

    if not documents:
        return "Access Denied or No Authorized Data Found."

    context = "\n\n".join(
        [doc.page_content for doc in documents]
    )

    sources = list(
        set([doc.metadata["source"] for doc in documents])
    )

    prompt = f"""
You are an enterprise AI assistant.

Answer ONLY from the provided context.

If information is unavailable, say:
'I could not find authorized information.'

Context:
{context}

Question:
{query}

Provide concise answer with citations.
"""

    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    answer = completion.choices[0].message.content

    citation_text = "\n\nSources:\n"

    for src in sources:
        citation_text += f"- {src}\n"

    return answer + citation_text