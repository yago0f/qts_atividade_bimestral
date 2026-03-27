def test_validar_quantidade_zero():
    assert validar_pedido("Suco", 0, 5) == "Pedido inválido"


def test_validar_valor_zero():
    assert validar_pedido("Refrigerante", 2, 0) == "Pedido inválido"


def test_falha_proposital():
    assert calcular_total(2, 5) == 10
    