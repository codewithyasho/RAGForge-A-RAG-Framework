from config import (
    SEARCH_TYPE,
    TOP_K,
    FETCH_K,
    LAMBDA_MULT
)

from rag.embeddings import get_embeddings
from rag.vectorstore import load_vectorstore


def get_retriever():

    embeddings = get_embeddings()

    vectorstore = load_vectorstore(embeddings)

    return vectorstore.as_retriever(

        search_type=SEARCH_TYPE,

        search_kwargs={

            "k": TOP_K,

            "fetch_k": FETCH_K,

            "lambda_mult": LAMBDA_MULT

        }

    )
