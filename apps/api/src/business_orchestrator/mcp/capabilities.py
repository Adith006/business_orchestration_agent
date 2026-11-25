from enum import StrEnum


class RiskLevel(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class Capability(StrEnum):
    READ_ONLY = "read_only"
    DATA_WRITE = "data_write"
    WORKFLOW_EXECUTION = "workflow_execution"
    EXTERNAL_COMMUNICATION = "external_communication"
    RESOURCE_DELETION = "resource_deletion"
    PERMISSION_MANAGEMENT = "permission_management"
    PRIVILEGED_EXECUTION = "privileged_execution"
    UNKNOWN = "unknown"


CAPABILITY_RISK_MAP: dict[Capability, RiskLevel] = {
    Capability.READ_ONLY: RiskLevel.LOW,
    Capability.DATA_WRITE: RiskLevel.MEDIUM,
    Capability.WORKFLOW_EXECUTION: RiskLevel.MEDIUM,
    Capability.EXTERNAL_COMMUNICATION: RiskLevel.MEDIUM,
    Capability.RESOURCE_DELETION: RiskLevel.HIGH,
    Capability.PERMISSION_MANAGEMENT: RiskLevel.HIGH,
    Capability.PRIVILEGED_EXECUTION: RiskLevel.HIGH,
    Capability.UNKNOWN: RiskLevel.HIGH,
}
