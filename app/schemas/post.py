from typing import Annotated

from annotated_types import MinLen, MaxLen
from pydantic import BaseModel, PositiveInt, ConfigDict

from constants import PostLimits
from schemas.base import Id


class PostBase(BaseModel):
    title: Annotated[str, MinLen(PostLimits.TITLE_MIN), MaxLen(PostLimits.TITLE_MAX)]
    body: str


class PostBaseWithRelations(PostBase):
    author_id: PositiveInt


class PostCreateReq(PostBaseWithRelations):
    ...


class PostCreateDB(PostCreateReq):
    model_config = ConfigDict(from_attributes=True)


class PostUpdateBase(BaseModel):
    title: Annotated[str | None, MinLen(PostLimits.TITLE_MIN), MaxLen(PostLimits.TITLE_MAX)] = None
    body: str | None = None


class PostUpdateReq(PostUpdateBase):
    ...


class PostUpdateDB(PostUpdateReq):
    ...


class PostRead(Id, PostBaseWithRelations):
    model_config = ConfigDict(from_attributes=True)
