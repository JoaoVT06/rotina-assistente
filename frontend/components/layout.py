"""Componentes de layout e feedback da interface Assistente de Rotina."""

import html

import streamlit as st


def page_header(emoji: str, title: str, subtitle: str) -> None:
    """Cabeçalho padrão de cada página."""
    st.markdown(
        f"""
        <div class="page-header">
            <div class="page-emoji" aria-hidden="true">{emoji}</div>
            <div class="page-text">
                <h1>{html.escape(title)}</h1>
                <p>{html.escape(subtitle)}</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def placeholder(title: str, description: str) -> None:
    """Cartão usado durante o desenvolvimento incremental de cada página."""
    st.markdown(
        f"""
        <div class="placeholder-card">
            <div class="placeholder-emoji" aria-hidden="true">🧩</div>
            <h2>{html.escape(title)}</h2>
            <p>{html.escape(description)}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_empty_state(icon: str, title: str, description: str) -> None:
    """Renderiza um estado vazio da interface."""
    st.markdown(
        f"""
        <div class="empty-state" role="status" aria-live="polite">
            <div class="empty-state-icon">{icon}</div>
            <h3>{html.escape(title)}</h3>
            <p>{html.escape(description)}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_action_button(
    label: str,
    key: str,
    *,
    on_click=None,
) -> None:
    """Renderiza um botão de ação centralizado."""
    _, column, _ = st.columns([1, 2, 1])
    with column:
        st.button(
            label,
            key=key,
            type="primary",
            use_container_width=True,
            on_click=on_click,
        )