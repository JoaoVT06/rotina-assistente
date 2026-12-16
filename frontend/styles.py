"""Estilos CSS da interface Assistente de Rotina."""

import streamlit as st


CSS = """
:root {
    --app-bg: #f4f6f8;
    --app-surface: #ffffff;
    --app-text: #0f172a;
    --app-muted: #64748b;
    --app-border: #e5e7eb;
    --app-border-strong: #d7dce3;
    --app-primary: #2563eb;
    --app-primary-dark: #1d4ed8;
    --app-primary-soft: #eff6ff;
    --app-blue-soft: #dbeafe;
    --app-blue-text: #1d4ed8;
    --app-success-soft: #dcfce7;
    --app-success-text: #166534;
    --app-warning-soft: #fef3c7;
    --app-warning-text: #92400e;
    --app-danger-soft: #fee2e2;
    --app-danger-text: #b91c1c;
    --app-neutral-soft: #f1f5f9;
    --app-neutral-text: #475569;
    --app-shadow-sm: 0 1px 2px rgba(15, 23, 42, 0.04), 0 8px 24px rgba(15, 23, 42, 0.04);
    --app-shadow-md: 0 4px 12px rgba(15, 23, 42, 0.05), 0 16px 40px rgba(15, 23, 42, 0.06);
}

.stApp {
    background: var(--app-bg);
    color: var(--app-text);
    font-family: "Inter", "Segoe UI", system-ui, -apple-system, "Helvetica Neue", Arial, sans-serif;
    font-size: 16px;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-right: 2rem;
    padding-bottom: 3rem;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: var(--app-surface) !important;
    border-right: 1px solid var(--app-border) !important;
}

[data-testid="stSidebar"] > div {
    padding-top: 1.4rem;
}

.sidebar-brand {
    display: flex;
    align-items: center;
    gap: 0.8rem;
    padding: 0.25rem 0.25rem 1.4rem;
}

.sidebar-logo {
    display: grid;
    place-items: center;
    width: 48px;
    height: 48px;
    border-radius: 14px;
    background: var(--app-primary-soft);
    font-size: 1.55rem;
    line-height: 1;
}

.sidebar-title {
    font-size: 1.05rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    color: var(--app-text);
}

.sidebar-subtitle {
    margin-top: 0.1rem;
    font-size: 0.78rem;
    color: var(--app-muted);
}

.sidebar-nav-label {
    padding: 0.25rem 0.25rem 0.65rem;
    font-size: 0.68rem;
    font-weight: 800;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: #94a3b8;
}

[data-testid="stSidebar"] button {
    border: 1px solid transparent !important;
    border-radius: 12px !important;
    background: var(--app-surface) !important;
    color: #334155 !important;
    font-size: 0.94rem !important;
    font-weight: 600 !important;
    padding: 0.7rem 0.9rem !important;
    text-align: left !important;
    justify-content: flex-start !important;
    transition: background 0.15s ease, color 0.15s ease, border-color 0.15s ease;
}

[data-testid="stSidebar"] button:hover {
    border-color: #bfdbfe !important;
    background: var(--app-primary-soft) !important;
    color: var(--app-primary) !important;
}

/* Cabeçalho de página */
.page-header {
    display: flex;
    align-items: center;
    gap: 1rem;
    margin-bottom: 1.6rem;
    padding: 1.4rem 1.6rem;
    background: var(--app-surface) !important;
    border: 1px solid var(--app-border) !important;
    border-radius: 20px;
    box-shadow: var(--app-shadow-sm);
}

.page-emoji {
    display: grid;
    place-items: center;
    flex: 0 0 auto;
    width: 64px;
    height: 64px;
    border-radius: 18px;
    background: var(--app-primary-soft);
    color: var(--app-primary);
    font-size: 2rem;
    line-height: 1;
}

.page-text h1 {
    margin: 0;
    color: var(--app-text);
    font-size: 1.7rem;
    font-weight: 800;
    letter-spacing: -0.03em;
}

.page-text p {
    margin: 0.35rem 0 0;
    color: var(--app-muted);
    font-size: 0.95rem;
    line-height: 1.5;
}

/* Hero inicial */
.hero-card {
    display: flex;
    align-items: center;
    gap: 1.2rem;
    margin-bottom: 1.8rem;
    padding: 1.8rem 2rem;
    background: linear-gradient(135deg, #2563eb 0%, #3b82f6 100%);
    border-radius: 24px;
    color: #ffffff;
    box-shadow: 0 18px 40px rgba(37, 99, 235, 0.18);
}

.hero-emoji {
    display: grid;
    place-items: center;
    flex: 0 0 auto;
    width: 72px;
    height: 72px;
    border-radius: 20px;
    background: rgba(255, 255, 255, 0.16);
    font-size: 2.4rem;
    line-height: 1;
}

.hero-eyebrow {
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.16em;
    opacity: 0.9;
    text-transform: uppercase;
}

.hero-title {
    margin: 0.35rem 0 0.4rem;
    font-size: 1.65rem;
    letter-spacing: -0.03em;
}

.hero-text {
    max-width: 70ch;
    margin: 0;
    font-size: 0.98rem;
    line-height: 1.55;
    opacity: 0.95;
}

/* Cartões de início */
.section-title {
    margin: 0 0 0.9rem;
    font-size: 1.05rem;
    font-weight: 800;
    letter-spacing: -0.01em;
}

.start-card {
    height: 100%;
    min-height: 210px;
    padding: 1.3rem;
    background: var(--app-surface);
    border: 1px solid var(--app-border);
    border-radius: 18px;
    box-shadow: var(--app-shadow-sm);
    transition: border-color 0.15s ease, box-shadow 0.15s ease;
}

.start-icon {
    display: grid;
    place-items: center;
    width: 48px;
    height: 48px;
    border-radius: 14px;
    background: var(--app-primary-soft);
    color: var(--app-primary);
    font-size: 1.5rem;
    line-height: 1;
}

.start-card h3 {
    margin: 0.8rem 0 0.35rem;
    font-size: 1.05rem;
}

.start-card p {
    margin: 0;
    color: var(--app-muted);
    font-size: 0.9rem;
    line-height: 1.5;
}

/* Estado de carregamento / desenvolvimento */
.placeholder-card {
    padding: 3rem 2rem;
    background: var(--app-surface);
    border: 1px dashed #cbd5e1;
    border-radius: 22px;
    text-align: center;
}

.placeholder-emoji {
    display: grid;
    place-items: center;
    width: 64px;
    height: 64px;
    margin: 0 auto;
    border-radius: 50%;
    background: var(--app-primary-soft);
    color: var(--app-primary);
    font-size: 2rem;
    line-height: 1;
}

.placeholder-card h2 {
    margin: 0.8rem 0 0.4rem;
    font-size: 1.3rem;
}

.placeholder-card p {
    max-width: 55ch;
    margin: 0 auto;
    color: var(--app-muted);
    line-height: 1.5;
}

/* Badges */
.badge {
    display: inline-flex;
    align-items: center;
    gap: 0.3rem;
    padding: 0.3rem 0.65rem;
    border-radius: 999px;
    font-size: 0.75rem;
    font-weight: 700;
    line-height: 1;
    white-space: nowrap;
}

.badge-pending { background: var(--app-blue-soft); color: var(--app-blue-text); }
.badge-completed { background: var(--app-success-soft); color: var(--app-success-text); }
.badge-cancelled { background: var(--app-neutral-soft); color: var(--app-neutral-text); }
.badge-high { background: var(--app-danger-soft); color: var(--app-danger-text); }
.badge-medium { background: var(--app-warning-soft); color: var(--app-warning-text); }
.badge-low { background: var(--app-success-soft); color: var(--app-success-text); }
.badge-neutral { background: var(--app-neutral-soft); color: var(--app-neutral-text); }

/* Métricas */
.metric-card {
    position: relative;
    overflow: hidden;
    padding: 1.2rem 1.3rem 1.25rem;
    background: var(--app-surface);
    border: 1px solid var(--app-border);
    border-radius: 18px;
    box-shadow: var(--app-shadow-sm);
}

.metric-card::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 4px;
    background: var(--metric-accent, var(--app-primary));
}

.metric-icon {
    display: grid;
    place-items: center;
    width: 42px;
    height: 42px;
    margin-bottom: 0.8rem;
    border-radius: 12px;
    background: var(--app-primary-soft);
    color: var(--app-primary);
    font-size: 1.2rem;
    line-height: 1;
}

.metric-content {
    min-width: 0;
}

.metric-label {
    color: var(--app-muted);
    font-size: 0.72rem;
    font-weight: 800;
    letter-spacing: 0.08em;
    text-transform: uppercase;
}

.metric-value {
    margin-top: 0.35rem;
    color: var(--app-text);
    font-size: 1.8rem;
    font-weight: 800;
    letter-spacing: -0.03em;
    line-height: 1.1;
}

.metric-caption {
    margin-top: 0.3rem;
    color: var(--app-muted);
    font-size: 0.82rem;
    line-height: 1.4;
}

.metric-indigo { --metric-accent: #2563eb; }
.metric-emerald { --metric-accent: #10b981; }
.metric-amber { --metric-accent: #f59e0b; }
.metric-rose { --metric-accent: #f43f5e; }
.metric-slate { --metric-accent: #64748b; }

/* Prévia de tarefas pendentes */
.task-preview-card {
    margin-bottom: 0.8rem;
    padding: 1.1rem 1.25rem;
    background: var(--app-surface);
    border: 1px solid var(--app-border);
    border-left: 4px solid var(--app-primary);
    border-radius: 16px;
    box-shadow: var(--app-shadow-sm);
}

.task-preview-main {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 1rem;
}

.task-preview-text {
    flex: 1;
    min-width: 0;
}

.task-preview-title {
    color: var(--app-text);
    font-size: 1.05rem;
    font-weight: 800;
    letter-spacing: -0.01em;
}

.task-preview-desc {
    margin-top: 0.25rem;
    color: var(--app-muted);
    font-size: 0.9rem;
    line-height: 1.5;
    white-space: pre-wrap;
}

.task-preview-meta {
    display: flex;
    align-items: center;
    justify-content: flex-end;
    gap: 0.45rem;
    flex-wrap: wrap;
}

.duration-chip {
    padding: 0.3rem 0.6rem;
    background: var(--app-neutral-soft);
    border-radius: 999px;
    color: var(--app-neutral-text);
    font-size: 0.78rem;
    font-weight: 700;
    white-space: nowrap;
}

.empty-state {
    padding: 2.4rem 1.8rem;
    background: var(--app-surface);
    border: 1px dashed #cbd5e1;
    border-radius: 22px;
    text-align: center;
}

.empty-state-icon {
    display: grid;
    place-items: center;
    width: 64px;
    height: 64px;
    margin: 0 auto;
    border-radius: 50%;
    background: var(--app-primary-soft);
    color: var(--app-primary);
    font-size: 2rem;
    line-height: 1;
}

.empty-state h3 {
    margin: 0.8rem 0 0.3rem;
    color: var(--app-text);
    font-size: 1.15rem;
}

.empty-state p {
    max-width: 55ch;
    margin: 0 auto;
    color: var(--app-muted);
    font-size: 0.92rem;
    line-height: 1.5;
}

/* Cartões de tarefas */
div[data-testid="stVerticalBlock"]:has(> [data-testid="stLayoutWrapper"] > [data-testid="stHorizontalBlock"] .task-card-title) {
    padding: 1.25rem !important;
    background: var(--app-surface) !important;
    border: 1px solid var(--app-border) !important;
    border-radius: 16px !important;
    box-shadow: var(--app-shadow-sm) !important;
}

.task-card-title {
    color: var(--app-text);
    font-size: 1.1rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    overflow-wrap: anywhere;
}

.task-card-desc {
    margin-top: 0.45rem;
    color: var(--app-muted);
    font-size: 0.92rem;
    line-height: 1.5;
    white-space: pre-wrap;
    overflow-wrap: anywhere;
}

.warning-chip {
    display: inline-flex;
    align-items: center;
    padding: 0.3rem 0.6rem;
    background: var(--app-warning-soft);
    border-radius: 999px;
    color: var(--app-warning-text);
    font-size: 0.75rem;
    font-weight: 700;
}

.confirm-box {
    margin: 0.9rem 0 0.7rem;
    padding: 0.9rem 1rem;
    background: #fff7ed;
    border: 1px solid #fecaca;
    border-radius: 14px;
    color: #9a3412;
    font-size: 0.9rem;
    line-height: 1.5;
}

.confirm-box strong {
    color: #7f1d1d;
}

/* Botões */
.stButton > button,
.stFormSubmitButton > button {
    min-height: 40px;
    border-radius: 12px !important;
    font-weight: 600 !important;
    padding: 0.6rem 1rem !important;
    transition: transform 0.15s ease, background 0.15s ease, border-color 0.15s ease, box-shadow 0.15s ease;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    transform: translateY(-1px);
}

[data-testid="stBaseButton-primary"] {
    background: var(--app-primary) !important;
    border: 1px solid var(--app-primary) !important;
    color: #ffffff !important;
}

[data-testid="stBaseButton-primary"]:hover {
    background: var(--app-primary-dark) !important;
    border-color: var(--app-primary-dark) !important;
}

[data-testid="stBaseButton-secondary"] {
    background: var(--app-surface) !important;
    border: 1px solid var(--app-border) !important;
    color: #334155 !important;
}

[data-testid="stBaseButton-secondary"]:hover {
    background: var(--app-primary-soft) !important;
    border-color: #bfdbfe !important;
    color: var(--app-primary) !important;
}

[data-testid="stBaseButton-tertiary"] {
    background: transparent !important;
    border: 1px solid transparent !important;
    color: var(--app-primary) !important;
}

[data-testid="stBaseButton-tertiary"]:hover {
    background: var(--app-primary-soft) !important;
}

.stButton > button:disabled,
.stFormSubmitButton > button:disabled {
    opacity: 0.55;
    cursor: not-allowed;
    transform: none;
}

.stButton > button:focus-visible,
.stFormSubmitButton > button:focus-visible {
    outline: none;
    box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.2);
}

/* Controles de entrada */
div:has(> input[type="text"]),
div:has(> input[type="number"]),
div:has(> textarea) {
    background: var(--app-surface) !important;
    border: 1px solid var(--app-border) !important;
    border-radius: 12px !important;
    box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03) !important;
}

div:has(> input[type="text"]:focus),
div:has(> input[type="number"]:focus),
div:has(> textarea:focus) {
    border-color: var(--app-primary) !important;
    box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.15) !important;
}

input,
textarea {
    font-family: inherit;
    font-size: 0.92rem;
    color: var(--app-text);
}

input::placeholder,
textarea::placeholder {
    color: #94a3b8;
}

[role="listbox"] {
    background: var(--app-surface) !important;
    border: 1px solid var(--app-border) !important;
    border-radius: 12px !important;
    box-shadow: var(--app-shadow-md) !important;
}

[role="option"] {
    color: var(--app-text) !important;
}

[role="option"]:hover {
    background: var(--app-primary-soft) !important;
}

/* Alertas e mensagens */
[data-testid="stAlertContainer"] {
    border-radius: 12px !important;
    border-style: solid !important;
    border-width: 1px !important;
}

[data-testid="stAlertContainer"]:has([data-testid="stAlertContentSuccess"]) {
    background: #f0fdf4 !important;
    border-color: #bbf7d0 !important;
    color: var(--app-success-text) !important;
}

[data-testid="stAlertContainer"]:has([data-testid="stAlertContentError"]) {
    background: #fef2f2 !important;
    border-color: #fecaca !important;
    color: var(--app-danger-text) !important;
}

[data-testid="stAlertContainer"]:has([data-testid="stAlertContentWarning"]) {
    background: #fffbeb !important;
    border-color: #fde68a !important;
    color: var(--app-warning-text) !important;
}

[data-testid="stAlertContainer"]:has([data-testid="stAlertContentInfo"]) {
    background: var(--app-primary-soft) !important;
    border-color: #bfdbfe !important;
    color: var(--app-blue-text) !important;
}

/* Detalhes de página */
[data-testid="stCaptionContainer"] p {
    color: var(--app-muted);
    font-size: 0.82rem;
}

hr,
[data-testid="stDivider"] > div {
    border: none;
    border-top: 1px solid var(--app-border) !important;
    margin: 1.5rem 0;
}

a {
    color: var(--app-primary);
    text-decoration: none;
}

a:hover {
    text-decoration: underline;
}

code {
    padding: 0.1rem 0.35rem;
    background: var(--app-neutral-soft);
    border-radius: 6px;
    color: var(--app-text);
    font-size: 0.9em;
}

::selection {
    background: var(--app-blue-soft);
    color: var(--app-text);
}

@media (max-width: 900px) {
    .block-container {
        padding-top: 1.5rem;
        padding-right: 1.25rem;
        padding-bottom: 2rem;
    }

    .page-header {
        padding: 1.1rem 1.25rem;
    }

    .hero-card {
        padding: 1.4rem 1.5rem;
    }
}

@media (max-width: 640px) {
    .block-container {
        padding-top: 1rem;
        padding-right: 0.9rem;
        padding-bottom: 2rem;
        padding-left: 0.9rem;
    }

    .page-header {
        flex-direction: column;
        align-items: flex-start;
        gap: 0.75rem;
        padding: 1rem;
        border-radius: 18px;
    }

    .page-emoji {
        width: 52px;
        height: 52px;
        min-width: 52px;
        border-radius: 14px;
        font-size: 1.6rem;
    }

    .page-text h1 {
        font-size: 1.45rem;
    }

    .page-text p {
        font-size: 0.9rem;
    }

    .hero-card {
        flex-direction: column;
        align-items: flex-start;
        gap: 0.9rem;
        padding: 1.3rem 1.25rem;
        border-radius: 20px;
    }

    .hero-emoji {
        width: 60px;
        height: 60px;
        border-radius: 16px;
        font-size: 2rem;
    }

    .hero-title {
        font-size: 1.4rem;
    }

    .hero-text {
        font-size: 0.92rem;
    }

    .start-card {
        min-height: 0;
        padding: 1.1rem;
    }

    .task-preview-main {
        flex-direction: column;
    }

    .task-preview-meta {
        justify-content: flex-start;
    }

    .metric-card {
        padding: 1rem 1.05rem 1.05rem;
    }

    .metric-value {
        font-size: 1.55rem;
    }

    .empty-state {
        padding: 2rem 1.25rem;
    }

    .task-card-title {
        font-size: 1.05rem;
    }

    .task-card-desc {
        font-size: 0.9rem;
    }
}

@media (max-width: 640px) {
    .stHorizontalBlock:has(.metric-card) .stColumn {
        width: 100% !important;
        flex-basis: 100% !important;
        min-width: 0 !important;
    }

    .stHorizontalBlock:has(.start-card) .stColumn {
        width: 100% !important;
        flex-basis: 100% !important;
        min-width: 0 !important;
    }
}
"""


def inject_css() -> None:
    st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)