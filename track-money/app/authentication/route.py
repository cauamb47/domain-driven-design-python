from fastapi import APIRouter

from app.authentication._register_user import post_user

user_router = APIRouter()

user_router.add_api_route(
    "/",
    endpoint=post_user,
    methods=["POST"],
    response_model=None,
    tags=["users"],
    summary="Create a new user",
)
