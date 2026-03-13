from typing import TYPE_CHECKING

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from constants import AuthorLimits
from core.models import Base
from core.models.mixins.int_id_pk import IntIdPkMixin

if TYPE_CHECKING:
    from core.models import Post

class Author(IntIdPkMixin, Base):
    first_name: Mapped[str] = mapped_column(String(AuthorLimits.FIRST_NAME_MAX))
    last_name: Mapped[str] = mapped_column(String(AuthorLimits.LAST_NAME_MAX))
    email: Mapped[str] = mapped_column(String(AuthorLimits.EMAIL_MAX), unique=AuthorLimits.EMAIL_UNIQUE)

    posts: Mapped[list["Post"]] = relationship(back_populates="author", cascade="all, delete-orphan")
