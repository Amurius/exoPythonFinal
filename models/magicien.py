import random
from models.personnage import Personnage
from models.frappe import Frappe


class Magicien(Personnage):
    """Represente le Magicien Blanc, defenseur de la lumiere."""

    FRAPPES_DISPONIBLES: list[Frappe] = [
        Frappe(nom="Eclair de lumiere", force=30, increment_experience=2),
        Frappe(nom="Baton sacre", force=75, increment_experience=4),
        Frappe(nom="Flamme purificatrice", force=111, increment_experience=6),
    ]

    def __init__(self, nom: str = "Gandalf") -> None:
        """Initialise le Magicien Blanc avec ses frappes specifiques."""
        super().__init__(nom=nom, frappes=self.FRAPPES_DISPONIBLES)
        self.tour: str = "joueur1"

    def choisir_frappe(self) -> Frappe:
        """Choisit aleatoirement une frappe parmi celles disponibles."""
        return random.choice(self._frappes)
