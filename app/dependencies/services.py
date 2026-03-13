from typing import TypeAlias, Annotated

from fastapi import Depends

from dependencies.repositories import UnitOfWorkDep, AuthorRepositoryDep, PostRepositoryDep
from services.author import AuthorService
from services.post import PostService


def get_post_service(repository: PostRepositoryDep, unit_of_work: UnitOfWorkDep) -> PostService:
    return PostService(repository, unit_of_work)


PostServiceDep: TypeAlias = Annotated[PostService, Depends(get_post_service)]


def get_author_service(repository: AuthorRepositoryDep, unit_of_work: UnitOfWorkDep) -> AuthorService:
    return AuthorService(repository, unit_of_work)


AuthorServiceDep: TypeAlias = Annotated[AuthorService, Depends(get_author_service)]
