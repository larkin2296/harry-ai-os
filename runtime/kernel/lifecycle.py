"""Canonical lifecycle stages for the Runtime Kernel."""

KERNEL_LIFECYCLE: tuple[str, ...] = (
    "goal",
    "capability_discovery",
    "skill_selection",
    "provider_resolution",
    "context_assembly",
    "planning",
    "execution_dispatch",
    "artifact_collection",
    "review",
    "memory_update",
    "completion",
)

