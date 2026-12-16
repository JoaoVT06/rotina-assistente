"""Página Nova tarefa do Assistente de Rotina."""

import streamlit as st

from models import Priority, Task, TaskStatus
from task_manager import adicionar_tarefas, carregar_tarefas, salvar_tarefas

from frontend.components.layout import page_header
from frontend.constants import PAGE_NOVA_TAREFA, PAGE_TITLES


def page_nova_tarefa() -> None:
    emoji, title, subtitle = PAGE_TITLES[PAGE_NOVA_TAREFA]
    page_header(emoji, title, subtitle)

    if "form_version" not in st.session_state:
        st.session_state.form_version = 0

    success_message = st.session_state.pop("form_success", None)
    if success_message:
        st.success(success_message)
        st.caption("A tarefa já está disponível na lista Tarefas.")

    st.caption("Preencha os campos para criar uma nova tarefa. O título é obrigatório.")

    with st.form(f"form_tarefa_{st.session_state.form_version}"):
        details_columns = st.columns([3, 1], gap="medium")
        with details_columns[0]:
            task_title = st.text_input("Título", placeholder="Ex.: Estudar Python")
        with details_columns[1]:
            duration = st.number_input(
                "Duração (minutos)",
                min_value=1,
                step=1,
                value=30,
            )

        task_description = st.text_area(
            "Descrição",
            placeholder="Detalhes da tarefa (opcional)",
        )
        priority_label = st.selectbox(
            "Prioridade",
            ["Baixa", "Média", "Alta"],
            index=1,
        )

        st.caption("A tarefa será criada como pendente e aparecerá na lista Tarefas.")
        submitted = st.form_submit_button(
            "Adicionar tarefa",
            type="primary",
            use_container_width=True,
        )

    if submitted:
        errors = []
        clean_title = task_title.strip()
        clean_description = task_description.strip() or None

        if not clean_title:
            errors.append("O título não pode ficar vazio.")
        if duration <= 0:
            errors.append("A duração deve ser maior que zero.")

        if not errors:
            tasks = carregar_tarefas()
            if any(task.title == clean_title for task in tasks):
                errors.append(
                    f"Já existe uma tarefa com o título “{clean_title}”. "
                    "Ajuste o título para permitir a gestão segura."
                )

        if errors:
            st.error("\n".join(f"• {error}" for error in errors))
            return

        priority_map = {
            "Baixa": Priority.LOW,
            "Média": Priority.MEDIUM,
            "Alta": Priority.HIGH,
        }
        new_task = Task(
            title=clean_title,
            description=clean_description,
            duration=int(duration),
            priority=priority_map[priority_label],
            status=TaskStatus.PENDING,
        )

        tasks = carregar_tarefas()
        adicionar_tarefas(tasks, new_task)
        salvar_tarefas(tasks)

        st.session_state.form_version += 1
        st.session_state.form_success = "Tarefa cadastrada com sucesso!"
        st.rerun()