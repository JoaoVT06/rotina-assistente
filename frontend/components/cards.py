"""Cartões de tarefa da interface Assistente de Rotina."""

import html

import streamlit as st

from models import Task, TaskStatus
from task_manager import (
    cancelar_tarefa,
    completar_tarefa,
    remover_tarefa,
    salvar_tarefas,
)

from frontend.components.badges import priority_badge, status_badge
from frontend.utils import format_minutes


def render_pending_preview(task: Task) -> None:
    """Renderiza um cartão compacto de tarefa pendente para a prévia."""
    description = task.description or ""
    description_html = (
        f'<div class="task-preview-desc">{html.escape(description)}</div>'
        if description.strip()
        else '<div class="task-preview-desc"></div>'
    )

    st.markdown(
        f"""
        <div class="task-preview-card">
            <div class="task-preview-main">
                <div class="task-preview-text">
                    <div class="task-preview-title">{html.escape(task.title)}</div>
                    {description_html}
                </div>
                <div class="task-preview-meta">
                    {priority_badge(task.priority)}
                    <span class="duration-chip">⏱ {format_minutes(task.duration)}</span>
                    {status_badge(task.status)}
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _task_fingerprint(task: Task) -> str:
    """Identifica uma tarefa para validar confirmações de remoção."""
    return f"{task.title}|{task.duration}|{task.priority.value}|{task.status.value}"


def _has_duplicate_title(tasks: list[Task], title: str) -> bool:
    """Verifica se mais de uma tarefa compartilha o mesmo título."""
    return sum(1 for task in tasks if task.title == title) > 1


def render_remove_button(
    index: int,
    task: Task,
    tasks: list[Task],
    confirm_key: str,
    fingerprint: str,
) -> None:
    """Botão de remoção com bloqueio para títulos duplicados."""
    duplicate = _has_duplicate_title(tasks, task.title)

    if st.button(
        "Remover",
        key=f"remover_{index}",
        use_container_width=True,
        disabled=duplicate,
    ):
        st.session_state[confirm_key] = fingerprint
        st.rerun()

    if duplicate:
        st.caption("Remoção bloqueada por título duplicado.")


def render_task_card(task: Task, index: int, tasks: list[Task]) -> None:
    """Renderiza um cartão completo com ações e confirmação de remoção."""
    confirm_key = f"confirm_remove_{index}"
    fingerprint = _task_fingerprint(task)

    if st.session_state.get(confirm_key) not in (None, fingerprint):
        st.session_state.pop(confirm_key, None)

    with st.container(border=True):
        title_column, status_column = st.columns([3, 1])
        with title_column:
            st.markdown(
                f'<div class="task-card-title">{html.escape(task.title)}</div>',
                unsafe_allow_html=True,
            )
        with status_column:
            st.markdown(status_badge(task.status), unsafe_allow_html=True)

        if task.description:
            st.markdown(
                f'<div class="task-card-desc">{html.escape(task.description)}</div>',
                unsafe_allow_html=True,
            )

        meta_columns = st.columns([1, 1, 2])
        with meta_columns[0]:
            st.markdown(priority_badge(task.priority), unsafe_allow_html=True)
        with meta_columns[1]:
            st.markdown(
                f'<span class="duration-chip">⏱ {format_minutes(task.duration)}</span>',
                unsafe_allow_html=True,
            )
        with meta_columns[2]:
            if _has_duplicate_title(tasks, task.title):
                st.markdown(
                    '<span class="warning-chip">Título duplicado</span>',
                    unsafe_allow_html=True,
                )

        if task.status == TaskStatus.PENDING:
            action_columns = st.columns([1, 1, 1])
            with action_columns[0]:
                if st.button(
                    "Concluir",
                    key=f"concluir_{index}",
                    use_container_width=True,
                    type="primary",
                ):
                    st.session_state.pop(confirm_key, None)
                    if completar_tarefa(task):
                        salvar_tarefas(tasks)
                        st.success("Tarefa concluída!")
                        st.rerun()
                    st.error("Não foi possível concluir a tarefa.")
            with action_columns[1]:
                if st.button(
                    "Cancelar",
                    key=f"cancelar_{index}",
                    use_container_width=True,
                ):
                    st.session_state.pop(confirm_key, None)
                    if cancelar_tarefa(task):
                        salvar_tarefas(tasks)
                        st.success("Tarefa cancelada!")
                        st.rerun()
                    st.error("Não foi possível cancelar a tarefa.")
            with action_columns[2]:
                render_remove_button(index, task, tasks, confirm_key, fingerprint)
        else:
            st.caption(
                "Esta tarefa não está pendente: concluir e cancelar não estão disponíveis."
            )
            render_remove_button(index, task, tasks, confirm_key, fingerprint)

        if st.session_state.get(confirm_key) == fingerprint:
            st.markdown(
                '<div class="confirm-box" role="alert">'
                "<strong>Remover esta tarefa?</strong> "
                "A exclusão será permanente."
                "</div>",
                unsafe_allow_html=True,
            )
            confirm_columns = st.columns([1, 1])
            with confirm_columns[0]:
                if st.button(
                    "Confirmar remoção",
                    key=f"confirm_remover_{index}",
                    type="primary",
                    use_container_width=True,
                ):
                    if _has_duplicate_title(tasks, task.title):
                        st.session_state.pop(confirm_key, None)
                        st.error(
                            "Não foi possível remover: existem tarefas com este título."
                        )
                        st.rerun()

                    if remover_tarefa(tasks, task.title):
                        salvar_tarefas(tasks)
                        st.success("Tarefa removida!")
                        st.rerun()
                    st.error("Não foi possível remover a tarefa.")
            with confirm_columns[1]:
                if st.button(
                    "Cancelar",
                    key=f"cancel_confirm_{index}",
                    use_container_width=True,
                ):
                    st.session_state.pop(confirm_key, None)
                    st.rerun()