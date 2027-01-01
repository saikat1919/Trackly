"""Create Trackly database schema

Revision ID: f2cd5ed5a5cb
Revises: 
Create Date: 2027-01-01 20:14:38.326932

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.schema import CreateSchema, DropSchema


# revision identifiers, used by Alembic.
revision: str = 'f2cd5ed5a5cb'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.execute(CreateSchema("trackly_v1", if_not_exists=True))


def downgrade() -> None:
    """Downgrade schema."""
    op.execute(DropSchema("trackly_v1", if_exists=True, cascade=False))
