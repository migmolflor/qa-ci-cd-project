import pytest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from mi_modulo import *


def test_sumar():
    assert sumar(5, 3) == 8


def test_restar():
    assert restar(5, 3) == 2


def test_multiplicar():
    assert multiplicar(4, 3) == 12


def test_dividir():
    assert dividir(10, 2) == 5


def test_dividir_cero():
    with pytest.raises(ValueError):
        dividir(10, 0)


def test_es_par():
    assert es_par(4) is True
    assert es_par(7) is False
