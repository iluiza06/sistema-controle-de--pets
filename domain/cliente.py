class Cliente:
    def __init__(self, nome: str, cpf: str, contato: str):
        self.nome = nome.strip()
        self.cpf = cpf.strip()
        self.contato = contato.strip()

    def to_line(self) -> str:
        return f"{self.nome}|{self.cpf}|{self.contato}"

    @staticmethod
    def from_line(line: str) -> "Cliente":
        nome, cpf, contato = line.strip().split("|")
        return Cliente(nome, cpf, contato)
