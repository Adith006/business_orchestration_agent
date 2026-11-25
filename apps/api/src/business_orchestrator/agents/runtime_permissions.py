from business_orchestrator.mcp.capabilities import RiskLevel

RUNTIME_PERMISSION_RISK_MAP: dict[str, RiskLevel] = {
    # Low-risk: read-only access
    "documents.read": RiskLevel.LOW,
    "database.read": RiskLevel.LOW,
    # Medium-risk: modifying data
    "database.write": RiskLevel.MEDIUM,
    # High-risk: destructive operations
    "files.delete": RiskLevel.HIGH,
}


def get_permission_risk(permission: str) -> RiskLevel:
    return RUNTIME_PERMISSION_RISK_MAP.get(
        permission,
        RiskLevel.HIGH,
    )
