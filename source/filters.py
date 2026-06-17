"""Filtry Jinja - formatowanie liczb po polsku."""

NBSP = '\u00a0'


def _format_pln(value, decimals=2):
    if value is None:
        return ''
    try:
        n = float(value)
    except (TypeError, ValueError):
        return str(value)
    formatted = f'{n:,.{decimals}f}'
    # zamiana formatu en_US -> pl_PL: separator tysięcy = NBSP, dziesiętny = przecinek
    formatted = formatted.replace(',', NBSP).replace('.', ',')
    return f'{formatted}{NBSP}zł'


def _format_int(value):
    if value is None:
        return ''
    try:
        n = int(value)
    except (TypeError, ValueError):
        return str(value)
    return f'{n:,}'.replace(',', NBSP)


def register_filters(app):
    app.add_template_filter(_format_pln, name='pln')
    app.add_template_filter(_format_int, name='intpl')
