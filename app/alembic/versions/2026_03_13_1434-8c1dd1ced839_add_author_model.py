"""add Author model

Revision ID: 8c1dd1ced839
Revises: 
Create Date: 2026-03-13 14:34:13.322583

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "8c1dd1ced839"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "authors",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("first_name", sa.String(length=50), nullable=False),
        sa.Column("last_name", sa.String(length=50), nullable=False),
        sa.Column("email", sa.String(length=255), nullable=False),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_authors")),
        sa.UniqueConstraint("email", name=op.f("uq_authors_email")),
    )


def downgrade() -> None:
    op.drop_table("authors")
