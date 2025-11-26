from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.personnage import Personnage
    from models.frappe import Frappe


class Couleur:
    """Codes ANSI pour les couleurs du terminal."""

    RESET: str = "\033[0m"
    ROUGE: str = "\033[91m"
    VERT: str = "\033[92m"
    JAUNE: str = "\033[93m"
    BLEU: str = "\033[94m"
    BLANC: str = "\033[97m"
    GRAS: str = "\033[1m"


class Display:
    """Gere l'affichage du combat dans le terminal."""

    SEPARATEUR: str = "\u2550" * 50
    EPEE: str = "\u2694\ufe0f"
    BOUCLIER: str = "\U0001f6e1\ufe0f"
    COEUR: str = "\u2764\ufe0f"
    COURONNE: str = "\U0001f451"
    CRANE: str = "\U0001f480"

    @staticmethod
    def afficher_titre() -> None:
        """Affiche le titre du combat."""
        print(f"\n{Couleur.GRAS}{Couleur.JAUNE}{Display.SEPARATEUR}{Couleur.RESET}")
        print(
            f"{Couleur.GRAS}{Couleur.BLANC}       {Display.EPEE} COMBAT EN TERRE DU MILIEU {Display.EPEE}{Couleur.RESET}"
        )
        print(f"{Couleur.GRAS}{Couleur.JAUNE}{Display.SEPARATEUR}{Couleur.RESET}\n")

    @staticmethod
    def afficher_presentation(joueur1: "Personnage", joueur2: "Personnage") -> None:
        """Affiche la presentation des deux combattants."""
        print(
            f"{Couleur.VERT}{Couleur.GRAS}{joueur1.nom}{Couleur.RESET}"
        )
        print(f"   {Display.COEUR} Vie: {joueur1.vie}")
        print(f"   Frappes disponibles:")
        for frappe in joueur1.frappes:
            print(f"      - {frappe.nom} (Force: {frappe.force})")
        print()
        print(
            f"{Couleur.ROUGE}{Couleur.GRAS}{joueur2.nom}{Couleur.RESET}"
        )
        print(f"   {Display.COEUR} Vie: {joueur2.vie}")
        print(f"   Frappes disponibles:")
        for frappe in joueur2.frappes:
            print(f"      - {frappe.nom} (Force: {frappe.force})")
        print(f"\n{Couleur.JAUNE}{Display.SEPARATEUR}{Couleur.RESET}\n")

    @staticmethod
    def afficher_tour(numero_tour: int) -> None:
        """Affiche le numero du tour."""
        print(
            f"{Couleur.GRAS}{Couleur.JAUNE}{'=' * 20} TOUR {numero_tour} {'=' * 20}{Couleur.RESET}"
        )

    @staticmethod
    def afficher_attaque(
        attaquant: "Personnage",
        cible: "Personnage",
        frappe: "Frappe",
        touche: bool,
        degats: int,
        est_critique: bool = False,
    ) -> None:
        """Affiche le resultat d'une attaque."""
        couleur = Couleur.BLANC if attaquant.tour == "joueur1" else Couleur.ROUGE

        print(
            f"\n{couleur}{attaquant.nom}{Couleur.RESET} utilise "
            f"{Couleur.JAUNE}{frappe.nom}{Couleur.RESET}"
        )

        if touche:
            if est_critique:
                print(
                    f"   {Couleur.ROUGE}{Display.EPEE} COUP CRITIQUE! {degats} degats infliges!{Couleur.RESET}"
                )
            else:
                print(
                    f"   {Couleur.ROUGE}{Display.EPEE} Touche! {degats} degats infliges!{Couleur.RESET}"
                )
        else:
            print(
                f"   {Couleur.VERT}{Display.BOUCLIER} {cible.nom} esquive l'attaque!{Couleur.RESET}"
            )

    @staticmethod
    def afficher_statut(personnage: "Personnage") -> None:
        """Affiche le statut d'un personnage apres une attaque."""
        couleur = Couleur.BLANC if personnage.tour == "joueur1" else Couleur.ROUGE
        vie_restante = personnage.vie_restante

        if vie_restante > 70:
            couleur_vie = Couleur.VERT
        elif vie_restante > 30:
            couleur_vie = Couleur.JAUNE
        else:
            couleur_vie = Couleur.ROUGE

        print(
            f"   {couleur}{personnage.nom}{Couleur.RESET}: "
            f"{Display.COEUR} Vie restante: {couleur_vie}{vie_restante}{Couleur.RESET} | "
            f"Experience: {Couleur.BLEU}{personnage.experience}{Couleur.RESET}"
        )

    @staticmethod
    def afficher_victoire(vainqueur: "Personnage", perdant: "Personnage") -> None:
        """Affiche le message de victoire."""
        print(f"\n{Couleur.JAUNE}{Display.SEPARATEUR}{Couleur.RESET}")
        print(
            f"\n{Couleur.GRAS}{Couleur.VERT}{Display.COURONNE} VICTOIRE! {Display.COURONNE}{Couleur.RESET}"
        )
        print(
            f"\n{Couleur.GRAS}{vainqueur.nom}{Couleur.RESET} "
            f"a vaincu {Display.CRANE} {perdant.nom}!"
        )
        print(f"\n   Experience finale: {vainqueur.experience}")
        print(f"   {Display.COEUR} Vie restante: {vainqueur.vie_restante}")
        print(f"\n{Couleur.JAUNE}{Display.SEPARATEUR}{Couleur.RESET}\n")
