"""
gateway.py

LiteLLM Gateway

Responsibilities
----------------
✓ LLM Requests
✓ Automatic Fallbacks
✓ Retry
✓ Timeout
✓ Provider Tracking
✓ Fallback Tracking

Author: Yashodeep
"""

from litellm import completion

from cache.user_manager import UserManager

from config import (
    PRIMARY_MODEL,
    FALLBACK_MODELS
)


class Gateway:

    def __init__(self):

        self.user_manager = UserManager()

    # =====================================================
    # PRIVATE
    # =====================================================

    def _detect_provider(
        self,
        model: str
    ):

        return model.split("/")[0].lower()

    # =====================================================
    # CHAT
    # =====================================================

    def chat(

        self,

        ip: str,

        messages: list,

        temperature: float = 0.2,

        timeout: int = 20,

        retries: int = 3

    ):

        response = completion(

            model=PRIMARY_MODEL,

            messages=messages,

            temperature=temperature,

            timeout=timeout,

            num_retries=retries,

            fallbacks=FALLBACK_MODELS

        )

        # -------------------------
        # Detect Provider
        # -------------------------

        provider = self._detect_provider(
            response.model
        )

        self.user_manager.provider_used(
            ip,
            provider
        )

        # -------------------------
        # Detect Fallback
        # -------------------------

        if response.model != PRIMARY_MODEL:

            self.user_manager.record_fallback(ip)

        # -------------------------
        # Return
        # -------------------------

        return {

            "answer":
                response.choices[0].message.content,

            "provider":
                provider,

            "model":
                response.model
        }
