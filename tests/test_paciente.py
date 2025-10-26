import pytest
from src.paciente import Paciente

#instanciando um teste
def test_criar_paciente():
    p1 = Paciente("Julyo", "70406586233")
    assert p1.nome == "Julyo"
    assert p1.cpf == "70406586233"
    assert p1.ativo is True

#instanciando um cpf invalido
def test_cpf_paciente():
    with pytest.raises(ValueError):
        Paciente("Elika", "012")
