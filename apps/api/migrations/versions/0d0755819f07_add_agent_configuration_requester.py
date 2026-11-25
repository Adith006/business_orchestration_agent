"""add agent configuration requester

Revision ID: 0d0755819f07
Revises: e4e129a0a633
Create Date: 2026-11-23 14:55:11.989778
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = "0d0755819f07"
down_revision: str | Sequence[str] | None = "e4e129a0a633"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column(
        "agent_configurations",
        sa.Column("created_by", sa.UUID(), nullable=True),
    )
    op.create_index(
        op.f("ix_agent_configurations_created_by"),
        "agent_configurations",
        ["created_by"],
        unique=False,
    )
    op.create_foreign_key(
        "fk_agent_configurations_created_by_user",
        "agent_configurations",
        "users",
        ["created_by"],
        ["id"],
        ondelete="RESTRICT",
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint(
        "fk_agent_configurations_created_by_user",
        "agent_configurations",
        type_="foreignkey",
    )
    op.drop_index(
        op.f("ix_agent_configurations_created_by"),
        table_name="agent_configurations",
    )
    op.drop_column("agent_configurations", "created_by")
