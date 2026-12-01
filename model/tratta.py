from dataclasses import dataclass
from datetime import timedelta


@dataclass(frozen=True)
class Tratta:
    id: int
    id_stazione1: int
    id_stazione2: int
    distanza: float
    tipo: str
    durata: timedelta
    anno: int
