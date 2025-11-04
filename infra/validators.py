def validar_pet(nome: str, especie: str, idade: int):
    if not nome or not especie:
        raise ValueError("Nome e espécie são obrigatórios.")
    try:
        idade = int(idade)
    except ValueError:
        raise ValueError("Idade deve ser numérica.")
    if idade < 0:
        raise ValueError("Idade não pode ser negativa.")

def validar_dono(nome: str, cpf: str, contato: str):
    if not nome or not cpf or not contato:
        raise ValueError("Nome, CPF e contato são obrigatórios.")
    if len("".join(c for c in cpf if c.isdigit())) < 11:
        raise ValueError("CPF deve ter ao menos 11 dígitos numéricos.")
