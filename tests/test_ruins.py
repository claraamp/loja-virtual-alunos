"""Testes "que não testam": exercício da Aula 05.

Todos passam. Prove, alterando o código para uma versão errada, que
eles não protegem nada. Depois reescreva cada um.
"""

import pytest

from carrinho import Carrinho
from descontos.cupom import aplica_cupom
from erros import CupomInvalido
from frete import calcula_frete


# --- 1. test_aplica_cupom -------------------------------------------------
# ANTES:
# def test_aplica_cupom():
#     resultado = aplica_cupom(100, "PROMO10")
#     assert resultado == aplica_cupom(100, "PROMO10")
#
# PROBLEMA: compara a função com ela mesma, então nunca falha.
# PROVA: em src/descontos/cupom.py, trocar "PROMO10": 0.10 por 0.50
#        -> o teste antigo continua passando.
# SOLUÇÃO: comparar com o valor esperado calculado à mão.
def test_promo10_da_dez_por_cento_de_desconto():
    # 10% de 100 = 10, então sobram 90
    assert aplica_cupom(100, "PROMO10") == 90.0


# --- 2. test_cupom_invalido -----------------------------------------------
# ANTES:
# def test_cupom_invalido():
#     try:
#         aplica_cupom(100, "XYZ")
#     except Exception:
#         pass
#
# PROBLEMA: não tem assert. Se der erro, o except engole; se não der erro,
#           passa do mesmo jeito. E "except Exception" aceita qualquer erro.
# PROVA: em src/descontos/cupom.py, trocar
#        raise CupomInvalido(f"Cupom inexistente: {codigo!r}") por return valor
#        -> o teste antigo continua passando.
# SOLUÇÃO: exigir a exceção específica com pytest.raises.
def test_cupom_inexistente_lanca_cupom_invalido():
    with pytest.raises(CupomInvalido):
        aplica_cupom(100, "XYZ")


# --- 3. test_frete --------------------------------------------------------
# ANTES:
# def test_frete():
#     assert calcula_frete(total=200, peso=3) is not None
#
# PROBLEMA: "is not None" aceita qualquer número (0, 7.5, 99, -1000...).
#           A regra do frete grátis a partir de R$ 150 não é verificada.
# PROVA: em src/frete.py, trocar return 0.0 por return 99.0
#        -> o teste antigo continua passando.
# SOLUÇÃO: testar o valor exato, dos dois lados da regra.
def test_frete_e_gratis_a_partir_de_150_reais():
    assert calcula_frete(total=200, peso=3) == 0.0


def test_frete_abaixo_de_150_cobra_2_e_50_por_kg():
    # 3 kg x R$ 2,50 = R$ 7,50
    assert calcula_frete(total=100, peso=3) == 7.5


# --- 4. test_total_carrinho -----------------------------------------------
# ANTES:
# def test_total_carrinho():
#     c = Carrinho()
#     c.adicionar("caneca", preco=30.0, quantidade=2)
#     assert c.total() == c.total()
#
# PROBLEMA: de novo compara o resultado com ele mesmo.
# PROVA: em src/carrinho.py, trocar item.preco * item.quantidade
#        por item.preco + item.quantidade (total vira 32)
#        -> o teste antigo continua passando.
# SOLUÇÃO: comparar com o total certo, calculado à mão.
def test_total_carrinho_e_preco_vezes_quantidade():
    c = Carrinho()
    c.adicionar("caneca", preco=30.0, quantidade=2)
    # 30 x 2 = 60
    assert c.total() == 60.0

