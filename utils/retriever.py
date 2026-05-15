from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_community.vectorstores import FAISS

from langchain_community.embeddings import HuggingFaceEmbeddings


embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


def create_chunks(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    return splitter.split_documents(documents)


def create_vectorstore(chunks):

    db = FAISS.from_documents(
        chunks,
        embedding_model
    )

    return db


def retrieve_documents(db, query, allowed_departments):

    results = db.similarity_search(query, k=5)

    authorized_docs = []

    for doc in results:

        if doc.metadata["department"] in allowed_departments:
            authorized_docs.append(doc)

    return authorized_docs