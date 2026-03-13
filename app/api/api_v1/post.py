from fastapi import APIRouter

from dependencies.services import PostServiceDep
from schemas.post import PostRead, PostCreateReq, PostUpdateReq

router = APIRouter()


@router.get("/{post_id}")
async def get_post(post_id: int, service: PostServiceDep) -> PostRead:
    return await service.get_by_id(post_id)


@router.get("/")
async def get_posts(service: PostServiceDep, skip: int = 0, limit: int = 100) -> list[PostRead]:
    return await service.get_all(skip, limit)


@router.post("/bulk")
async def create_posts(data: list[PostCreateReq], service: PostServiceDep) -> list[PostRead]:
    return await service.bulk_create(data)


@router.post("/")
async def create_post(data: PostCreateReq, service: PostServiceDep) -> PostRead:
    return await service.create(data)


@router.patch("/{post_id}")
async def update_post(post_id: int, data: PostUpdateReq, service: PostServiceDep, ) -> PostRead:
    return await service.update(post_id, data)


@router.delete("/{post_id}")
async def delete_post(post_id: int, service: PostServiceDep) -> None:
    return await service.delete(post_id)
