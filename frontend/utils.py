"""Funções auxiliares de formatação da interface."""


def format_minutes(minutes: int) -> str:
    """Formata minutos como '45min' ou '1h 30min'."""
    total = max(int(minutes), 0)
    hours, mins = divmod(total, 60)
    if hours and mins:
        return f"{hours}h {mins:02d}min"
    if hours:
        return f"{hours}h"
    return f"{mins}min"


def plural(count: int, singular: str, plural_form: str | None = None) -> str:
    """Retorna o singular para 1 e o plural para os demais casos."""
    if count == 1:
        return singular
    return plural_form or f"{singular}s"