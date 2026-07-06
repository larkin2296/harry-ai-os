"""Entity and component registry for the Runtime Kernel."""

from __future__ import annotations

from dataclasses import dataclass, field

from runtime.exceptions import ValidationError
from runtime.interfaces import ICapability, IContextProvider, IExecutionEngine, IMemory, IPlanner, IReviewEngine, ISkill


def _require_method(instance: object, method_name: str, interface_name: str) -> None:
    method = getattr(instance, method_name, None)
    if not callable(method):
        raise ValidationError(f"{interface_name} requires callable {method_name}()")


def validate_capability(capability: ICapability) -> None:
    _require_method(capability, "capability", "ICapability")
    _require_method(capability, "is_applicable", "ICapability")


def validate_skill(skill: ISkill) -> None:
    validate_capability(skill)
    _require_method(skill, "guidance", "ISkill")
    _require_method(skill, "dependencies", "ISkill")


def validate_provider(provider: IContextProvider) -> None:
    _require_method(provider, "provide", "IContextProvider")


def validate_memory(memory: IMemory) -> None:
    _require_method(memory, "retrieve", "IMemory")
    _require_method(memory, "update", "IMemory")


def validate_planner(planner: IPlanner) -> None:
    _require_method(planner, "plan", "IPlanner")


def validate_execution_engine(execution_engine: IExecutionEngine) -> None:
    _require_method(execution_engine, "execute", "IExecutionEngine")


def validate_review_engine(review_engine: IReviewEngine) -> None:
    _require_method(review_engine, "review", "IReviewEngine")


@dataclass
class RuntimeRegistry:
    """Registers replaceable runtime entities and components."""

    capabilities: list[ICapability] = field(default_factory=list)
    skills: list[ISkill] = field(default_factory=list)
    providers: list[IContextProvider] = field(default_factory=list)
    memory: IMemory | None = None
    planner: IPlanner | None = None
    execution_engine: IExecutionEngine | None = None
    review_engine: IReviewEngine | None = None

    def register_capability(self, capability: ICapability) -> None:
        validate_capability(capability)
        self.capabilities.append(capability)

    def register_skill(self, skill: ISkill) -> None:
        validate_skill(skill)
        self.skills.append(skill)

    def register_provider(self, provider: IContextProvider) -> None:
        validate_provider(provider)
        self.providers.append(provider)

    def set_memory(self, memory: IMemory) -> None:
        validate_memory(memory)
        self.memory = memory

    def set_planner(self, planner: IPlanner) -> None:
        validate_planner(planner)
        self.planner = planner

    def set_execution_engine(self, execution_engine: IExecutionEngine) -> None:
        validate_execution_engine(execution_engine)
        self.execution_engine = execution_engine

    def set_review_engine(self, review_engine: IReviewEngine) -> None:
        validate_review_engine(review_engine)
        self.review_engine = review_engine

    def require_ready(self) -> None:
        missing: list[str] = []
        if self.memory is None:
            missing.append("IMemory")
        if self.planner is None:
            missing.append("IPlanner")
        if self.execution_engine is None:
            missing.append("IExecutionEngine")
        if self.review_engine is None:
            missing.append("IReviewEngine")
        if missing:
            raise ValidationError("runtime registry missing required interfaces: " + ", ".join(missing))

