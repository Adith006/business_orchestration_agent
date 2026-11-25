from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from business_orchestrator.governance.models import (
    ApprovalPolicy,
    ApprovalPolicyApprover,
)


class ApprovalPolicyRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_active_policy(
        self,
        organization_id: UUID,
        operation: str,
        risk_level: str,
    ) -> ApprovalPolicy | None:
        result = await self.session.execute(
            select(ApprovalPolicy).where(
                ApprovalPolicy.organization_id == organization_id,
                ApprovalPolicy.operation == operation,
                ApprovalPolicy.risk_level == risk_level,
                ApprovalPolicy.is_active.is_(True),
            )
        )
        return result.scalar_one_or_none()

    async def get_policy_approvers(
        self,
        organization_id: UUID,
        policy_id: UUID,
    ) -> list[ApprovalPolicyApprover]:
        result = await self.session.execute(
            select(ApprovalPolicyApprover).where(
                ApprovalPolicyApprover.organization_id == organization_id,
                ApprovalPolicyApprover.policy_id == policy_id,
            )
        )
        return list(result.scalars().all())
