from rag.retriever import get_retriever
from rag.prompt import get_prompt
from llm.gateway import Gateway


class RAGEngine:

    def __init__(self):

        self.retriever = get_retriever()

        self.prompt_template = get_prompt()

        self.gateway = Gateway()

    def chat(self, ip: str, prompt: str) -> dict:

        # 1. Retrieve context
        docs = self.retriever.invoke(prompt)

        context = "\n\n".join([doc.page_content for doc in docs])

        # 2. Format prompt
        formatted_prompt = self.prompt_template.format(
            context=context,
            input=prompt
        )

        # 3. Create message payload
        messages = [{"role": "user", "content": formatted_prompt}]

        # 4. Invoke LLM via Gateway (which handles fallbacks and stats tracking)
        result = self.gateway.chat(
            ip=ip,
            messages=messages
        )

        return result
