from rag.chain import get_chain


class RAGEngine:

    def __init__(self):

        self.chain = get_chain()

    def chat(self, prompt: str) -> str:

        response = self.chain.invoke(
            {
                "input": prompt
            }
        )

        return response["answer"]
