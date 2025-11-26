import random
from models.frappe import Frappe
from models.personnage import Personnage


class PersonnageCustom(Personnage):
    """Personnage personnalise par l'utilisateur."""

    def __init__(
        self,
        nom: str,
        frappes: list[Frappe],
        vie: int = 100,
        pourcentage_de_crit: int = 10
    ) -> None:
        """Initialise un personnage personnalise."""
        super().__init__(
            nom=nom,
            frappes=frappes,
            vie=vie,
            pourcentage_de_crit=pourcentage_de_crit
        )

    def choisir_frappe(self) -> Frappe:
        """Choisit aleatoirement une frappe parmi celles disponibles."""
        return random.choice(self._frappes)


def demander_oui_non(question: str) -> bool:
    """Demande une question oui/non a l'utilisateur."""
    while True:
        reponse = input(f"{question} (o/n): ").strip().lower()
        if reponse in ("o", "oui", "y", "yes"):
            return True
        if reponse in ("n", "non", "no"):
            return False
        print("Reponse invalide. Veuillez repondre par 'o' ou 'n'.")


def demander_entier(question: str, minimum: int = 1, maximum: int | None = None) -> int:
    """Demande un entier a l'utilisateur."""
    while True:
        try:
            valeur = int(input(f"{question}: "))
            if valeur < minimum:
                print(f"La valeur doit etre au moins {minimum}.")
            elif maximum is not None and valeur > maximum:
                print(f"La valeur doit etre au maximum {maximum}.")
            else:
                return valeur
        except ValueError:
            print("Veuillez entrer un nombre entier valide.")


def demander_texte(question: str) -> str:
    """Demande un texte non vide a l'utilisateur."""
    while True:
        valeur = input(f"{question}: ").strip()
        if valeur:
            return valeur
        print("Ce champ ne peut pas etre vide.")


def creer_frappe() -> Frappe:
    """Demande les proprietes d'une frappe a l'utilisateur."""
    print("\n--- Nouvelle frappe ---")
    nom = demander_texte("Nom de la frappe")
    force = demander_entier("Force de la frappe (degats)", minimum=1)
    increment_exp = demander_entier("Increment d'experience", minimum=1)
    return Frappe(nom=nom, force=force, increment_experience=increment_exp)


def ajouter_frappes() -> list[Frappe]:
    """Demande a l'utilisateur d'ajouter des frappes une par une."""
    frappes: list[Frappe] = []
    print("\nVous devez ajouter au moins 2 frappes pour votre personnage.")

    while len(frappes) < 2:
        frappe = creer_frappe()
        frappes.append(frappe)
        print(f"Frappe '{frappe.nom}' ajoutee!")

    while demander_oui_non("\nVoulez-vous ajouter une nouvelle attaque?"):
        frappe = creer_frappe()
        frappes.append(frappe)
        print(f"Frappe '{frappe.nom}' ajoutee!")

    return frappes


def creer_personnage(numero: int) -> PersonnageCustom:
    """Cree un personnage personnalise en demandant les proprietes une par une."""
    print(f"\n{'='*50}")
    print(f"Creation du personnage {numero}")
    print("=" * 50)

    nom = demander_texte("Nom du personnage")
    vie = demander_entier("Points de vie", minimum=1)
    pourcentage_crit = demander_entier("Pourcentage de critique (0-100)", minimum=0, maximum=100)

    print("\n--- Definition des frappes ---")
    frappes = ajouter_frappes()

    personnage = PersonnageCustom(
        nom=nom,
        frappes=frappes,
        vie=vie,
        pourcentage_de_crit=pourcentage_crit
    )
    personnage.tour = f"joueur{numero}"
    print(f"\nPersonnage '{nom}' cree avec {len(frappes)} frappes!")
    return personnage


def demander_personnages_custom() -> tuple[Personnage, Personnage] | None:
    """Demande a l'utilisateur s'il veut definir ses propres personnages.

    Retourne None si l'utilisateur ne veut pas personnaliser,
    sinon retourne un tuple avec les deux personnages crees.
    """
    print("\n" + "=" * 50)
    print("CONFIGURATION DU COMBAT")
    print("=" * 50)

    if not demander_oui_non("Voulez-vous definir vos propres personnages?"):
        return None

    joueur1 = creer_personnage(1)
    joueur2 = creer_personnage(2)

    return joueur1, joueur2
