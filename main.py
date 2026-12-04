"""Point d'entrée du jeu de course 2D."""

import pygame

from controller.game_controller import GameController


def main() -> None:
    """Initialise pygame, ouvre la fenêtre et lance la boucle de jeu."""
    pygame.init()
    pygame.display.set_caption("Projet Python - Jeu de course 2D")

    controller = GameController()
    controller.run()

    pygame.quit()


if __name__ == "__main__":
    main()