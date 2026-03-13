from typing import Annotated, TypeAlias

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from core.models import db_helper
from repositories.author import AuthorRepository
from repositories.post import PostRepository
from repositories.unit_of_work import UnitOfWork


AsyncSessionDep: TypeAlias = Annotated[AsyncSession, Depends(db_helper.session_getter)]

def get_unit_of_work(session: AsyncSessionDep) -> UnitOfWork:
    return UnitOfWork(session)

UnitOfWorkDep: TypeAlias = Annotated[UnitOfWork, Depends(get_unit_of_work)]

def get_author_repository(session: AsyncSessionDep) -> AuthorRepository:
    return AuthorRepository(session)

AuthorRepositoryDep: TypeAlias = Annotated[AuthorRepository, Depends(get_author_repository)]

def get_post_repository(session: AsyncSessionDep) -> PostRepository:
    return PostRepository(session)

PostRepositoryDep: TypeAlias = Annotated[PostRepository, Depends(get_post_repository)]
