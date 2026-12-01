from dataclasses import dataclass


@dataclass(frozen=True)
class Stazione:
    id: int
    nome: str
    localita: str
    altitudine: int
    binari: int
    attiva: int

    def __str__(self):
        return f"[{self.id}] {self.nome} ({self.localita})"