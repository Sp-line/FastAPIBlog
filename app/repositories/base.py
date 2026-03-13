from typing import Sequence

from pydantic import BaseModel
from sqlalchemy import select, update, delete, insert
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from core.models.mixins.int_id_pk import IntIdPkMixin


class RepositoryBase[
    TModel: IntIdPkMixin,
    TCreateSchema: BaseModel,
    TUpdateSchema: BaseModel,
]:
    def __init__(self, session: AsyncSession, model: type[TModel]) -> None:
        self._session = session
        self._model = model

    async def get_by_id(self, obj_id: int) -> TModel:
        return await self._session.get(self._model, obj_id)

    async def get_all(self, skip: int = 0, limit: int = 100) -> Sequence[TModel]:
        stmt = select(self._model).offset(skip).limit(limit)
        result = await self._session.execute(stmt)
        return result.scalars().all()

    async def create(self, data: TCreateSchema) -> TModel:
        obj = self._model(**data.model_dump())
        self._session.add(obj)

        try:
            await self._session.flush()
        except IntegrityError:
            raise

        await self._session.refresh(obj)
        return obj

    async def bulk_create(self, data: list[TCreateSchema]) -> Sequence[TModel]:
        if not data:
            return []

        values_to_insert = [item.model_dump() for item in data]

        stmt = (
            insert(self._model)
            .values(values_to_insert)
            .returning(self._model)
        )

        try:
            result = await self._session.execute(stmt)
        except IntegrityError:
            raise

        return result.scalars().all()


    async def update(self, obj_id: int, data: TUpdateSchema) -> TModel | None:
        if not (update_data := data.model_dump(exclude_unset=True)):
            return await self.get_by_id(obj_id)

        stmt = (
            update(self._model)
            .where(self._model.id == obj_id)
            .values(**update_data)
            .returning(self._model)
        )

        try:
            result = await self._session.execute(stmt)
        except IntegrityError:
            raise

        return result.scalar_one_or_none()

    async def delete(self, obj_id: int) -> bool:
        stmt = delete(self._model).where(self._model.id == obj_id)

        try:
            result = await self._session.execute(stmt)
        except IntegrityError:
            raise

        return result.rowcount > 0  # type: ignore
