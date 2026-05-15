import streamlit as st
import os

from utils.loader import load_pdf, load_csv, load_json

from utils.retriever import (
    create_chunks,
    create_vectorstore,
    retrieve_documents
)

from utils.generator import generate_response

from utils.rbac import get_allowed_departments


st.set_page_config(
    page_title="Enterprise RAG Assistant",
    layout="wide"
)

st.title("Enterprise RAG Intelligence Assistant")


role = st.selectbox(
    "Select Your Role",
    ["Admin", "Finance", "HR", "Intern"]
)


uploaded_files = st.file_uploader(
    "Upload Enterprise Files",
    type=["pdf", "csv", "json"],
    accept_multiple_files=True
)


all_docs = []


if uploaded_files:

    os.makedirs("uploads", exist_ok=True)

    for file in uploaded_files:

        file_path = os.path.join(
            "uploads",
            file.name
        )

        with open(file_path, "wb") as f:
            f.write(file.getbuffer())

        if file.name.endswith(".pdf"):

            docs = load_pdf(file_path)

        elif file.name.endswith(".csv"):

            docs = load_csv(file_path)

        elif file.name.endswith(".json"):

            docs = load_json(file_path)

        else:
            docs = []

        all_docs.extend(docs)

    chunks = create_chunks(all_docs)

    db = create_vectorstore(chunks)

    st.success("Documents Processed Successfully")


    query = st.text_input(
        "Ask a Question About Enterprise Data"
    )

    if query:

        allowed_departments = get_allowed_departments(role)

        retrieved_docs = retrieve_documents(
            db,
            query,
            allowed_departments
        )

        response = generate_response(
            query,
            retrieved_docs
        )

        st.subheader("Response")

        st.write(response)


        st.subheader("Retrieved Context")

        for doc in retrieved_docs:

            st.info(
                f"""
Source: {doc.metadata['source']}

Department: {doc.metadata['department']}

Content:
{doc.page_content[:500]}
"""
            )