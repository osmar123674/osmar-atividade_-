from imc import *

resultado = calcular_imc(70,1.75)
def test_calculo():   
    assert resultado == 22.86

    com_resultado = str(resultado)
    com_resultado = len(com_resultado.split('.')[1]) if '.' in com_resultado else 0
    assert com_resultado <= 2

    resultado_2 = calcular_imc(70,0)
    assert resultado_2 == "Altura deve ser maior que zero."


def test_classe():
    classe_imc = classificar_imc(17.9)
    assert classe_imc == "Abaixo do peso"
    classe_imc = classificar_imc(22.0)
    assert classe_imc == "Peso normal"
    classe_imc = classificar_imc(27.3)
    assert classe_imc == "Sobrepeso"
    classe_imc = classificar_imc(33.0)
    assert classe_imc == "Obesidade grau I"
    classe_imc = classificar_imc(37.0)
    assert classe_imc == "Obesidade grau II"
    classe_imc = classificar_imc(45.0)
    assert classe_imc == "Obesidade grau III"