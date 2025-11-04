from pathlib import Path
from typing import List
from domain.pet import Pet
from domain.cliente import Cliente

class StorageTXT:
    def __init__(self, pets_arquivo: str = "data/pets.txt", donos_arquivo: str = "data/donos.txt"):
        self.pets_path = Path(pets_arquivo)
        self.donos_path = Path(donos_arquivo)
        self.pets_path.parent.mkdir(parents=True, exist_ok=True)
        self.donos_path.parent.mkdir(parents=True, exist_ok=True)
        if not self.pets_path.exists():
            self.pets_path.write_text("", encoding="utf-8")
        if not self.donos_path.exists():
            self.donos_path.write_text("", encoding="utf-8")

    # PETS
    def salvar_pets(self, pets: List[Pet]):
        linhas = [p.to_line() for p in pets]
        self.pets_path.write_text("\n".join(linhas), encoding="utf-8")

    def carregar_pets(self) -> List[Pet]:
        conteudo = self.pets_path.read_text(encoding="utf-8").strip()
        if not conteudo:
            return []
        return [Pet.from_line(l) for l in conteudo.splitlines() if l.strip()]

    # DONOS
    def salvar_donos(self, donos: List[Cliente]):
        linhas = [d.to_line() for d in donos]
        self.donos_path.write_text("\n".join(linhas), encoding="utf-8")

    def carregar_donos(self) -> List[Cliente]:
        conteudo = self.donos_path.read_text(encoding="utf-8").strip()
        if not conteudo:
            return []
        return [Cliente.from_line(l) for l in conteudo.splitlines() if l.strip()]
