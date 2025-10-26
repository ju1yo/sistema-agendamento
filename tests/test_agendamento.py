import pytest
from src.paciente import Paciente
from src.medico import Medico
from src.agendamento import Agendamento

#regra do status confirmado
def test_confirmar_agendamento():
    p1 = Paciente("Julyo", "70406586233")
    m1 = Medico("Dr. Julyo Oliveira", "Neurocirurgião")
    m1.adicionar_horario("| 2025/10/25 | 20h15m |")
    a1 = Agendamento(p1, m1, "| 2025/10/25 | 20h15m |")

    a1.confirmar()
    assert a1.status == "Confirmado!"
    assert "| 2025/10/25 | 20h15m |" not in m1.agenda

#regra do paciente inativo
def test_confirmar_paciente_inativo():
    p1 = Paciente("Julyo", "70406586233", ativo=False)
    m1 = Medico("Dr. Julyo Oliveira", "Neurocirurgião")
    m1.adicionar_horario("| 2025/10/25 | 20h15m |")
    a1 = Agendamento(p1, m1, "| 2025/10/25 | 20h15m |")

    with pytest.raises(ValueError):
        a1.confirmar()