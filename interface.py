"""
Assistente de Rotina — interface Streamlit.

Fase 4: separação das páginas e navegação.
O backend (models.py e task_manager.py) permanece intocado.
"""

from __future__ import annotations

import os
from pathlib import Path

import streamlit as st

from frontend.navigation import main

# ---------------------------------------------------------------------------
# Configuração
# ---------------------------------------------------------------------------

# Garante que tarefas.json seja lido/gravado na pasta do projeto, mesmo que
# o Streamlit seja iniciado a partir de outro diretório.
PROJECT_DIR = Path(__file__).resolve().parent
os.chdir(PROJECT_DIR)

st.set_page_config(
    page_title="Assistente de Rotina",
    page_icon="🗓️",
    layout="wide",
)

if __name__ == "__main__":
    main()