from repositories.author import AuthorRepository
from repositories.unit_of_work import UnitOfWork
from schemas.author import AuthorRead, AuthorCreateReq, AuthorUpdateReq, AuthorUpdateDB, AuthorCreateDB
from services.base import ServiceBase


class AuthorService(
    ServiceBase[
        AuthorRepository,
        AuthorRead,
        AuthorCreateReq,
        AuthorUpdateReq,
        AuthorCreateDB,
        AuthorUpdateDB,
    ]
):
    def __init__(
        self,
        repository: AuthorRepository,
        unit_of_work: UnitOfWork,
    ):
        super().__init__(
            repository=repository,
            unit_of_work=unit_of_work,
            read_schema=AuthorRead,
            db_create_schema=AuthorCreateDB,
            db_update_schema=AuthorUpdateDB
        )
