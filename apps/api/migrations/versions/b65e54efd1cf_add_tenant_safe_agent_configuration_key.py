"""add tenant safe agent configuration key

Revision ID: b65e54efd1cf
Revises: c2a60cf86791
Create Date: 2026-11-23 17:43:17.884555

"""

from collections.abc import Sequence

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "b65e54efd1cf"
down_revision: str | Sequence[str] | None = "c2a60cf86791"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_unique_constraint(
        "uq_agent_configurations_employee_id",
        "agent_configurations",
        ["ai_employee_id", "id"],
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint(
        "uq_agent_configurations_employee_id",
        "agent_configurations",
        type_="unique",
    )
