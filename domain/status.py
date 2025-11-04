from enum import Enum

class StatusPet(str, Enum):
    AGUARDANDO = "Aguardando atendimento"
    EM_CONSULTA = "Em consulta"
    ATENDIDO = "Atendido"
