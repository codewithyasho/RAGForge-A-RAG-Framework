from langchain_litellm import ChatLiteLLM
from litellm import completion

from config import (
    PRIMARY_MODEL,
    FALLBACK_MODELS,
    TEMPERATURE,
    TIMEOUT,
    MAX_RETRIES
)


class LLMService:

    def __init__(self):

        self.model = PRIMARY_MODEL

        self.temperature = TEMPERATURE

        self.timeout = TIMEOUT

        self.max_retries = MAX_RETRIES

        self.fallbacks = FALLBACK_MODELS

    # ===================================================
    # Native LiteLLM
    # ===================================================

    def completion(self, messages):

        return completion(

            model=self.model,

            messages=messages,

            temperature=self.temperature,

            timeout=self.timeout,

            num_retries=self.max_retries,

            fallbacks=self.fallbacks

        )

    # ===================================================
    # LangChain Model
    # ===================================================

    def get_langchain_model(self):

        return ChatLiteLLM(

            model=self.model,

            temperature=self.temperature,

            timeout=self.timeout,

            num_retries=self.max_retries

        )
