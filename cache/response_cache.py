"""
response_cache.py

Response Cache Layer

Responsibilities
----------------
✓ Cache Responses
✓ Retrieve Responses
✓ Clear Cache
✓ Automatically update UserManager statistics

Author: Yashodeep
"""

from hashlib import sha256

from cache.repository import Repository
from cache.user_manager import UserManager

from config import RESPONSE_CACHE_DIR


class ResponseCache:

    def __init__(self):

        self.repository = Repository(RESPONSE_CACHE_DIR)

        self.user_manager = UserManager()

    # =====================================================
    # PRIVATE
    # =====================================================

    def _key(self, prompt: str):

        return sha256(

            prompt.strip().lower().encode()

        ).hexdigest()

    # =====================================================
    # GET
    # =====================================================

    def get(self, ip: str, prompt: str):

        key = self._key(prompt)

        response = self.repository.get(key)

        if response:

            self.user_manager.cache_hit(ip)

        else:

            self.user_manager.cache_miss(ip)

        return response

    # =====================================================
    # SAVE
    # =====================================================

    def save(

        self,

        prompt: str,

        answer: str

    ):

        key = self._key(prompt)

        self.repository.set(

            key,

            {

                "answer": answer

            }

        )

    # =====================================================
    # DELETE
    # =====================================================

    def delete(

        self,

        prompt: str

    ):

        key = self._key(prompt)

        self.repository.delete(key)

    # =====================================================
    # CLEAR
    # =====================================================

    def clear(self):

        self.repository.clear()

    # =====================================================
    # EXISTS
    # =====================================================

    def exists(

        self,

        prompt: str

    ):

        key = self._key(prompt)

        return self.repository.exists(key)

    # =====================================================
    # TOTAL CACHE
    # =====================================================

    def total_cached_responses(self):

        return self.repository.count()

    # =====================================================
    # ALL CACHE
    # =====================================================

    def get_all(self):

        return self.repository.values()

    # =====================================================
    # DEBUG
    # =====================================================

    def __len__(self):

        return self.repository.count()

    def __repr__(self):

        return f"<ResponseCache size={len(self)}>"
