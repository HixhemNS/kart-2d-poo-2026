"""Vue du jeu : affichage des menus, de la course et des écrans de fin."""

import pygame

from constants import (
    CAR_HEIGHT,
    CAR_NAMES,
    CAR_WIDTH,
    CIRCUIT_NAMES,
    COLOR_ACCENT,
    COLOR_BG,
    COLOR_PANEL,
    COLOR_PANEL_BORDER,
    COLOR_TEXT,
    MENU_OPTIONS,
    NUMBER_OF_PLAYERS,
    PAUSE_OPTIONS,
    TILE_SIZE,
    TOTAL_LAPS,
    WINDOW_HEIGHT,
    WINDOW_WIDTH,
    GameState,
)
from model.game_model import GameModel


class GameView:
    """Vue du jeu (le « V » du MVC).

    Dessine à l'écran l'état actuel du modèle, sans jamais le modifier.

    Attributes:
        screen: Surface de la fenêtre sur laquelle tout est dessiné.
        font: Police principale, utilisée pour les titres et les boutons.
        small_font: Petite police, utilisée pour les aides et le HUD.
    """

    def __init__(self, screen: pygame.Surface) -> None:
        """Initialise la vue et charge les polices.

        pygame.init() doit avoir été appelé avant, pour que les polices
        puissent être chargées.

        Args:
            screen: Surface de la fenêtre créée par le contrôleur.
        """
        self.screen = screen
        self.font = pygame.font.SysFont("Arial", 24)
        self.small_font = pygame.font.SysFont("Arial", 18)

    def draw(self, model: GameModel) -> None:
        """Dessine une frame complète selon l'état du jeu.

        En pause et en fin de course, la course est dessinée en
        arrière-plan, puis le menu correspondant par-dessus.

        Args:
            model: Modèle du jeu à afficher.
        """
        self.screen.fill(COLOR_BG)
        if model.state == GameState.MENU:
            self.draw_menu(model)
        elif model.state == GameState.CHOIX_CIRCUIT:
            self._draw_circuit_choice(model)
        elif model.state == GameState.CHOIX_VOITURES:
            self._draw_car_choice(model)
        elif model.state == GameState.RACING:
            self._draw_racing(model)
        elif model.state == GameState.PAUSE:
            self._draw_racing(model)
            self._draw_pause(model)
        elif model.state == GameState.FIN_COURSE:
            self._draw_racing(model)
            self._draw_end(model)
        pygame.display.flip()

    # --- Outils de dessin communs ---

    def _draw_title(self, text: str, y: int) -> None:
        """Dessine un titre centré horizontalement, dans la couleur d'accent.

        Args:
            text: Texte du titre.
            y: Position verticale du centre du titre, en pixels.
        """
        title_surf = self.font.render(text, True, COLOR_ACCENT)
        self.screen.blit(
            title_surf, title_surf.get_rect(center=(WINDOW_WIDTH // 2, y))
        )

    def _draw_button(self, label: str, y: int, selected: bool) -> None:
        """Dessine un bouton centré horizontalement.

        Un bouton sélectionné a une bordure et un texte dans la couleur
        d'accent.

        Args:
            label: Texte affiché dans le bouton.
            y: Position verticale du centre du bouton, en pixels.
            selected: True si le bouton est l'option sélectionnée.
        """
        rect = pygame.Rect(0, 0, 360, 50)
        rect.center = (WINDOW_WIDTH // 2, y)
        pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8)

        border_color = COLOR_ACCENT if selected else COLOR_PANEL_BORDER
        pygame.draw.rect(self.screen, border_color, rect, 2, border_radius=8)

        text_color = COLOR_ACCENT if selected else COLOR_TEXT
        text_surf = self.font.render(label, True, text_color)
        self.screen.blit(text_surf, text_surf.get_rect(center=rect.center))

    def _draw_hint(self, text: str) -> None:
        """Dessine une ligne d'aide sur les touches, en bas de l'écran.

        Args:
            text: Texte d'aide à afficher.
        """
        hint_surf = self.small_font.render(text, True, COLOR_TEXT)
        self.screen.blit(
            hint_surf,
            hint_surf.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT - 40)),
        )

    def _draw_overlay(self) -> None:
        """Assombrit tout l'écran avec un calque noir semi-transparent."""
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 160))
        self.screen.blit(overlay, (0, 0))

    # --- Écrans ---

    def draw_menu(self, model: GameModel) -> None:
        """Dessine le menu principal : titre, boutons et aide des touches.

        Args:
            model: Modèle du jeu, qui indique l'option sélectionnée.
        """
        self._draw_title("Jeu de course 2D", 160)
        for i, label in enumerate(MENU_OPTIONS):
            self._draw_button(label, 320 + i * 80, i == model.menu_index)
        self._draw_hint(
            "Haut / Bas : choisir    Entrée : valider    Échap : quitter"
        )

    def _draw_circuit_choice(self, model: GameModel) -> None:
        """Dessine la liste des circuits.

        Le circuit déjà validé est marqué « (actuel) ».

        Args:
            model: Modèle du jeu, qui indique le circuit surligné et validé.
        """
        self._draw_title("Choisir le circuit", 140)
        for i, name in enumerate(CIRCUIT_NAMES):
            label = name + ("  (actuel)" if i == model.selected_circuit else "")
            self._draw_button(label, 240 + i * 70, i == model.circuit_index)
        self._draw_hint(
            "Haut / Bas : choisir    Entrée : valider    Échap : annuler"
        )

    def _draw_car_choice(self, model: GameModel) -> None:
        """Dessine l'écran de choix des voitures des deux joueurs.

        Chaque joueur a un bouton avec le nom de sa voiture et un aperçu
        agrandi de celle-ci à droite.

        Args:
            model: Modèle du jeu, qui indique la voiture de chaque joueur.
        """
        self._draw_title("Choisir les voitures", 160)

        for i in range(NUMBER_OF_PLAYERS):
            car_name = CAR_NAMES[model.car_choice[i]]
            y_pos = 320 + i * 110

            label = f"Joueur {i + 1} :  < {car_name} >"
            self._draw_button(label, y_pos, True)

            # Aperçu de la voiture, agrandi deux fois
            preview_img = pygame.image.load(f"{car_name}.png").convert_alpha()
            preview_img = pygame.transform.smoothscale(
                preview_img, (CAR_WIDTH * 2, CAR_HEIGHT * 2)
            )
            img_rect = preview_img.get_rect(
                center=(self.screen.get_width() // 2 + 250, y_pos)
            )
            self.screen.blit(preview_img, img_rect)

        self._draw_hint(
            "J1 : Q / D  -  J2 : Gauche / Droite  -  "
            "Entrée : valider -  Échap : annuler"
        )

    def _draw_hud(self, model: GameModel) -> None:
        """Dessine en haut de l'écran les informations de chaque joueur.

        Chaque panneau affiche la voiture, le nombre de tours et le nombre
        de points de passage franchis.

        Args:
            model: Modèle du jeu en cours de course.
        """
        total_cp = model.circuit.total_checkpoints

        # Chaque élément contient la position x du panneau et son texte
        infos = [
            (
                16,
                f"J1 ({CAR_NAMES[model.car_choice[0]]}) | "
                f"Tours : {model.car1.laps}/{TOTAL_LAPS} | "
                f"Points : {len(model.car1.visited_checkpoints)}/{total_cp}",
            ),
            (
                WINDOW_WIDTH - 366,
                f"J2 ({CAR_NAMES[model.car_choice[1]]}) | "
                f"Tours : {model.car2.laps}/{TOTAL_LAPS} | "
                f"Points : {len(model.car2.visited_checkpoints)}/{total_cp}",
            ),
        ]

        for x, texte in infos:
            panel = pygame.Rect(x, 12, 350, 38)
            pygame.draw.rect(self.screen, COLOR_PANEL, panel, border_radius=6)
            pygame.draw.rect(
                self.screen, COLOR_PANEL_BORDER, panel, 2, border_radius=6
            )
            text_surf = self.small_font.render(texte, True, COLOR_TEXT)
            self.screen.blit(text_surf, text_surf.get_rect(center=panel.center))

    def _draw_racing(self, model: GameModel) -> None:
        """Dessine l'écran de course : le circuit, les voitures puis le HUD.

        L'ordre compte : ce qui est dessiné en dernier apparaît au-dessus.

        Args:
            model: Modèle du jeu en cours de course.
        """
        for row_idx, row in enumerate(model.circuit.grid):
            for col_idx, tile in enumerate(row):
                sprite = tile.get_sprite(TILE_SIZE)
                self.screen.blit(
                    sprite, (col_idx * TILE_SIZE, row_idx * TILE_SIZE)
                )

        surf1, rect1 = model.car1.get_rotated_sprite()
        self.screen.blit(surf1, rect1)
        surf2, rect2 = model.car2.get_rotated_sprite()
        self.screen.blit(surf2, rect2)

        self._draw_hud(model)

    def _draw_pause(self, model: GameModel) -> None:
        """Dessine le menu pause par-dessus la course assombrie.

        Args:
            model: Modèle du jeu, qui indique l'option sélectionnée.
        """
        self._draw_overlay()
        self._draw_title("PAUSE", 240)
        for i, label in enumerate(PAUSE_OPTIONS):
            self._draw_button(label, 340 + i * 80, i == model.pause_index)
        self._draw_hint(
            "Haut / Bas : choisir    Entrée : valider    Échap : reprendre"
        )

    def _draw_end(self, model: GameModel) -> None:
        """Dessine l'écran de fin par-dessus la course assombrie.

        Affiche le vainqueur et le nombre de tours de chaque joueur.

        Args:
            model: Modèle du jeu à la fin de la course.
        """
        self._draw_overlay()
        self._draw_title("COURSE TERMINÉE", 260)

        if model.winner is not None:
            gagnant_surf = self.font.render(
                f"Vainqueur : Joueur {model.winner}", True, COLOR_ACCENT
            )
            self.screen.blit(
                gagnant_surf,
                gagnant_surf.get_rect(center=(WINDOW_WIDTH // 2, 320)),
            )

        score_text = (
            f"J1 : {model.car1.laps}/{TOTAL_LAPS} tours   |   "
            f"J2 : {model.car2.laps}/{TOTAL_LAPS} tours"
        )
        score_surf = self.small_font.render(score_text, True, COLOR_TEXT)
        self.screen.blit(
            score_surf, score_surf.get_rect(center=(WINDOW_WIDTH // 2, 390))
        )
        self._draw_hint("Entrée : menu principal    R : rejouer")