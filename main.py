from models.magicien import Magicien
from models.sauron import Sauron
from combat.arena import Arena
from utils.character_builder import demander_personnages_custom


def main() -> None:
    """Point d'entree du programme de simulation de combat."""
    personnages_custom = demander_personnages_custom()

    if personnages_custom is not None:
        joueur1, joueur2 = personnages_custom
    else:
        joueur1 = Magicien()
        joueur2 = Sauron()

    arene = Arena(joueur1, joueur2)
    arene.lancer_combat()


if __name__ == "__main__":
    main()
