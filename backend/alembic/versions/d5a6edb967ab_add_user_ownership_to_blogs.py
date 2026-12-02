"""add user ownership to blogs

Revision ID: d5a6edb967ab
Revises: eb45e1528c95
Create Date: 2026-12-01 21:25:48.198582

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd5a6edb967ab'
down_revision: Union[str, Sequence[str], None] = 'eb45e1528c95'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "blogs",
        sa.Column("user_id", sa.Integer(), nullable=True),
    )
    op.execute("DELETE FROM blogs WHERE user_id IS NULL")

    op.create_index(
        "ix_blogs_user_id",
        "blogs",
        ["user_id"],
        unique=False,
    )

    op.create_foreign_key(
        "fk_blogs_user_id_users",
        "blogs",
        "users",
        ["user_id"],
        ["id"],
    )
    op.alter_column("blogs", "user_id", existing_type=sa.Integer(), nullable=False)


def downgrade() -> None:
    op.drop_constraint(
        "fk_blogs_user_id_users",
        "blogs",
        type_="foreignkey",
    )

    op.drop_index("ix_blogs_user_id", table_name="blogs")

    op.drop_column("blogs", "user_id")