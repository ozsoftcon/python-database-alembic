"""Manual Changes

Revision ID: 135c95539d5b
Revises: b65721ca074e
Create Date: 2025-10-17 12:59:29.892692

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '135c95539d5b'
down_revision: Union[str, None] = 'b65721ca074e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
