"""Lecture continue du clavier pour piloter les deux voitures."""

import pygame


# Association entre chaque touche et l'action de conduite correspondante
MAPPING = {
    # Joueur 2 : flèches
    pygame.K_UP: "accelerate_2",
    pygame.K_DOWN: "brake_2",
    pygame.K_LEFT: "turn_left_2",
    pygame.K_RIGHT: "turn_right_2",
    # Joueur 1 : ZQSD (AZERTY) ou WASD (QWERTY)
    pygame.K_z: "accelerate_1",
    pygame.K_w: "accelerate_1",
    pygame.K_s: "brake_1",
    pygame.K_q: "turn_left_1",
    pygame.K_a: "turn_left_1",
    pygame.K_d: "turn_right_1",
}


class InputHandler:
    """Traduit l'état du clavier en actions de conduite.

    Contrairement aux événements KEYDOWN, qui ne se produisent qu'une fois
    par appui, cette classe lit les touches maintenues enfoncées à chaque
    frame, ce qui permet d'accélérer ou de tourner en continu.

    Attributes:
        mapping: Dictionnaire qui associe chaque touche à une action.
    """

    def __init__(self) -> None:
        """Initialise le gestionnaire avec l'association des touches par défaut."""
        self.mapping = MAPPING

    def get_inputs(self) -> dict[str, bool]:
        """Indique quelles actions de conduite sont demandées à cette frame.

        Une action est active si au moins une des touches qui lui sont
        associées est enfoncée.

        Returns:
            Un dictionnaire {action: bool}, par exemple
            {"accelerate_1": True, "brake_1": False, ...}.
        """
        keys = pygame.key.get_pressed()
        actions = {action: False for action in self.mapping.values()}

        for key, action in self.mapping.items():
            if keys[key]:
                actions[action] = True

        return actions