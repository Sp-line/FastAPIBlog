"""add Post model

Revision ID: e83ba698cd0c
Revises: 8c1dd1ced839
Create Date: 2026-03-13 15:05:49.220378

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "e83ba698cd0c"
down_revision: Union[str, None] = "8c1dd1ced839"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "posts",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("title", sa.String(length=100), nullable=False),
        sa.Column("body", sa.Text(), nullable=False),
        sa.Column("author_id", sa.Integer(), nullable=False),
        sa.ForeignKeyConstraint(
            ["author_id"],
            ["authors.id"],
            name=op.f("fk_posts_author_id_authors"),
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_posts")),
    )
    op.create_index(
        op.f("ix_posts_author_id"), "posts", ["author_id"], unique=False
    )


def downgrade() -> None:
    op.drop_index(op.f("ix_posts_author_id"), table_name="posts")
    op.drop_table("posts")
