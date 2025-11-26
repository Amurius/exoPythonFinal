import random
from models.personnage import Personnage
from models.frappe import Frappe


class Sauron(Personnage):
    """Represente l'unique Sauron qui les gouvernera tous"""

    FRAPPES_DISPONIBLES: list[Frappe] = [
        Frappe(nom="Souffle glacial", force=20, increment_experience=2),
        Frappe(nom="Lame maudite", force=30, increment_experience=4),
        Frappe(nom="Terreur des ombres", force=175, increment_experience=6),
    ]

    def __init__(self, nom: str = "Sauron") -> None:
        """Initialise Sauron avec ses frappes specifiques."""
        super().__init__(nom=nom, frappes=self.FRAPPES_DISPONIBLES)
        self.tour: str = "joueur2"

    def choisir_frappe(self) -> Frappe:
        """Choisit aleatoirement une frappe parmi celles disponibles."""
        return random.choice(self._frappes)
