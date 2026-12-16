"""Componente de cartão de métrica da interface Assistente de Rotina."""

import html

import streamlit as st


def metric_card(
    label: str,
    value: str,
    *,
    icon: str = "",
    caption: str | None = None,
    accent: str = "indigo",
) -> None:
    """Renderiza um cartão de métrica dentro da coluna atual."""
    icon_html = f'<div class="metric-icon">{icon}</div>' if icon else ""
    caption_html = f'<div class="metric-caption">{html.escape(caption)}</div>' if caption else ""
    st.markdown(
        f"""
        <div class="metric-card metric-{accent}" role="group" aria-label="{html.escape(label)}">
            {icon_html}
            <div class="metric-content">
                <div class="metric-label">{html.escape(label)}</div>
                <div class="metric-value">{html.escape(str(value))}</div>
                {caption_html}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )