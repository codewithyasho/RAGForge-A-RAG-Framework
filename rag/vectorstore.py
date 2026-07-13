from langchain_community.vectorstores import FAISS

from config import FAISS_PATH


def create_vectorstore(documents, embeddings):

    return FAISS.from_documents(
        documents,
        embeddings
    )


def save_vectorstore(vectorstore):

    vectorstore.save_local(
        FAISS_PATH
    )


def load_vectorstore(embeddings):

    return FAISS.load_local(
        FAISS_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )
