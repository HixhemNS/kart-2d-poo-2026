import pygame

from constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, TILE_SIZE,
    COLOR_BG, COLOR_TEXT, COLOR_ACCENT, COLOR_PANEL, COLOR_PANEL_BORDER,
    GameState, MENU_OPTIONS, PAUSE_OPTIONS, CIRCUIT_NAMES, CAR_NAMES, NUMBER_OF_PLAYERS,
)
from model.game_model import GameModel

CX = WINDOW_WIDTH // 2  # Abscisse du centre de la fenêtre


class GameView:
    """Vue (V) : dessine l'état du modèle. Elle ne modifie jamais le modèle."""

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.font = pygame.font.SysFont("Arial", 24)
        self.title_font = pygame.font.SysFont("Arial", 40)

    def draw(self, model: GameModel) -> None:
        """Dessine une frame complète selon l'état courant."""
        self.screen.fill(COLOR_BG)
        state = model.state
        if state == GameState.MENU:
            self.draw_menu(model)
        elif state == GameState.CHOIX_CIRCUIT:
            self.draw_circuit_choice(model)
        elif state == GameState.CHOIX_VOITURES:
            self.draw_car_choice(model)
        elif state == GameState.RACING:
            self._draw_racing(model)
        elif state == GameState.PAUSE:
            self._draw_racing(model)
            self.draw_pause(model)
        elif state == GameState.FIN_COURSE:
            self._draw_racing(model)
            self.draw_end(model)
        pygame.display.flip()

    # --- Éléments de base ---

    def _draw_title(self, text: str, y: int) -> None:
        surf = self.title_font.render(text, True, COLOR_ACCENT)
        self.screen.blit(surf, surf.get_rect(center=(CX, y)))

    def _draw_line(self, text: str, y: int) -> None:
        surf = self.font.render(text, True, COLOR_TEXT)
        self.screen.blit(surf, surf.get_rect(center=(CX, y)))

    def _draw_button(self, label: str, y: int, selected: bool) -> None:
        """Dessine un bouton. Le texte est jaune quand selected vaut True."""
        rect = pygame.Rect(CX - 140, y - 25, 280, 50)
        pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8)
        pygame.draw.rect(self.screen, COLOR_PANEL_BORDER, rect, 2, border_radius=8)
        color = COLOR_ACCENT if selected else COLOR_TEXT
        text_surf = self.font.render(label, True, color)
        self.screen.blit(text_surf, text_surf.get_rect(center=rect.center))

    # --- États de menu ---

    def draw_menu(self, model: GameModel) -> None:
        self._draw_title("Jeu de course 2D", 160)
        for i, label in enumerate(MENU_OPTIONS):
            self._draw_button(label, 320 + i * 80, selected=(i == model.menu_index))

    def draw_circuit_choice(self, model: GameModel) -> None:
        self._draw_title("Choix du circuit", 160)
        for i, name in enumerate(CIRCUIT_NAMES):
            label = name + ("  (validé)" if i == model.selected_circuit else "")
            self._draw_button(label, 320 + i * 80, selected=(i == model.circuit_index))
        self._draw_line("↑ / ↓ : changer     Entrée : valider     Échap : annuler", 600)

    def draw_car_choice(self, model: GameModel) -> None:
        self._draw_title("Choix des voitures", 160)
        for player in range(NUMBER_OF_PLAYERS):
            label = f"J{player + 1} : {CAR_NAMES[model.car_choice[player]]}"
            self._draw_button(label, 320 + player * 120, selected=(player == model.player_cursor))
        self._draw_line("↑ / ↓ : joueur     Q / D (J1) et ← / → (J2) : voiture", 540)
        self._draw_line("Entrée : valider     Échap : annuler", 580)

    # --- États de course ---

    def _draw_racing(self, model: GameModel) -> None:
        """Dessine le circuit, puis les deux voitures par-dessus."""
        for row_idx, row in enumerate(model.circuit.grid):
            for col_idx, tile in enumerate(row):
                sprite = tile.get_sprite(TILE_SIZE)
                self.screen.blit(sprite, (col_idx * TILE_SIZE, row_idx * TILE_SIZE))
        surf1, rect1 = model.car1.get_rotated_sprite()
        self.screen.blit(surf1, rect1)
        surf2, rect2 = model.car2.get_rotated_sprite()
        self.screen.blit(surf2, rect2)

    def _draw_overlay(self) -> None:
        """Assombrit l'écran pour afficher un menu par-dessus la course."""
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 160))
        self.screen.blit(overlay, (0, 0))

    def draw_pause(self, model: GameModel) -> None:
        self._draw_overlay()
        self._draw_title("Pause", 260)
        for i, label in enumerate(PAUSE_OPTIONS):
            self._draw_button(label, 380 + i * 80, selected=(i == model.pause_index))

    def draw_end(self, model: GameModel) -> None:
        self._draw_overlay()
        self._draw_title("Course terminée", 300)
        self._draw_line("Entrée : menu principal     R : rejouer le circuit", 400)
