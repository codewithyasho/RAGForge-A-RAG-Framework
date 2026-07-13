from langchain_community.document_loaders import TextLoader

from langchain_text_splitters import RecursiveCharacterTextSplitter

from config import (
    DATA_PATH,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
)

from rag.embeddings import get_embeddings
from rag.vectorstore import (
    create_vectorstore,
    save_vectorstore,
)


def ingest():

    print("\nLoading documents...")

    loader = TextLoader(DATA_PATH)

    documents = loader.load()

    print(f"Loaded {len(documents)} document(s).")

    print("\nSplitting documents...")

    splitter = RecursiveCharacterTextSplitter(

        chunk_size=CHUNK_SIZE,

        chunk_overlap=CHUNK_OVERLAP

    )

    chunks = splitter.split_documents(documents)

    print(f"Created {len(chunks)} chunks.")

    print("\nLoading embedding model...")

    embeddings = get_embeddings()

    print("Creating FAISS index...")

    vectorstore = create_vectorstore(
        chunks,
        embeddings
    )

    print("Saving FAISS index...")

    save_vectorstore(vectorstore)

    print("\nAIForge ingestion completed successfully!")


if __name__ == "__main__":

    ingest()
