from abc import ABC, abstractmethod
from typing import TYPE_CHECKING
import random

if TYPE_CHECKING:
    from models.frappe import Frappe


class Personnage(ABC):
    """Classe abstraite representant un personnage du combat."""

    def __init__(
        self,
        nom: str,
        frappes: list["Frappe"],
        vie: int = 999,
        pourcentage_de_crit: int = 25,
    ) -> None:
        """Initialise un personnage avec son nom et ses frappes disponibles."""
        self._nom: str = nom
        self._vie: int = vie
        self._frappes: list["Frappe"] = frappes
        self._experience: int = 0
        self._degats: int = 0
        self._pourcentage_de_crit: int = pourcentage_de_crit

    @property
    def nom(self) -> str:
        """Retourne le nom du personnage."""
        return self._nom

    @nom.setter
    def nom(self, valeur: str) -> None:
        """Definit le nom du personnage."""
        if not isinstance(valeur, str) or len(valeur) == 0:
            raise ValueError("Le nom doit etre une chaine non vide")
        self._nom = valeur

    @property
    def vie(self) -> int:
        """Retourne les points de vie du personnage."""
        return self._vie

    @vie.setter
    def vie(self, valeur: int) -> None:
        """Definit les points de vie du personnage."""
        if not isinstance(valeur, int) or valeur < 0:
            raise ValueError("La vie doit etre un entier positif ou nul")
        self._vie = valeur

    @property
    def frappes(self) -> list["Frappe"]:
        """Retourne la liste des frappes disponibles."""
        return self._frappes.copy()

    @frappes.setter
    def frappes(self, valeur: list["Frappe"]) -> None:
        """Definit la liste des frappes disponibles."""
        if not isinstance(valeur, list) or len(valeur) < 2:
            raise ValueError("Il faut au moins 2 frappes")
        self._frappes = valeur

    @property
    def experience(self) -> int:
        """Retourne l'experience du personnage."""
        return self._experience

    @experience.setter
    def experience(self, valeur: int) -> None:
        """Definit l'experience du personnage."""
        if not isinstance(valeur, int) or valeur < 0:
            raise ValueError("L'experience doit etre un entier positif ou nul")
        self._experience = valeur

    @property
    def degats(self) -> int:
        """Retourne les degats subis par le personnage."""
        return self._degats

    @degats.setter
    def degats(self, valeur: int) -> None:
        """Definit les degats subis par le personnage."""
        if not isinstance(valeur, int) or valeur < 0:
            raise ValueError("Les degats doivent etre un entier positif ou nul")
        self._degats = valeur

    @property
    def pourcentage_de_crit(self) -> int:
        """Retourne le pourcentage de chance de coup critique."""
        return self._pourcentage_de_crit

    @pourcentage_de_crit.setter
    def pourcentage_de_crit(self, valeur: int) -> None:
        """Definit le pourcentage de chance de coup critique."""
        if not isinstance(valeur, int) or valeur < 0 or valeur > 100:
            raise ValueError("Le pourcentage de crit doit etre entre 0 et 100")
        self._pourcentage_de_crit = valeur

    @property
    def vie_restante(self) -> int:
        """Retourne la vie restante apres soustraction des degats."""
        return max(0, self._vie - self._degats)

    @property
    def est_vaincu(self) -> bool:
        """Retourne True si le personnage est vaincu."""
        return self._degats >= self._vie

    def frappe(
        self, cible: "Personnage", type_frappe: "Frappe"
    ) -> tuple[bool, int, bool]:
        """Effectue une frappe sur la cible avec le type de frappe specifie.

        Retourne (touche, degats, est_critique).
        """
        if type_frappe not in self._frappes:
            raise ValueError("Ce type de frappe n'est pas disponible")

        esquive = cible.esquive()
        if esquive:
            return False, 0, False

        est_critique = random.random() < (self._pourcentage_de_crit / 100)
        degats_infliges = cible.recoit_degat(self, type_frappe, est_critique)
        self._experience += type_frappe.increment_experience
        return True, degats_infliges, est_critique

    def esquive(self) -> bool:
        """Tente une esquive avec 20% de chance de reussite."""
        return random.random() < 0.05

    def recoit_degat(
        self,
        adversaire: "Personnage",
        type_frappe: "Frappe",
        est_critique: bool = False,
    ) -> int:
        """Recoit des degats de l'adversaire selon la frappe utilisee."""
        degats_recus = type_frappe.force
        if est_critique:
            degats_recus *= 2
        self._degats += degats_recus
        return degats_recus

    @abstractmethod
    def choisir_frappe(self) -> "Frappe":
        """Choisit aleatoirement une frappe parmi celles disponibles."""
        pass
