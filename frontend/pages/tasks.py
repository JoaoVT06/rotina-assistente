"""Página Tarefas do Assistente de Rotina."""

import streamlit as st

from models import Priority, TaskStatus
from task_manager import carregar_tarefas

from frontend.components.cards import render_task_card
from frontend.components.layout import (
    page_header,
    render_action_button,
    render_empty_state,
)
from frontend.constants import PAGE_TAREFAS, PAGE_TITLES
from frontend.navigation import open_nova_tarefa


STATUS_FILTERS = {
    "Todos": None,
    "Pendentes": TaskStatus.PENDING,
    "Concluídas": TaskStatus.COMPLETED,
    "Canceladas": TaskStatus.CANCELLED,
}


PRIORITY_FILTERS = {
    "Todas": None,
    "Alta": Priority.HIGH,
    "Média": Priority.MEDIUM,
    "Baixa": Priority.LOW,
}


def clear_filters() -> None:
    """Callback para voltar os filtros ao padrão."""
    st.session_state["filtro_status"] = "Todos"
    st.session_state["filtro_prioridade"] = "Todas"


def page_tarefas() -> None:
    emoji, title, subtitle = PAGE_TITLES[PAGE_TAREFAS]
    page_header(emoji, title, subtitle)

    tasks = carregar_tarefas()

    st.markdown('<div class="section-title">Filtros</div>', unsafe_allow_html=True)

    filter_columns = st.columns([1, 1])
    with filter_columns[0]:
        status_label = st.selectbox(
            "Status",
            ["Todos", "Pendentes", "Concluídas", "Canceladas"],
            index=0,
            key="filtro_status",
        )
    with filter_columns[1]:
        priority_label = st.selectbox(
            "Prioridade",
            ["Todas", "Alta", "Média", "Baixa"],
            index=0,
            key="filtro_prioridade",
        )

    status_filter = STATUS_FILTERS.get(status_label)
    priority_filter = PRIORITY_FILTERS.get(priority_label)

    filtered = [
        (index, task)
        for index, task in enumerate(tasks)
        if (status_filter is None or task.status == status_filter)
        and (priority_filter is None or task.priority == priority_filter)
    ]

    summary_columns = st.columns([3, 1])
    with summary_columns[0]:
        st.caption("Filtrar por status e prioridade.")
    with summary_columns[1]:
        st.button(
            "Limpar filtros",
            key="limpar_filtros",
            type="tertiary",
            use_container_width=True,
            on_click=clear_filters,
        )

    st.divider()

    st.markdown('<div class="section-title">Sua lista de tarefas</div>', unsafe_allow_html=True)
    st.caption(f"{len(filtered)} de {len(tasks)} tarefas")

    if not tasks:
        render_empty_state(
            "🗒️",
            "Nenhuma tarefa cadastrada",
            "Cadastre sua primeira tarefa para começar a organizar seu dia.",
        )
        render_action_button(
            "Ir para Nova tarefa",
            "empty_no_tasks",
            on_click=open_nova_tarefa,
        )
        return

    if not filtered:
        render_empty_state(
            "🔍",
            "Nenhuma tarefa encontrada",
            "Ajuste ou limpe os filtros para ver outras tarefas.",
        )
        render_action_button(
            "Limpar filtros",
            "empty_clear_filters",
            on_click=clear_filters,
        )
        return

    for index, task in filtered:
        render_task_card(task, index, tasks)