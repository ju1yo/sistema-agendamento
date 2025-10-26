class Medico:
    def __init__(self, nome, especialidade, agenda: list=None):
        self.nome = nome
        self.especialidade = especialidade
        self.agenda = agenda or []
#metodos
#trabalhar horario como lista
    def adicionar_horario(self, horario):
        if horario in self.agenda:
            raise ValueError("Erro. Horário não disponível.")#regra de horarios duplicados
        self.agenda.append(horario)

    def remover_horario(self, horario):
        if horario not in self.agenda:
            raise ValueError("Erro. Horário não existe.")#regra de horarios inexistentes
        self.agenda.remove(horario)#pop x remove??
    
    def disponivel(self, horario):
        return horario in self.agenda