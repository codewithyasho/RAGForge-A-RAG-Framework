"""
repository.py

Single responsibility:
All DiskCache operations happen here.

Nothing else in the project should directly use DiskCache.
"""

from typing import Any, Dict, List, Optional
from diskcache import Cache


class Repository:
    def __init__(self, cache_dir: str):
        self.cache = Cache(cache_dir)

    # ==========================================================
    # BASIC CRUD
    # ==========================================================

    def get(self, key: str) -> Optional[Dict]:
        return self.cache.get(key)

    def set(self, key: str, value: Dict):
        self.cache[key] = value

    def exists(self, key: str) -> bool:
        return key in self.cache

    def delete(self, key: str):
        self.cache.pop(key, None)

    def clear(self):
        self.cache.clear()

    # ==========================================================
    # ITERATORS
    # ==========================================================

    def keys(self) -> List[str]:
        return list(self.cache.iterkeys())

    def values(self) -> List[Dict]:
        return [self.cache[key] for key in self.cache.iterkeys()]

    def items(self):
        return [
            (key, self.cache[key])
            for key in self.cache.iterkeys()
        ]

    # ==========================================================
    # UPDATE
    # ==========================================================

    def update(self, key: str, **kwargs):

        data = self.get(key)

        if data is None:
            return None

        data.update(kwargs)

        self.set(key, data)

        return data

    # ==========================================================
    # NESTED UPDATE
    # ==========================================================

    def update_nested(
        self,
        key: str,
        field: str,
        nested_key: str,
        value: Any,
    ):

        data = self.get(key)

        if data is None:
            return None

        if field not in data:
            data[field] = {}

        data[field][nested_key] = value

        self.set(key, data)

        return data

    # ==========================================================
    # INCREMENT
    # ==========================================================

    def increment(
        self,
        key: str,
        field: str,
        amount: int = 1,
    ):

        data = self.get(key)

        if data is None:
            return None

        data[field] += amount

        self.set(key, data)

        return data

    # ==========================================================
    # INCREMENT NESTED
    # ==========================================================

    def increment_nested(
        self,
        key: str,
        field: str,
        nested_key: str,
        amount: int = 1,
    ):

        data = self.get(key)

        if data is None:
            return None

        if field not in data:
            data[field] = {}

        if nested_key not in data[field]:
            data[field][nested_key] = 0

        data[field][nested_key] += amount

        self.set(key, data)

        return data

    # ==========================================================
    # SEARCH
    # ==========================================================

    def find(
        self,
        field: str,
        value: Any,
    ) -> Optional[Dict]:

        for _, data in self.items():

            if data.get(field) == value:
                return data

        return None

    def find_key(
        self,
        field: str,
        value: Any,
    ) -> Optional[str]:

        for key, data in self.items():

            if data.get(field) == value:
                return key

        return None

    # ==========================================================
    # COUNT
    # ==========================================================

    def count(self):

        return len(self.cache)

    # ==========================================================
    # EXPORT
    # ==========================================================

    def export(self):

        return self.values()
