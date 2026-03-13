from fastapi import APIRouter

from dependencies.services import AuthorServiceDep
from schemas.author import AuthorRead, AuthorCreateReq, AuthorUpdateReq

router = APIRouter()


@router.get("/{author_id}")
async def get_author(author_id: int, service: AuthorServiceDep) -> AuthorRead:
    return await service.get_by_id(author_id)


@router.get("/")
async def get_authors(service: AuthorServiceDep, skip: int = 0, limit: int = 100) -> list[AuthorRead]:
    return await service.get_all(skip, limit)


@router.post("/bulk")
async def create_authors(data: list[AuthorCreateReq], service: AuthorServiceDep) -> list[AuthorRead]:
    return await service.bulk_create(data)


@router.post("/")
async def create_author(data: AuthorCreateReq, service: AuthorServiceDep) -> AuthorRead:
    return await service.create(data)


@router.patch("/{author_id}")
async def update_author(author_id: int, data: AuthorUpdateReq, service: AuthorServiceDep) -> AuthorRead:
    return await service.update(author_id, data)


@router.delete("/{author_id}")
async def delete_author(author_id: int, service: AuthorServiceDep) -> None:
    return await service.delete(author_id)
