from repositories.post import PostRepository
from repositories.unit_of_work import UnitOfWork
from schemas.post import PostRead, PostCreateReq, PostUpdateReq, PostCreateDB, PostUpdateDB
from services.base import ServiceBase


class PostService(
    ServiceBase[
        PostRepository,
        PostRead,
        PostCreateReq,
        PostUpdateReq,
        PostCreateDB,
        PostUpdateDB,
    ]
):
    def __init__(
        self,
        repository: PostRepository,
        unit_of_work: UnitOfWork,
    ):
        super().__init__(
            repository=repository,
            unit_of_work=unit_of_work,
            read_schema=PostRead,
            db_create_schema=PostCreateDB,
            db_update_schema=PostUpdateDB
        )
