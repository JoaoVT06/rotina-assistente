"""Página Painel do Assistente de Rotina."""

import streamlit as st

from models import TaskStatus
from task_manager import carregar_tarefas

from frontend.components.cards import render_pending_preview
from frontend.components.layout import page_header, render_empty_state
from frontend.components.metrics import metric_card
from frontend.constants import (
    PAGE_NOVA_TAREFA,
    PAGE_PAINEL,
    PAGE_ROTINA,
    PAGE_TAREFAS,
    PAGE_TITLES,
)
from frontend.utils import format_minutes, plural


def page_painel() -> None:
    emoji, title, subtitle = PAGE_TITLES[PAGE_PAINEL]
    page_header(emoji, title, subtitle)

    tasks = carregar_tarefas()
    pending = [task for task in tasks if task.status == TaskStatus.PENDING]
    completed = [task for task in tasks if task.status == TaskStatus.COMPLETED]
    cancelled = [task for task in tasks if task.status == TaskStatus.CANCELLED]
    pending_minutes = sum(task.duration for task in pending)

    metrics_columns = st.columns(4, gap="medium")
    with metrics_columns[0]:
        total_caption = (
            f"{len(completed)} {plural(len(completed), 'concluída')} · "
            f"{len(cancelled)} {plural(len(cancelled), 'cancelada')}"
            if tasks
            else "Nenhuma tarefa cadastrada"
        )
        metric_card(
            "Total de tarefas",
            str(len(tasks)),
            icon="📋",
            caption=total_caption,
            accent="indigo",
        )
    with metrics_columns[1]:
        metric_card(
            "Pendentes",
            str(len(pending)),
            icon="🕒",
            caption="aguardando execução",
            accent="amber",
        )
    with metrics_columns[2]:
        metric_card(
            "Concluídas",
            str(len(completed)),
            icon="✅",
            caption="tarefas finalizadas",
            accent="emerald",
        )
    with metrics_columns[3]:
        metric_card(
            "Tempo pendente",
            format_minutes(pending_minutes),
            icon="⏱️",
            caption="soma das durações pendentes",
            accent="slate",
        )

    st.markdown(
        '<div class="section-title">Prévia das tarefas pendentes</div>',
        unsafe_allow_html=True,
    )

    if pending:
        st.caption(
            f"{len(pending)} {plural(len(pending), 'tarefa pendente', 'tarefas pendentes')} na sua lista."
        )
        for task in pending[:3]:
            render_pending_preview(task)
        if len(pending) > 3:
            st.caption(
                f"Exibindo as 3 primeiras de {len(pending)} tarefas pendentes. "
                "A listagem completa está na seção Tarefas."
            )
    else:
        if tasks:
            render_empty_state(
                "✅",
                "Nenhuma tarefa pendente",
                "Todas as tarefas concluídas ou canceladas. Bom trabalho!",
            )
        else:
            render_empty_state(
                "🗒️",
                "Nenhuma tarefa cadastrada",
                "Comece adicionando sua primeira tarefa para organizar seu dia.",
            )

    st.divider()

    st.markdown('<div class="section-title">Por onde começar?</div>', unsafe_allow_html=True)

    steps = (
        ("➕", "Cadastre tarefas", "Defina título, descrição, duração e prioridade.", PAGE_NOVA_TAREFA, "start_nova"),
        ("📋", "Acompanhe", "Veja o status e conclua ou cancele quando terminar.", PAGE_TAREFAS, "start_tarefas"),
        ("🗓️", "Organize", "Informe seu tempo disponível e veja a rotina sugerida.", PAGE_ROTINA, "start_rotina"),
    )

    columns = st.columns(3, gap="medium")
    for column, (icon, title, description, target, key) in zip(columns, steps):
        with column:
            st.markdown(
                f"""
                <div class="start-card">
                    <div class="start-icon">{icon}</div>
                    <h3>{title}</h3>
                    <p>{description}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button("Abrir", key=key, use_container_width=True, type="primary"):
                st.session_state.page = target
                st.rerun()