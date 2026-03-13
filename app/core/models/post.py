from typing import TYPE_CHECKING

from sqlalchemy import Text, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from constants import PostLimits
from core.models import Base
from core.models.mixins.int_id_pk import IntIdPkMixin

if TYPE_CHECKING:
    from core.models import Author


class Post(IntIdPkMixin, Base):
    title: Mapped[str] = mapped_column(String(PostLimits.TITLE_MAX))
    body: Mapped[str] = mapped_column(Text())

    author_id: Mapped[int] = mapped_column(ForeignKey("authors.id", ondelete="CASCADE"), index=True)

    author: Mapped["Author"] = relationship(back_populates="posts")
