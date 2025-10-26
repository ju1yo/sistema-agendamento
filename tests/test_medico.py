import pytest
from src.medico import Medico

#instanciando um horario
def test_adicionar_horario():
    m1 = Medico("Dr. Julyo Oliveira", "Neurocirurgião")
    m1.adicionar_horario("| 2025/10/25 | 20h15m |")
    assert "| 2025/10/25 | 20h15m |" in m1.agenda

#regra do horario duplicado
def test_horario_duplicado():
    m1 = Medico("Dr. Julyo Oliveira", "Neurocirugião")
    m1.adicionar_horario("| 2025/10/25 | 20h15m |")
    with pytest.raises(ValueError):
        m1.adicionar_horario("| 2025/10/25 | 20h15m |")