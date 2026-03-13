from sqlalchemy.ext.asyncio import AsyncSession

from core.models import Author
from repositories.base import RepositoryBase
from schemas.author import AuthorCreateDB, AuthorUpdateDB


class AuthorRepository(
    RepositoryBase[
        Author,
        AuthorCreateDB,
        AuthorUpdateDB,
    ]
):
    def __init__(self, session: AsyncSession):
        super().__init__(
            model=Author,
            session=session
        )
