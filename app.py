from contextlib import asynccontextmanager
from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from models.schemas import ChatRequest

from cache.user_manager import UserManager
from cache.response_cache import ResponseCache

from admin.routes import router as admin_router

from rag.engine import RAGEngine


# ==========================================================
# INITIALIZE SERVICES (Load Once)
# ==========================================================

user_manager = UserManager()

engine = RAGEngine()

response_cache = ResponseCache()


# ==========================================================
# FASTAPI LIFESPAN
# ==========================================================

@asynccontextmanager
async def lifespan(app: FastAPI):

    # Cleanup expired users on startup
    deleted_count = user_manager.delete_old_users()

    print(f"Database cleanup: Deleted {deleted_count} expired user records.")

    yield


# ==========================================================
# FASTAPI
# ==========================================================

app = FastAPI(
    title="AIForge",
    version="1.1.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins. Adjust this in production to match your frontend domain.
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==========================================================
# ROUTERS
# ==========================================================

app.include_router(admin_router)


# ==========================================================
# HOME
# ==========================================================

@app.get("/")
def home():

    return {
        "message": "🚀 AIForge Running Successfully"
    }


# ==========================================================
# CHAT
# ==========================================================

@app.post("/chat")
def chat(
    data: ChatRequest,
    request: Request
):

    prompt = data.prompt.strip()

    # -------------------------------------------------------
    # USER IP
    # -------------------------------------------------------

    ip = request.headers.get(
        "X-Forwarded-For",
        request.client.host
    ).split(",")[0].strip()

    # -------------------------------------------------------
    # REGISTER USER
    # -------------------------------------------------------

    user_manager.register_request(ip)

    # -------------------------------------------------------
    # CACHE CHECK
    # -------------------------------------------------------

    cached = response_cache.get(
        ip,
        prompt
    )

    if cached:

        user = user_manager.get_user(ip)

        return {

            "success": True,

            "cached": True,

            "provider": "cache",

            "remaining_questions": user["remaining"],

            "answer": cached["answer"]

        }

    # -------------------------------------------------------
    # CACHE MISS
    # -------------------------------------------------------

    # -------------------------------------------------------
    # RATE LIMIT (PRE-CHECK ONLY)
    # -------------------------------------------------------

    allowed, user = user_manager.check_rate_limit(ip)

    if not allowed:

        raise HTTPException(

            status_code=429,

            detail=f"Daily limit reached. ({user['llm_requests']}/10)"

        )

    # -------------------------------------------------------
    # RAG ENGINE (PASS IP)
    # -------------------------------------------------------

    try:

        result = engine.chat(ip, prompt)

        answer = result["answer"]

        provider = result["provider"]

    except Exception as e:

        raise HTTPException(

            status_code=502,

            detail=f"LLM Gateway Error: {str(e)}"

        )

    # -------------------------------------------------------
    # CONFIRM RATE LIMIT CONSUMPTION (ON SUCCESS)
    # -------------------------------------------------------

    _, user = user_manager.consume_request(ip)

    # -------------------------------------------------------
    # SAVE CACHE
    # -------------------------------------------------------

    response_cache.save(
        prompt,
        answer
    )

    # -------------------------------------------------------
    # RESPONSE
    # -------------------------------------------------------

    return {

        "success": True,

        "cached": False,

        "provider": provider,

        "remaining_questions": user["remaining"],

        "answer": answer

    }
