import pytest
from src.gastos import adicionar, total

def test_adicionar_gasto():
    adicionar("lanche", 20)
    assert total() == 20

def test_valor_negativo():
    with pytest.raises(ValueError):
        adicionar("erro", -10)