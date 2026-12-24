"""Add document validation constraints

Revision ID: 284f53aac93f
Revises: 81ada4b3cc24
Create Date: 2026-12-23 23:17:01.122548

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '284f53aac93f'
down_revision: Union[str, Sequence[str], None] = '81ada4b3cc24'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_check_constraint(
        "positive_size",
        "documents",
        "size_bytes > 0"
    )

    op.create_check_constraint(
        "valid_status",
        "documents",
        "status IN ('STORED', 'QUEUED', 'PROCESSING', 'READY', 'FAILED')"
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint(
        "valid_status", "documents", type_="check"
    )

    op.drop_constraint(
        "positive_size", "documents", type_="check"
    )
