"""Menu lateral e ponto de entrada da aplicação.

Fase 7: apresentação moderna do menu, inspirada em Notion e Todoist.
A lógica de navegação permanece nos botões e na sessão ``page``.
"""

from __future__ import annotations

import streamlit as st

from frontend.constants import (
    NAV_ITEMS,
    PAGE_NOVA_TAREFA,
    PAGE_PAINEL,
    PAGE_ROTINA,
    PAGE_TAREFAS,
)
from frontend.styles import inject_css

_SIDEBAR_CSS = """
<style>
  [data-testid="stSidebar"] {
    background: #f8fafc !important;
  }

  .sidebar-brand {
    display: flex !important;
    align-items: center !important;
    gap: 0.9rem !important;
    padding: 0.35rem 0.35rem 1.45rem !important;
  }

  .sidebar-brand-text {
    min-width: 0 !important;
  }

  .sidebar-logo {
    flex: 0 0 auto !important;
    display: grid !important;
    place-items: center !important;
    width: 52px !important;
    height: 52px !important;
    border-radius: 16px !important;
    background: #eff6ff !important;
    color: #2563eb !important;
  }

  .sidebar-logo svg {
    width: 26px !important;
    height: 26px !important;
  }

  .sidebar-title {
    font-size: 1.12rem !important;
    line-height: 1.2 !important;
    font-weight: 800 !important;
    letter-spacing: -0.02em !important;
    color: #0f172a !important;
  }

  .sidebar-subtitle {
    margin-top: 0.12rem !important;
    font-size: 0.8rem !important;
    line-height: 1.3 !important;
    color: #64748b !important;
  }

  .sidebar-nav-label {
    padding: 0.2rem 0.35rem 0.65rem !important;
    font-size: 0.68rem !important;
    font-weight: 800 !important;
    letter-spacing: 0.14em !important;
    text-transform: uppercase !important;
    color: #94a3b8 !important;
  }

  [data-testid="stSidebar"] [data-testid="stBaseButton-secondary"],
  [data-testid="stSidebar"] [data-testid="stBaseButton-primary"] {
    width: 100% !important;
    min-height: 46px !important;
    padding: 0.72rem 0.9rem !important;
    border: 1px solid #e2e8f0 !important;
    border-radius: 12px !important;
    background: #ffffff !important;
    color: #334155 !important;
    font-size: 0.94rem !important;
    font-weight: 600 !important;
    text-align: left !important;
    justify-content: flex-start !important;
    transition: background 0.15s ease, color 0.15s ease, border-color 0.15s ease;
  }

  [data-testid="stSidebar"] [data-testid="stBaseButton-secondary"]:hover {
    border-color: #bfdbfe !important;
    background: #eff6ff !important;
    color: #2563eb !important;
  }

  .sidebar-storage {
    display: flex !important;
    align-items: flex-start !important;
    gap: 0.7rem !important;
    margin-top: 0.8rem !important;
    padding: 0.8rem !important;
    border: 1px solid #e2e8f0 !important;
    border-radius: 12px !important;
    background: #ffffff !important;
  }

  .sidebar-storage-icon {
    flex: 0 0 auto !important;
    display: grid !important;
    place-items: center !important;
    width: 32px !important;
    height: 32px !important;
    border-radius: 10px !important;
    background: #eff6ff !important;
    color: #2563eb !important;
  }

  .sidebar-storage-title {
    font-size: 0.68rem !important;
    font-weight: 800 !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
    color: #64748b !important;
  }

  .sidebar-storage-text {
    margin-top: 0.18rem !important;
    font-size: 0.8rem !important;
    line-height: 1.35 !important;
    color: #334155 !important;
  }

  .sidebar-storage-text strong {
    color: #2563eb !important;
  }
</style>
"""

_ACTIVE_NAV_CSS = """
<style>
  [data-testid="stSidebar"] [class*="st-key-nav_{active_key}"] div[data-testid="stButton"] > button[data-testid="stBaseButton-secondary"] {
    border-color: #bfdbfe !important;
    background-color: #eff6ff !important;
    background-image: none !important;
    color: #2563eb !important;
    font-weight: 700 !important;
    box-shadow: inset 3px 0 0 #2563eb !important;
  }

  [data-testid="stSidebar"] [class*="st-key-nav_{active_key}"] div[data-testid="stButton"] > button[data-testid="stBaseButton-secondary"]:hover {
    border-color: #93c5fd !important;
    background-color: #dbeafe !important;
    background-image: none !important;
    color: #1d4ed8 !important;
    box-shadow: inset 3px 0 0 #1d4ed8 !important;
  }
</style>
"""


def open_nova_tarefa() -> None:
    """Mantém a entrada original para compatibilidade."""
    st.session_state.page = PAGE_NOVA_TAREFA


def render_sidebar() -> None:
    """Renderiza a marca, a navegação e o rodapé do sidebar."""
    st.sidebar.markdown(_SIDEBAR_CSS, unsafe_allow_html=True)

    active_page = st.session_state.get("page", PAGE_PAINEL)
    active_key = active_page.replace(" ", "-")
    st.sidebar.markdown(_ACTIVE_NAV_CSS.replace("{active_key}", active_key), unsafe_allow_html=True)

    st.sidebar.markdown(
        """
        <div class="sidebar-brand">
          <div class="sidebar-logo">
            <svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
              <rect x="3" y="5" width="18" height="16" rx="3"></rect>
              <path d="M8 3v4M16 3v4M3 10h18"></path>
              <path d="M8 14h2M14 14h2M8 17h2"></path>
            </svg>
          </div>
          <div class="sidebar-brand-text">
            <div class="sidebar-title">Assistente de Rotina</div>
            <div class="sidebar-subtitle">Sua rotina, organizada.</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.sidebar.markdown('<div class="sidebar-nav-label">Menu</div>', unsafe_allow_html=True)

    for label, _icon, _description in NAV_ITEMS:
        if st.sidebar.button(
            label,
            key=f"nav_{label}",
            use_container_width=True,
        ):
            st.session_state.page = label
            st.rerun()

    st.sidebar.divider()
    st.sidebar.markdown(
        """
        <div class="sidebar-storage">
          <div class="sidebar-storage-icon">
            <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
              <path d="M4 7c0-1.7 3.6-3 8-3s8 1.3 8 3-3.6 3-8 3-8-1.3-8-3Z"></path>
              <path d="M4 7v10c0 1.7 3.6 3 8 3s8-1.3 8-3V7"></path>
              <path d="M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"></path>
            </svg>
          </div>
          <div>
            <div class="sidebar-storage-title">Armazenamento</div>
            <div class="sidebar-storage-text">Dados salvos localmente em <strong>tarefas.json</strong>.</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def main() -> None:
    """Roteia a página solicitada e mantém a entrada única."""
    from frontend.pages.dashboard import page_painel
    from frontend.pages.new_task import page_nova_tarefa
    from frontend.pages.routine import page_rotina
    from frontend.pages.tasks import page_tarefas

    st.session_state.setdefault("page", PAGE_PAINEL)

    inject_css()
    render_sidebar()

    page = st.session_state.get("page", PAGE_PAINEL)
    if page == PAGE_TAREFAS:
        page_tarefas()
    elif page == PAGE_NOVA_TAREFA:
        page_nova_tarefa()
    elif page == PAGE_ROTINA:
        page_rotina()
    else:
        page_painel()