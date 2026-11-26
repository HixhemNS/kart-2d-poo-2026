import pygame

# Touches de conduite, lues en continu pendant RACING.
# Chaque touche correspond à une action de conduite.
DRIVING_KEYS = {
    pygame.K_z: "accelerate_1",
    pygame.K_w: "accelerate_1",
    pygame.K_s: "brake_1",
    pygame.K_q: "turn_left_1",
    pygame.K_a: "turn_left_1",
    pygame.K_d: "turn_right_1",
    pygame.K_UP: "accelerate_2",
    pygame.K_DOWN: "brake_2",
    pygame.K_LEFT: "turn_left_2",
    pygame.K_RIGHT: "turn_right_2",
}


class InputHandler:
    """Lit les touches de conduite enfoncées à cette frame."""

    def get_inputs(self) -> dict:
        """Renvoie un dictionnaire {action: True/False} pour la frame courante."""
        keys = pygame.key.get_pressed()  # keys[touche] vaut True si la touche est enfoncée
        p = {action: False for action in set(DRIVING_KEYS.values())}
        for key, action in DRIVING_KEYS.items():
            if keys[key]:
                p[action] = True
        return p
