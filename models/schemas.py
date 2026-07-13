from pydantic import BaseModel
from typing import Dict


class ChatRequest(BaseModel):

    prompt: str


class ChatResponse(BaseModel):

    success: bool

    cached: bool

    answer: str

    remaining_questions: int

    provider: str


class UserResponse(BaseModel):

    user_id: str

    ip: str

    total_requests: int

    llm_requests: int

    cache_hits: int

    cache_misses: int

    remaining: int

    first_request: str

    last_request: str

    provider_usage: Dict[str, int]

    fallbacks: int


class StatisticsResponse(BaseModel):

    total_users: int

    total_requests: int

    llm_requests: int

    cache_hits: int

    cache_misses: int

    fallbacks: int

    provider_usage: Dict[str, int]
