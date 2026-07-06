"""Resolution behavior for the Runtime Kernel."""

from __future__ import annotations

from runtime.interfaces import ICapability, IContextProvider, IMemory, ISkill
from runtime.kernel.dispatcher import KernelDispatcher
from runtime.models import Capability, Context, ContextItem, Goal, MemoryRecord


class KernelResolver:
    """Resolves capabilities, skill dependencies, providers, and context."""

    def __init__(self, dispatcher: KernelDispatcher | None = None, context_budget: int | None = None) -> None:
        self.dispatcher = dispatcher or KernelDispatcher()
        self.context_budget = context_budget

    def discover_capabilities(self, goal: Goal, capabilities: tuple[ICapability, ...], skills: tuple[ISkill, ...]) -> tuple[Capability, ...]:
        discovered = [capability.capability() for capability in capabilities if capability.is_applicable(goal)]
        for skill in skills:
            if skill.is_applicable(goal):
                discovered.append(skill.capability())
        return tuple(discovered)

    def select_skills(
        self,
        goal: Goal,
        skills: tuple[ISkill, ...],
        discovered_capabilities: tuple[Capability, ...],
    ) -> tuple[ISkill, ...]:
        available_ids = {capability.id for capability in discovered_capabilities}
        available_names = {capability.name for capability in discovered_capabilities}
        selected: list[ISkill] = []

        for skill in skills:
            capability = skill.capability()
            if not skill.is_applicable(goal):
                continue
            dependencies = set(skill.dependencies())
            if dependencies and not dependencies.issubset(available_ids | available_names):
                continue
            selected.append(skill)

        return tuple(sorted(selected, key=lambda item: item.capability().priority, reverse=True))

    def resolve_providers(
        self,
        goal: Goal,
        providers: tuple[IContextProvider, ...],
        selected_skills: tuple[ISkill, ...],
    ) -> tuple[ContextItem, ...]:
        items: list[ContextItem] = []
        for provider in providers:
            items.extend(self.dispatcher.provide(provider, goal, selected_skills))
        return tuple(items)

    def retrieve_memory(self, memory: IMemory, goal: Goal) -> tuple[MemoryRecord, ...]:
        return self.dispatcher.retrieve_memory(memory, goal)

    def assemble_context(
        self,
        goal: Goal,
        selected_skills: tuple[ISkill, ...],
        provider_items: tuple[ContextItem, ...],
        memory_records: tuple[MemoryRecord, ...],
    ) -> Context:
        items: list[ContextItem] = []
        decision_record: list[str] = ["collect: provider, skill, and memory candidates"]

        items.extend(provider_items)
        for skill in selected_skills:
            capability = skill.capability()
            items.append(
                ContextItem(
                    content=skill.guidance(),
                    source=capability.id,
                    kind="skill",
                    priority=capability.priority,
                    provenance={"skill": capability.name},
                )
            )
        for record in memory_records:
            items.append(
                ContextItem(
                    content=record.content,
                    source=record.id,
                    kind="memory",
                    priority=0,
                    provenance={"memory_scope": record.scope, "memory_source": record.source},
                )
            )

        decision_record.append("normalize: items preserved as text with provenance")
        ranked = tuple(sorted(items, key=lambda item: item.priority, reverse=True))
        decision_record.append("rank: items sorted by priority")

        filtered = tuple(item for item in ranked if item.content.strip())
        decision_record.append("filter: empty items removed")

        if self.context_budget is None:
            compressed = filtered
            decision_record.append("compress: skipped because no budget was set")
        else:
            compressed = self._fit_budget(filtered, self.context_budget)
            decision_record.append("compress: context budget applied")

        decision_record.append("inject: context made available to planner and execution")

        return Context(
            goal_id=goal.id,
            items=compressed,
            selected_skill_ids=tuple(skill.capability().id for skill in selected_skills),
            budget=self.context_budget,
            decision_record=tuple(decision_record),
        )

    @staticmethod
    def _fit_budget(items: tuple[ContextItem, ...], budget: int) -> tuple[ContextItem, ...]:
        if budget <= 0:
            return tuple()

        selected: list[ContextItem] = []
        remaining = budget
        for item in items:
            cost = len(item.content.split())
            if cost <= remaining:
                selected.append(item)
                remaining -= cost
        return tuple(selected)

