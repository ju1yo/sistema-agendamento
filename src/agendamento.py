#controla o ciclo de vida de uma consulta médica
class Agendamento:
    def __init__(self, paciente, medico, horario):
        self.paciente = paciente
        self.medico = medico
        self.horario = horario
        self.status = "Criado!"
    
    def confirmar(self):
        if not self.paciente.ativo:
            raise ValueError("Erro. Paciente está inativo.")#regra do paciente ativo
        if not self.medico.disponivel(self.horario):
            raise ValueError("Erro. Medico sem disponibilidade nesse horário.")#regra do medico disponivel
        self.medico.remover_horario(self.horario)
        self.status = "Confirmado!"
   
    def realizar(self):
        if self.status != "Confirmado!":
            raise ValueError("Erro. Agendamento não confirmado.")
        self.status = "Realizado!"

    def cancelar(self):
        if self.status != "Realizado":
            self.medico.adicionar_horario(self.horario)#hoario volta para agenda caso nao realizado
        self.status = "Cancelado!"