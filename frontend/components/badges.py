"""Badges de prioridade e status da interface Assistente de Rotina."""

import html

from models import Priority, TaskStatus

PRIORITY_LABELS = {
    Priority.HIGH: ("Alta", "high"),
    Priority.MEDIUM: ("Média", "medium"),
    Priority.LOW: ("Baixa", "low"),
}

STATUS_LABELS = {
    TaskStatus.PENDING: ("Pendente", "pending"),
    TaskStatus.COMPLETED: ("Concluída", "completed"),
    TaskStatus.CANCELLED: ("Cancelada", "cancelled"),
}


def _enum_value(value) -> str:
    """Retorna o valor de um Enum ou a própria string, sem depender do tipo."""
    return value.value if hasattr(value, "value") else str(value)


def badge(text: str, kind: str = "neutral") -> str:
    """Retorna o HTML de um badge com o estilo informado."""
    return f'<span class="badge badge-{kind}">{html.escape(text)}</span>'


def priority_info(priority) -> tuple[str, str]:
    """Converte uma prioridade em (rótulo, classe visual)."""
    try:
        key = Priority(_enum_value(priority).lower())
    except (ValueError, TypeError):
        return ("—", "neutral")
    return PRIORITY_LABELS.get(key, ("—", "neutral"))


def status_info(status) -> tuple[str, str]:
    """Converte um status em (rótulo, classe visual)."""
    try:
        key = TaskStatus(_enum_value(status).lower())
    except (ValueError, TypeError):
        return ("—", "neutral")
    return STATUS_LABELS.get(key, ("—", "neutral"))


def priority_badge(priority) -> str:
    label, kind = priority_info(priority)
    icon = {"high": "🔥", "medium": "⚡", "low": "↓"}.get(kind, "")
    return badge(f"{icon} {label}".strip(), kind)


def status_badge(status) -> str:
    label, kind = status_info(status)
    icon = {"pending": "🕒", "completed": "✅", "cancelled": "✖️"}.get(kind, "")
    return badge(f"{icon} {label}".strip(), kind)