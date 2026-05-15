import pandas as pd
import json
import os

from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document


def detect_department(filename):

    filename = filename.lower()

    if "finance" in filename:
        return "finance"

    elif "hr" in filename:
        return "hr"

    elif "security" in filename:
        return "security"

    return "public"


def load_pdf(path):

    loader = PyPDFLoader(path)

    docs = loader.load()

    department = detect_department(path)

    for doc in docs:
        doc.metadata["source"] = os.path.basename(path)
        doc.metadata["department"] = department

    return docs


def load_csv(path):

    df = pd.read_csv(path)

    docs = []

    department = detect_department(path)

    for _, row in df.iterrows():

        text = " | ".join(
            [f"{col}: {row[col]}" for col in df.columns]
        )

        docs.append(
            Document(
                page_content=text,
                metadata={
                    "source": os.path.basename(path),
                    "department": department
                }
            )
        )

    return docs


def load_json(path):

    with open(path, "r") as f:
        data = json.load(f)

    docs = []

    department = detect_department(path)

    for item in data:

        docs.append(
            Document(
                page_content=str(item),
                metadata={
                    "source": os.path.basename(path),
                    "department": department
                }
            )
        )

    return docs