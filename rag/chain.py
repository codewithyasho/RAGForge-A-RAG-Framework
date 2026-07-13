from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import (
    create_stuff_documents_chain,
)

from rag.prompt import get_prompt
from rag.retriever import get_retriever

from llm.service import LLMService


def get_chain():

    service = LLMService()

    llm = service.get_langchain_model()

    document_chain = create_stuff_documents_chain(
        llm,
        get_prompt()
    )

    rag_chain = create_retrieval_chain(
        get_retriever(),
        document_chain
    )

    return rag_chain
