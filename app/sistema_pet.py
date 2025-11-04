from typing import List, Optional
from domain.pet import Pet
from domain.cliente import Cliente
from domain.status import StatusPet
from infra.storage_txt import StorageTXT
from infra.validators import validar_pet, validar_dono

class SistemaPET:
    def __init__(self):
        self.storage = StorageTXT()
        self.pets: List[Pet] = self.storage.carregar_pets()
        self.donos: List[Cliente] = self.storage.carregar_donos()

    # --- DONOS ---
    def cadastrar_dono(self, nome: str, cpf: str, contato: str) -> Cliente:
        validar_dono(nome, cpf, contato)
        if any(d.cpf == cpf for d in self.donos):
            raise ValueError("Já existe um dono com este CPF.")
        dono = Cliente(nome, cpf, contato)
        self.donos.append(dono)
        self.storage.salvar_donos(self.donos)
        return dono

    def listar_donos(self) -> List[Cliente]:
        self.donos = self.storage.carregar_donos()
        return self.donos

    def _buscar_dono_por_nome(self, nome: str) -> Optional[Cliente]:
        for d in self.donos:
            if d.nome.lower() == nome.strip().lower():
                return d
        return None

    def editar_dono(self, nome_atual: str, novo_nome: str, novo_cpf: str, novo_contato: str):
        dono = self._buscar_dono_por_nome(nome_atual)
        if not dono:
            raise ValueError("Dono não encontrado.")
        if novo_cpf.strip() and novo_cpf.strip() != dono.cpf and any(d.cpf == novo_cpf.strip() for d in self.donos):
            raise ValueError("Já existe outro dono com este CPF.")
        nome_antigo = dono.nome
        dono.nome = (novo_nome or dono.nome).strip()
        dono.cpf = (novo_cpf or dono.cpf).strip()
        dono.contato = (novo_contato or dono.contato).strip()
        if dono.nome != nome_antigo:
            for p in self.pets:
                if p.dono.lower() == nome_antigo.lower():
                    p.dono = dono.nome
            self.storage.salvar_pets(self.pets)
        self.storage.salvar_donos(self.donos)

    def excluir_dono(self, nome: str):
        dono = self._buscar_dono_por_nome(nome)
        if not dono:
            raise ValueError("Dono não encontrado.")
        self.pets = [p for p in self.pets if p.dono.lower() != dono.nome.lower()]
        self.donos = [d for d in self.donos if d.nome.lower() != dono.nome.lower()]
        self.storage.salvar_pets(self.pets)
        self.storage.salvar_donos(self.donos)

    # --- PETS ---
    def adicionar_pet(self, nome: str, especie: str, idade: int, nome_dono: str):
        validar_pet(nome, especie, idade)
        dono = self._buscar_dono_por_nome(nome_dono) if nome_dono else None
        if nome_dono and not dono:
            raise ValueError("Dono não encontrado. Cadastre o dono primeiro.")
        novo = Pet(nome, especie, int(idade), StatusPet.AGUARDANDO, dono.nome if dono else "")
        self.pets.append(novo)
        self.storage.salvar_pets(self.pets)
        return novo

    def listar_pets(self) -> List[Pet]:
        self.pets = self.storage.carregar_pets()
        return self.pets

    def contar(self) -> int:
        return len(self.listar_pets())

    def atualizar_status(self, nome_pet: str, novo_status: str):
        achou = False
        for p in self.pets:
            if p.nome.lower() == nome_pet.strip().lower():
                p.status = novo_status
                achou = True
        if not achou:
            raise ValueError("Pet não encontrado.")
        self.storage.salvar_pets(self.pets)
