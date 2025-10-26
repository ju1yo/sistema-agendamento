class Paciente:
    def __init__(self, nome, cpf, ativo: bool = True):
        if len(cpf) != 11:
            raise ValueError("Erro. O CPF é inválido.")

        self.nome = nome
        self.cpf = cpf
        self.ativo = ativo
