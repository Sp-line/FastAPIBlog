from fastapi import APIRouter

from core.config import settings

from .author import router as author_router
from .post import router as post_router

router = APIRouter(
    prefix=settings.api.v1.prefix,
)

router.include_router(author_router, tags=["Author"], prefix="/authors")
router.include_router(post_router, tags=["Post"], prefix="/posts")
