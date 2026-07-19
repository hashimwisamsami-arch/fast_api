"""add user table

Revision ID: 737dde806de1
Revises: 882e47d5beb2
Create Date: 2026-07-19 14:31:58.527055

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '737dde806de1'
down_revision: Union[str, Sequence[str], None] = '882e47d5beb2'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""

    op.create_table(
        "users",
        sa.Column("id", sa.Integer(), primary_key=True, nullable=False),
        sa.Column("email", sa.String(), nullable=False, unique=True),
        sa.Column("password", sa.String(), nullable=False),
        sa.Column(
            "created_at",
            sa.TIMESTAMP(timezone=True),
            nullable=False,
            server_default=sa.text("now()")
        )
        
             )
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("users")
    pass
