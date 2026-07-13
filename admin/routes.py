"""
Admin Routes

Responsibilities
----------------
✓ View Users
✓ View User
✓ Statistics
✓ Reset User
✓ Reset All Users

Author: Yashodeep
"""

from fastapi import APIRouter
from fastapi import Header
from fastapi import HTTPException

from cache.user_manager import UserManager
from cache.response_cache import ResponseCache

from config import ADMIN_KEY

router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)

user_manager = UserManager()
response_cache = ResponseCache()


# ==========================================================
# ADMIN AUTH
# ==========================================================

def verify_admin(key: str):

    if key != ADMIN_KEY:

        raise HTTPException(
            status_code=403,
            detail="Invalid Admin Key."
        )


# ==========================================================
# HOME
# ==========================================================

@router.get("/")
def admin_home(
    x_admin_key: str = Header(...)
):

    verify_admin(x_admin_key)

    return {

        "message": "Admin API Running"

    }


# ==========================================================
# ALL USERS
# ==========================================================

@router.get("/users")
def get_all_users(
    x_admin_key: str = Header(...)
):

    verify_admin(x_admin_key)

    users = user_manager.get_all_users()

    return {

        "total_users": len(users),

        "users": users

    }


# ==========================================================
# SINGLE USER
# ==========================================================

@router.get("/user/{user_id}")
def get_user(
    user_id: str,
    x_admin_key: str = Header(...)
):

    verify_admin(x_admin_key)

    user = user_manager.search_user(user_id)

    if user is None:

        raise HTTPException(

            status_code=404,

            detail="User not found."

        )

    return user


# ==========================================================
# RESET USER
# ==========================================================

@router.delete("/user/{user_id}")
def reset_user(
    user_id: str,
    x_admin_key: str = Header(...)
):

    verify_admin(x_admin_key)

    success = user_manager.reset_user(user_id)

    if not success:

        raise HTTPException(

            status_code=404,

            detail="User not found."

        )

    return {

        "message": "User reset successfully."

    }


# ==========================================================
# RESET ALL USERS
# ==========================================================

@router.delete("/users")
def reset_all_users(
    x_admin_key: str = Header(...)
):

    verify_admin(x_admin_key)

    user_manager.reset_all()

    return {

        "message": "All users reset successfully."

    }


# ==========================================================
# STATISTICS
# ==========================================================

@router.get("/stats")
def statistics(
    x_admin_key: str = Header(...)
):

    verify_admin(x_admin_key)

    return user_manager.get_statistics()


# ==========================================================
# TOP USERS
# ==========================================================

@router.get("/top-users")
def top_users(
    limit: int = 10,
    x_admin_key: str = Header(...)
):

    verify_admin(x_admin_key)

    return {

        "users":

        user_manager.get_top_users(limit)

    }


# ==========================================================
# ACTIVE USERS
# ==========================================================

@router.get("/active-users")
def active_users(
    x_admin_key: str = Header(...)
):

    verify_admin(x_admin_key)

    return {

        "users":

        user_manager.active_users()

    }


# ==========================================================
# CACHE INFO
# ==========================================================

@router.get("/cache")
def cache_information(
    x_admin_key: str = Header(...)
):

    verify_admin(x_admin_key)

    return {

        "cached_responses":

        response_cache.total_cached_responses(),

        "responses":

        response_cache.get_all()

    }


# ==========================================================
# CLEAR RESPONSE CACHE
# ==========================================================

@router.delete("/cache")
def clear_cache(
    x_admin_key: str = Header(...)
):

    verify_admin(x_admin_key)

    response_cache.clear()

    return {

        "message": "Response cache cleared."

    }


# ==========================================================
# RESET EVERYTHING
# ==========================================================

@router.delete("/reset")
def reset_everything(
    x_admin_key: str = Header(...)
):

    verify_admin(x_admin_key)

    user_manager.reset_all()

    response_cache.clear()

    return {

        "message":

        "Users and response cache reset successfully."

    }
