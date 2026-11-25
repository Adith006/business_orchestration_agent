from business_orchestrator.mcp.capabilities import Capability

# Only explicitly registered tools are trusted.
TOOL_CAPABILITY_REGISTRY: dict[str, frozenset[Capability]] = {}


def register_tool(
    tool_id: str,
    capabilities: set[Capability],
) -> None:
    normalized_tool_id = tool_id.strip()

    if not normalized_tool_id:
        raise ValueError("Tool ID cannot be empty.")

    if not capabilities:
        raise ValueError("A tool must have at least one capability.")

    if Capability.UNKNOWN in capabilities:
        raise ValueError("Unknown cannot be registered as a trusted capability.")

    if normalized_tool_id in TOOL_CAPABILITY_REGISTRY:
        raise ValueError(f"Tool '{normalized_tool_id}' is already registered.")

    TOOL_CAPABILITY_REGISTRY[normalized_tool_id] = frozenset(capabilities)


def get_tool_capabilities(
    tool_id: str,
) -> frozenset[Capability]:
    normalized_tool_id = tool_id.strip()

    return TOOL_CAPABILITY_REGISTRY.get(
        normalized_tool_id,
        frozenset({Capability.UNKNOWN}),
    )
