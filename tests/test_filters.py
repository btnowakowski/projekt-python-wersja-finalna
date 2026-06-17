"""Testy filtru PLN."""

from source.filters import _format_pln, _format_int


def test_format_pln_basic():
    out = _format_pln(7438.5)
    assert 'zł' in out
    assert ',' in out  # przecinek dziesiętny

def test_format_pln_thousands():
    assert '7' in _format_pln(7438.5).split(',')[0]


def test_format_int_thousands():
    out = _format_int(7438)
    assert out.replace('\u00a0', '') == '7438'
    assert '\u00a0' in out


def test_format_pln_handles_none():
    assert _format_pln(None) == ''
