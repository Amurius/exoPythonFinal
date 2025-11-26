from dataclasses import dataclass


@dataclass(frozen=True)
class Frappe:
    """Represente un type de frappe avec sa force et son increment d'experience."""

    nom: str
    force: int
    increment_experience: int
