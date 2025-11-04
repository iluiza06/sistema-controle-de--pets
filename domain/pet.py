from .status import StatusPet

class Pet:
    def __init__(self, nome: str, especie: str, idade: int, status: str = StatusPet.AGUARDANDO, dono: str = ""):
        self.nome = nome.strip()
        self.especie = especie.strip()
        self.idade = int(idade)
        self.status = status
        self.dono = dono.strip()

    def to_line(self) -> str:
        return f"{self.nome}|{self.especie}|{self.idade}|{self.status}|{self.dono}"

    @staticmethod
    def from_line(line: str) -> "Pet":
        partes = line.strip().split("|")
        if len(partes) == 5:
            nome, especie, idade, status, dono = partes
        else:
            nome, especie, idade, status = partes
            dono = ""
        return Pet(nome, especie, int(idade), status, dono)
