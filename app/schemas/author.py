from typing import Annotated

from annotated_types import MinLen, MaxLen
from pydantic import BaseModel, EmailStr, ConfigDict

from constants import AuthorLimits
from schemas.base import Id


class AuthorBase(BaseModel):
    first_name: Annotated[str, MinLen(AuthorLimits.FIRST_NAME_MIN), MaxLen(AuthorLimits.FIRST_NAME_MAX)]
    last_name: Annotated[str, MinLen(AuthorLimits.LAST_NAME_MIN), MaxLen(AuthorLimits.LAST_NAME_MAX)]
    email: EmailStr


class AuthorCreateReq(AuthorBase):
    ...


class AuthorCreateDB(AuthorCreateReq):
    model_config = ConfigDict(from_attributes=True)


class AuthorUpdateBase(BaseModel):
    first_name: Annotated[str | None, MinLen(AuthorLimits.FIRST_NAME_MIN), MaxLen(AuthorLimits.FIRST_NAME_MAX)] = None
    last_name: Annotated[str | None, MinLen(AuthorLimits.LAST_NAME_MIN), MaxLen(AuthorLimits.LAST_NAME_MAX)] = None
    email: EmailStr | None = None


class AuthorUpdateReq(AuthorUpdateBase):
    ...


class AuthorUpdateDB(AuthorUpdateReq):
    ...


class AuthorRead(Id, AuthorBase):
    model_config = ConfigDict(from_attributes=True)
