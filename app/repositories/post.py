from sqlalchemy.ext.asyncio import AsyncSession

from core.models import Post
from repositories.base import RepositoryBase
from schemas.post import PostCreateDB, PostUpdateDB


class PostRepository(
    RepositoryBase[
        Post,
        PostCreateDB,
        PostUpdateDB,
    ]
):
    def __init__(self, session: AsyncSession):
        super().__init__(
            model=Post,
            session=session
        )
