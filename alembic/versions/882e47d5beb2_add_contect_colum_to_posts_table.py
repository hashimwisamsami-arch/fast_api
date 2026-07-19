"""add contect colum to posts table

Revision ID: 882e47d5beb2
Revises: 16d8e7f07f3e
Create Date: 2026-07-19 14:23:20.307532

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '882e47d5beb2'
down_revision: Union[str, Sequence[str], None] = '16d8e7f07f3e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("posts",sa.Column("content",sa.String(),nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("posts","content")
    pass
