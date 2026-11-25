"""enforce tenant safe approval governance

Revision ID: e4e129a0a633
Revises: b6fdc9c60248
Create Date: 2026-11-23 13:53:34.049600
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "e4e129a0a633"
down_revision: str | Sequence[str] | None = "b6fdc9c60248"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    # Create referenced composite unique constraints first.
    op.create_unique_constraint(
        "uq_approval_policies_org_id",
        "approval_policies",
        ["organization_id", "id"],
    )
    op.create_unique_constraint(
        "uq_organization_roles_org_id",
        "organization_roles",
        ["organization_id", "id"],
    )
    op.create_unique_constraint(
        "uq_organization_memberships_org_id",
        "organization_memberships",
        ["organization_id", "id"],
    )

    # Add organization_id as nullable for safe backfilling.
    op.add_column(
        "approval_policy_approvers",
        sa.Column("organization_id", sa.UUID(), nullable=True),
    )

    # Derive the approver's organization from its approval policy.
    op.execute(
        """
        UPDATE approval_policy_approvers AS approver
        SET organization_id = policy.organization_id
        FROM approval_policies AS policy
        WHERE approver.policy_id = policy.id
        """
    )

    # Enforce non-null organization ownership.
    op.alter_column(
        "approval_policy_approvers",
        "organization_id",
        existing_type=sa.UUID(),
        nullable=False,
    )

    op.create_index(
        "ix_approval_policy_approvers_organization_id",
        "approval_policy_approvers",
        ["organization_id"],
        unique=False,
    )

    # Remove obsolete single-column foreign keys.
    op.drop_constraint(
        "approval_policy_approvers_role_id_fkey",
        "approval_policy_approvers",
        type_="foreignkey",
    )
    op.drop_constraint(
        "approval_policy_approvers_policy_id_fkey",
        "approval_policy_approvers",
        type_="foreignkey",
    )
    op.drop_constraint(
        "approval_policy_approvers_user_id_fkey",
        "approval_policy_approvers",
        type_="foreignkey",
    )

    # Enforce tenant consistency for approval approvers.
    op.create_foreign_key(
        "fk_approval_policy_approvers_org_policy",
        "approval_policy_approvers",
        "approval_policies",
        ["organization_id", "policy_id"],
        ["organization_id", "id"],
        ondelete="CASCADE",
    )
    op.create_foreign_key(
        "fk_approval_policy_approvers_org_role",
        "approval_policy_approvers",
        "organization_roles",
        ["organization_id", "role_id"],
        ["organization_id", "id"],
        ondelete="CASCADE",
    )
    op.create_foreign_key(
        "fk_approval_policy_approvers_org_membership",
        "approval_policy_approvers",
        "organization_memberships",
        ["organization_id", "user_id"],
        ["organization_id", "user_id"],
        ondelete="CASCADE",
    )

    # Replace membership's single-column role foreign key.
    op.drop_constraint(
        "fk_organization_memberships_role_id_organization_roles",
        "organization_memberships",
        type_="foreignkey",
    )
    op.create_foreign_key(
        "fk_organization_memberships_org_role",
        "organization_memberships",
        "organization_roles",
        ["organization_id", "role_id"],
        ["organization_id", "id"],
        ondelete="RESTRICT",
    )


def downgrade() -> None:
    # Remove tenant-safe approval foreign keys.
    op.drop_constraint(
        "fk_approval_policy_approvers_org_policy",
        "approval_policy_approvers",
        type_="foreignkey",
    )
    op.drop_constraint(
        "fk_approval_policy_approvers_org_role",
        "approval_policy_approvers",
        type_="foreignkey",
    )
    op.drop_constraint(
        "fk_approval_policy_approvers_org_membership",
        "approval_policy_approvers",
        type_="foreignkey",
    )

    # Restore original approval foreign keys.
    op.create_foreign_key(
        "approval_policy_approvers_role_id_fkey",
        "approval_policy_approvers",
        "organization_roles",
        ["role_id"],
        ["id"],
        ondelete="CASCADE",
    )
    op.create_foreign_key(
        "approval_policy_approvers_policy_id_fkey",
        "approval_policy_approvers",
        "approval_policies",
        ["policy_id"],
        ["id"],
        ondelete="CASCADE",
    )
    op.create_foreign_key(
        "approval_policy_approvers_user_id_fkey",
        "approval_policy_approvers",
        "users",
        ["user_id"],
        ["id"],
        ondelete="CASCADE",
    )

    op.drop_index(
        "ix_approval_policy_approvers_organization_id",
        table_name="approval_policy_approvers",
    )
    op.drop_column("approval_policy_approvers", "organization_id")

    # Restore original membership role foreign key.
    op.drop_constraint(
        "fk_organization_memberships_org_role",
        "organization_memberships",
        type_="foreignkey",
    )
    op.create_foreign_key(
        "fk_organization_memberships_role_id_organization_roles",
        "organization_memberships",
        "organization_roles",
        ["role_id"],
        ["id"],
        ondelete="RESTRICT",
    )

    # Remove composite unique constraints.
    op.drop_constraint(
        "uq_organization_memberships_org_id",
        "organization_memberships",
        type_="unique",
    )
    op.drop_constraint(
        "uq_organization_roles_org_id",
        "organization_roles",
        type_="unique",
    )
    op.drop_constraint(
        "uq_approval_policies_org_id",
        "approval_policies",
        type_="unique",
    )
