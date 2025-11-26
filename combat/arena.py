import time
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.personnage import Personnage

from utils.display import Display


class Arena:
    """Gere le deroulement du combat entre deux personnages."""

    DELAI_TOUR: float = 3

    def __init__(self, joueur1: "Personnage", joueur2: "Personnage") -> None:
        """Initialise l'arene avec les deux combattants."""
        self._joueur1: "Personnage" = joueur1
        self._joueur2: "Personnage" = joueur2
        self._tour_actuel: int = 0

    def _effectuer_attaque(
        self, attaquant: "Personnage", defenseur: "Personnage"
    ) -> None:
        """Effectue une attaque d'un personnage sur l'autre."""
        frappe = attaquant.choisir_frappe()
        touche, degats, est_critique = attaquant.frappe(defenseur, frappe)
        Display.afficher_attaque(
            attaquant, defenseur, frappe, touche, degats, est_critique
        )
        Display.afficher_statut(defenseur)

    def _tour_de_combat(self) -> bool:
        """Execute un tour de combat complet. Retourne True si le combat continue."""
        self._tour_actuel += 1
        Display.afficher_tour(self._tour_actuel)

        self._effectuer_attaque(self._joueur1, self._joueur2)
        time.sleep(self.DELAI_TOUR)

        if self._joueur2.est_vaincu:
            return False

        self._effectuer_attaque(self._joueur2, self._joueur1)
        time.sleep(self.DELAI_TOUR)

        if self._joueur1.est_vaincu:
            return False

        print()
        return True

    def _determiner_vainqueur(self) -> tuple["Personnage", "Personnage"]:
        """Determine le vainqueur et le perdant du combat. Le premier etant le vainqueur et le deuxieme le perdant."""
        if self._joueur1.est_vaincu:
            return self._joueur2, self._joueur1
        return self._joueur1, self._joueur2

    def lancer_combat(self) -> None:
        """Lance le combat jusqu'a ce qu'un personnage soit vaincu."""
        Display.afficher_titre()
        Display.afficher_presentation(self._joueur1, self._joueur2)

        time.sleep(3)

        while self._tour_de_combat():
            pass

        vainqueur, perdant = self._determiner_vainqueur()
        Display.afficher_victoire(vainqueur, perdant)
