from industria import *

def test_eficiencia():
    teste_efic = calcular_eficiencia(900,1000)
    assert teste_efic == 90.0
    teste_efic = calcular_eficiencia(855,1000)
    assert teste_efic == 85.5
    teste_efic = calcular_eficiencia(900,0)
    assert teste_efic == "Potência de entrada deve ser maior que zero."

def test_classes():
    classificacao = classificar_eficiencia(75.0)
    assert classificacao == "IE1 - Baixa eficiência"
    classificacao = classificar_eficiencia(85.0)
    assert classificacao == "IE2 - Eficiência média"
    classificacao = classificar_eficiencia(92.0)
    assert classificacao == "IE3 - Alta eficiência"

def test_integracao():
    teste_efic = calcular_eficiencia(880,1000)
    classificacao = classificar_eficiencia(teste_efic)
    assert teste_efic == 88
    assert classificacao == "IE2 - Eficiência média"