"""Página Rotina do Assistente de Rotina."""

import html

import streamlit as st

from models import Task, TaskStatus
from task_manager import carregar_tarefas, organizar_rotina

from frontend.components.badges import badge, priority_badge
from frontend.components.layout import page_header, render_empty_state
from frontend.components.metrics import metric_card
from frontend.constants import PAGE_ROTINA, PAGE_TITLES
from frontend.utils import format_minutes, plural


def _render_tarefa(task: Task, incluida: bool = True) -> None:
    """Renderiza uma tarefa nas listas da rotina."""
    with st.container(border=True):
        colunas = st.columns([3, 1, 1])
        with colunas[0]:
            st.markdown(
                f'<div class="task-card-title">{html.escape(task.title)}</div>',
                unsafe_allow_html=True,
            )
            if task.description:
                st.markdown(
                    f'<div class="task-card-desc">{html.escape(task.description)}</div>',
                    unsafe_allow_html=True,
                )
            status_label = "Incluída" if incluida else "Não incluída"
            status_kind = "low" if incluida else "neutral"
            st.markdown(badge(status_label, status_kind), unsafe_allow_html=True)
        with colunas[1]:
            st.markdown(priority_badge(task.priority), unsafe_allow_html=True)
        with colunas[2]:
            st.markdown(
                f'<span class="duration-chip">⏱ {format_minutes(task.duration)}</span>',
                unsafe_allow_html=True,
            )


def _render_barra_tempo(tempo_total: int, tempo_disponivel: int, tempo_restante: int) -> None:
    """Renderiza um resumo visual do tempo utilizado e restante."""
    if tempo_disponivel <= 0:
        return

    percentual = int(round(tempo_total / tempo_disponivel * 100))
    percentual = max(0, min(100, percentual))

    st.markdown(
        f"""
        <div style="margin: 0 0 1rem;">
          <div style="display: flex; justify-content: space-between; flex-wrap: wrap; gap: 0.25rem 1rem; font-size: 0.82rem; color: #475569; margin-bottom: 0.4rem;">
            <span>Tempo utilizado</span>
            <span>{format_minutes(tempo_total)} de {format_minutes(tempo_disponivel)}</span>
          </div>
          <div style="height: 10px; background: #e2e8f0; border-radius: 999px; overflow: hidden;">
            <div style="width: {percentual}%; height: 100%; background: #2563eb; border-radius: 999px;"></div>
          </div>
          <div style="margin-top: 0.4rem; font-size: 0.82rem; color: #475569;">
            {format_minutes(tempo_restante)} restantes
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def page_rotina() -> None:
    emoji, title, subtitle = PAGE_TITLES[PAGE_ROTINA]
    page_header(emoji, title, subtitle)

    st.caption(
        "Informe o tempo disponível e organize apenas as tarefas pendentes por prioridade. "
        "A rotina inclui, em ordem de prioridade, as tarefas que couberam no tempo."
    )

    st.markdown('<div class="section-title">Tempo disponível</div>', unsafe_allow_html=True)

    unidade = st.radio(
        "Unidade do tempo",
        ["Horas", "Minutos"],
        horizontal=True,
        key="rotina_unidade",
    )

    if unidade == "Horas":
        horas = st.number_input(
            "Tempo disponível (horas)",
            min_value=None,
            value=2,
            step=1,
            key="rotina_horas",
        )
        tempo_minutos = int(horas) * 60
    else:
        minutos = st.number_input(
            "Tempo disponível (minutos)",
            min_value=None,
            value=120,
            step=1,
            key="rotina_minutos",
        )
        tempo_minutos = int(minutos)

    st.caption(f"Tempo disponível: {format_minutes(tempo_minutos)}")
    submitted = st.button("Organizar rotina", type="primary", use_container_width=True)

    if not submitted:
        return

    if tempo_minutos <= 0:
        st.error(
            "O tempo disponível deve ser maior que zero. "
            "Informe um valor válido para organizar a rotina."
        )
        return

    tasks = carregar_tarefas()
    pendentes = [tarefa for tarefa in tasks if tarefa.status == TaskStatus.PENDING]

    if not pendentes:
        render_empty_state(
            "🗓️",
            "Nenhuma tarefa pendente",
            "Cadastre uma tarefa pendente para organizá-la pelo tempo disponível.",
        )
        return

    rotina_organizada, tempo_total, tempo_restante, tarefas_nao_selecionadas = (
        organizar_rotina(tasks, tempo_minutos)
    )

    st.caption(
        f"Tempo disponível: {format_minutes(tempo_minutos)} · "
        f"{len(pendentes)} {plural(len(pendentes), 'tarefa pendente', 'tarefas pendentes')}"
    )

    st.markdown('<div class="section-title">Resumo da rotina</div>', unsafe_allow_html=True)
    _render_barra_tempo(tempo_total, tempo_minutos, tempo_restante)

    colunas = st.columns(4, gap="medium")
    with colunas[0]:
        metric_card(
            "Tempo total utilizado",
            format_minutes(tempo_total),
            icon="⏱️",
            caption="soma das durações",
            accent="indigo",
        )
    with colunas[1]:
        metric_card(
            "Tempo restante",
            format_minutes(tempo_restante),
            icon="🕒",
            caption="do tempo disponível",
            accent="amber",
        )
    with colunas[2]:
        metric_card(
            "Tarefas selecionadas",
            str(len(rotina_organizada)),
            icon="✅",
            caption=plural(
                len(rotina_organizada),
                "tarefa incluída",
                "tarefas incluídas",
            ),
            accent="emerald",
        )
    with colunas[3]:
        metric_card(
            "Tarefas não selecionadas",
            str(len(tarefas_nao_selecionadas)),
            icon="📋",
            caption=plural(
                len(tarefas_nao_selecionadas),
                "tarefa fora do período",
                "tarefas fora do período",
            ),
            accent="slate",
        )

    st.markdown(
        '<div class="section-title">Tarefas selecionadas</div>',
        unsafe_allow_html=True,
    )
    st.caption(
        f"{len(rotina_organizada)} tarefas incluídas · "
        f"{format_minutes(tempo_total)} de tempo"
    )
    if rotina_organizada:
        for tarefa in rotina_organizada:
            _render_tarefa(tarefa, incluida=True)
    else:
        render_empty_state(
            "⏱️",
            "Nenhuma tarefa couber no período",
            "Aumente o tempo disponível ou revise as tarefas pendentes.",
        )

    st.markdown(
        '<div class="section-title">Tarefas que não couberam</div>',
        unsafe_allow_html=True,
    )
    if tarefas_nao_selecionadas:
        st.caption(f"{len(tarefas_nao_selecionadas)} tarefas fora do período")
        for tarefa in tarefas_nao_selecionadas:
            _render_tarefa(tarefa, incluida=False)
    else:
        st.success("Todas as tarefas pendentes caberam no período informado.")