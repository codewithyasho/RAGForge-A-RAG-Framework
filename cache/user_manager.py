"""
user_manager.py

Business Logic Layer

Responsibilities
----------------
✓ User Registration
✓ Daily Rate Limiting
✓ User Lookup
✓ Cache Statistics
✓ Provider Statistics
✓ Fallback Statistics

Author: Yashodeep
"""

from hashlib import sha256
from datetime import datetime

from cache.repository import Repository
from config import USER_CACHE_DIR, DAILY_LIMIT


class UserManager:

    def __init__(self):

        self.repository = Repository(USER_CACHE_DIR)

    # ==========================================================
    # PRIVATE HELPERS
    # ==========================================================

    def _today(self):

        return datetime.now().strftime("%Y-%m-%d")

    def _now(self):

        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def _user_id(self, ip: str):

        return sha256(ip.encode()).hexdigest()

    def _cache_key(self, ip: str):

        return f"{self._user_id(ip)}:{self._today()}"

    # ==========================================================
    # USER FACTORY
    # ==========================================================

    def _create_user(self, ip: str):

        return {

            "user_id": self._user_id(ip),

            "ip": ip,

            "date": self._today(),

            "total_requests": 0,

            "llm_requests": 0,

            "remaining": DAILY_LIMIT,

            "first_request": self._now(),

            "last_request": self._now(),

            "cache_hits": 0,

            "cache_misses": 0,

            "provider_usage": {},

            "fallbacks": 0

        }

    # ==========================================================
    # GET USER
    # ==========================================================

    def get_user(self, ip: str):

        key = self._cache_key(ip)

        user = self.repository.get(key)

        if user is None:

            user = self._create_user(ip)

            self.repository.set(key, user)

        return user

    # ==========================================================
    # SAVE USER
    # ==========================================================

    def save_user(self, user: dict):

        key = f"{user['user_id']}:{user['date']}"

        self.repository.set(key, user)

    # ==========================================================
    # REQUEST COUNTER
    # ==========================================================

    def register_request(self, ip: str):

        user = self.get_user(ip)

        user["total_requests"] += 1

        user["last_request"] = self._now()

        self.save_user(user)

        return user

    # ==========================================================
    # RATE LIMIT
    # ==========================================================

    def allow_request(self, ip: str):

        user = self.get_user(ip)

        if user["llm_requests"] >= DAILY_LIMIT:

            return False, user

        user["llm_requests"] += 1

        user["remaining"] = DAILY_LIMIT - user["llm_requests"]

        user["last_request"] = self._now()

        self.save_user(user)

        return True, user

    # ==========================================================
    # RATE LIMIT PRE-CHECK
    # ==========================================================

    def check_rate_limit(self, ip: str):

        user = self.get_user(ip)

        if user["llm_requests"] >= DAILY_LIMIT:

            return False, user

        return True, user

    # ==========================================================
    # CONSUME RATE LIMIT
    # ==========================================================

    def consume_request(self, ip: str):

        user = self.get_user(ip)

        if user["llm_requests"] >= DAILY_LIMIT:

            return False, user

        user["llm_requests"] += 1

        user["remaining"] = DAILY_LIMIT - user["llm_requests"]

        user["last_request"] = self._now()

        self.save_user(user)

        return True, user

    # ==========================================================
    # CACHE HIT
    # ==========================================================

    def cache_hit(self, ip: str):

        user = self.get_user(ip)

        user["cache_hits"] += 1

        self.save_user(user)

    # ==========================================================
    # CACHE MISS
    # ==========================================================

    def cache_miss(self, ip: str):

        user = self.get_user(ip)

        user["cache_misses"] += 1

        self.save_user(user)

    # ==========================================================
    # PROVIDER
    # ==========================================================

    def provider_used(self, ip: str, provider: str):

        user = self.get_user(ip)

        provider = provider.lower()

        if provider not in user["provider_usage"]:

            user["provider_usage"][provider] = 0

        user["provider_usage"][provider] += 1

        self.save_user(user)

    # ==========================================================
    # FALLBACK
    # ==========================================================

    def record_fallback(self, ip: str):

        user = self.get_user(ip)

        user["fallbacks"] += 1

        self.save_user(user)

        # ==========================================================
    # USER EXISTS
    # ==========================================================

    def user_exists(self, ip: str) -> bool:

        key = self._cache_key(ip)

        return self.repository.exists(key)

    # ==========================================================
    # GET ALL USERS
    # ==========================================================

    def get_all_users(self):

        return self.repository.values()

    # ==========================================================
    # ACTIVE USERS
    # ==========================================================

    def active_users(self):

        users = self.get_all_users()

        return sorted(
            users,
            key=lambda user: user["last_request"],
            reverse=True
        )

    # ==========================================================
    # SEARCH USER
    # ==========================================================

    def search_user(self, user_id: str):

        users = self.get_all_users()

        for user in users:

            if user["user_id"] == user_id:

                return user

        return None

    # ==========================================================
    # RESET USER
    # ==========================================================

    def reset_user(self, user_id: str):

        users = self.repository.items()

        for key, user in users:

            if user["user_id"] == user_id:

                self.repository.delete(key)

                return True

        return False

    # ==========================================================
    # RESET ALL USERS
    # ==========================================================

    def reset_all(self):

        self.repository.clear()

    # ==========================================================
    # DELETE OLD USERS
    # ==========================================================

    def delete_old_users(self):

        today = self._today()

        users = self.repository.items()

        deleted = 0

        for key, user in users:

            if user["date"] != today:

                self.repository.delete(key)

                deleted += 1

        return deleted

    # ==========================================================
    # TOP USERS
    # ==========================================================

    def get_top_users(self, limit: int = 10):

        users = self.get_all_users()

        users.sort(
            key=lambda user: user["llm_requests"],
            reverse=True
        )

        return users[:limit]

    # ==========================================================
    # STATISTICS
    # ==========================================================

    def get_statistics(self):

        users = self.get_all_users()

        stats = {

            "total_users": len(users),

            "total_requests": 0,

            "llm_requests": 0,

            "cache_hits": 0,

            "cache_misses": 0,

            "fallbacks": 0,

            "provider_usage": {}

        }

        for user in users:

            stats["total_requests"] += user["total_requests"]

            stats["llm_requests"] += user["llm_requests"]

            stats["cache_hits"] += user["cache_hits"]

            stats["cache_misses"] += user["cache_misses"]

            stats["fallbacks"] += user["fallbacks"]

            for provider, count in user["provider_usage"].items():

                if provider not in stats["provider_usage"]:

                    stats["provider_usage"][provider] = 0

                stats["provider_usage"][provider] += count

        return stats

    # ==========================================================
    # EXPORT USERS
    # ==========================================================

    def export_users(self):

        return {

            "users": self.get_all_users(),

            "statistics": self.get_statistics()

        }

    # ==========================================================
    # DEBUG
    # ==========================================================

    def __len__(self):

        return self.repository.count()

    def __repr__(self):

        return f"<UserManager users={len(self)}>"
