import pygame  # Bibliothèque graphique : dessin, polices, affichage de la fenêtre
from constants import (  # Importe les constantes utiles pour l'affichage
    WINDOW_WIDTH, WINDOW_HEIGHT, TILE_SIZE,  # Taille de la fenêtre (1024x768) et taille d'une case (64 px)
    CAR_WIDTH, CAR_HEIGHT,
    COLOR_BG, COLOR_TEXT, COLOR_ACCENT, COLOR_PANEL, COLOR_PANEL_BORDER,  # Couleurs de l'interface (fond, texte, jaune d'accent, boutons, bordures)
    GameState,  # États du jeu, pour savoir quel écran dessiner
    MENU_OPTIONS, PAUSE_OPTIONS,  # Textes des options du menu principal et du menu pause
    CIRCUIT_NAMES, CAR_NAMES, NUMBER_OF_PLAYERS,  # Noms des circuits, noms des voitures, nombre de joueurs
    TOTAL_LAPS,  # Nombre de tours à effectuer pour gagner la course
)
from model.game_model import GameModel  # Importé pour les annotations de type (la vue lit le modèle mais ne le modifie jamais)


class GameView:
    """La vue (V) du MVC : elle dessine à l'écran l'état actuel du modèle."""

    def __init__(self, screen: pygame.Surface):  # Constructeur : reçoit la surface de la fenêtre créée par le contrôleur
        self.screen = screen  # Surface de la fenêtre sur laquelle tout sera dessiné
        self.font = pygame.font.SysFont("Arial", 24)  # Police Arial taille 24, chargée une seule fois pour écrire les textes (nécessite pygame.init() avant)
        self.small_font = pygame.font.SysFont("Arial", 18)  # Police plus petite pour les aides en bas de l'écran

    def draw(self, model: GameModel) -> None:  # Dessine une frame complète selon l'état du jeu (appelée par le contrôleur 60 fois par seconde)
        self.screen.fill(COLOR_BG)  # Efface l'image précédente en remplissant tout l'écran avec la couleur de fond
        if model.state == GameState.MENU:  # Si on est dans le menu…
            self.draw_menu(model)  # …on dessine le menu
        elif model.state == GameState.CHOIX_CIRCUIT:  # Si on choisit le circuit…
            self._draw_circuit_choice(model)  # …on dessine la liste des circuits
        elif model.state == GameState.CHOIX_VOITURES:  # Si on choisit les voitures…
            self._draw_car_choice(model)  # …on dessine le choix des voitures des deux joueurs
        elif model.state == GameState.RACING:  # Si on est en course…
            self._draw_racing(model)  # …on dessine le circuit et les voitures
        elif model.state == GameState.PAUSE:  # Si la course est en pause…
            self._draw_racing(model)  # …on dessine la course figée en arrière-plan
            self._draw_pause(model)  # …puis le menu pause par-dessus
        elif model.state == GameState.FIN_COURSE:  # Si la course est terminée…
            self._draw_racing(model)  # …on dessine la course en arrière-plan
            self._draw_end(model)  # …puis l'écran de fin par-dessus
        pygame.display.flip()  # Affiche réellement à l'écran tout ce qui vient d'être dessiné (double buffering)

    # --- Outils de dessin communs ---

    def _draw_title(self, text: str, y: int) -> None:  # Dessine un titre jaune centré horizontalement
        """Dessine un titre jaune centré horizontalement à la hauteur y."""
        title_surf = self.font.render(text, True, COLOR_ACCENT)  # Transforme le texte en image (True = lissage), en jaune
        self.screen.blit(title_surf, title_surf.get_rect(center=(WINDOW_WIDTH // 2, y)))  # Colle le titre centré à la hauteur y

    def _draw_button(self, label: str, y: int, selected: bool) -> None:  # Dessine un bouton centré ; l'option sélectionnée est en jaune
        """Dessine un bouton centré à la hauteur y ; s'il est sélectionné, il a une bordure et un texte jaunes."""
        rect = pygame.Rect(0, 0, 360, 50)  # Rectangle du bouton de 360x50 px
        rect.center = (WINDOW_WIDTH // 2, y)  # Centre le bouton horizontalement, à la hauteur y
        pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8)  # Fond du bouton avec des coins arrondis
        border_color = COLOR_ACCENT if selected else COLOR_PANEL_BORDER  # Bordure jaune si l'option est sélectionnée
        pygame.draw.rect(self.screen, border_color, rect, 2, border_radius=8)  # Bordure de 2 px, sans remplissage
        text_color = COLOR_ACCENT if selected else COLOR_TEXT  # Texte jaune si sélectionné, blanc sinon
        text_surf = self.font.render(label, True, text_color)  # Crée l'image du texte
        self.screen.blit(text_surf, text_surf.get_rect(center=rect.center))  # Colle le texte au centre du bouton

    def _draw_hint(self, text: str) -> None:  # Dessine une ligne d'aide (touches à utiliser) en bas de l'écran
        """Dessine une ligne d'aide (touches à utiliser) centrée, 40 px au-dessus du bas de l'écran."""
        hint_surf = self.small_font.render(text, True, COLOR_TEXT)  # Crée l'image du texte d'aide
        self.screen.blit(hint_surf, hint_surf.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT - 40)))  # Colle le texte centré, 40 px au-dessus du bas

    def _draw_overlay(self) -> None:  # Assombrit tout l'écran (utilisé pour la pause et la fin de course)
        """Assombrit tout l'écran avec un calque noir semi-transparent (pause et fin de course)."""
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)  # Calque transparent de la taille de la fenêtre
        overlay.fill((0, 0, 0, 160))  # Noir semi-transparent (160 sur 255)
        self.screen.blit(overlay, (0, 0))  # Colle le calque par-dessus la course

    # --- Écrans ---

    def draw_menu(self, model: GameModel) -> None:  # Dessine l'écran du menu principal
        """Dessine l'écran du menu principal : titre, boutons et aide des touches."""
        self._draw_title("Jeu de course 2D", 160)  # Titre en haut de l'écran
        for i, label in enumerate(MENU_OPTIONS):  # Parcourt les options dans le même ordre que l'automate
            self._draw_button(label, 320 + i * 80, i == model.menu_index)  # Un bouton tous les 80 px ; l'option choisie est en jaune
        self._draw_hint("Haut / Bas : choisir    Entrée : valider    Échap : quitter")  # Rappel des touches

    def _draw_circuit_choice(self, model: GameModel) -> None:  # Dessine la liste des circuits
        """Dessine la liste des circuits, avec le circuit déjà validé marqué « (actuel) »."""
        self._draw_title("Choisir le circuit", 140)  # Titre de l'écran
        for i, name in enumerate(CIRCUIT_NAMES):  # Parcourt tous les circuits
            label = name + ("  (actuel)" if i == model.selected_circuit else "")  # Indique le circuit déjà validé
            self._draw_button(label, 240 + i * 70, i == model.circuit_index)  # Le circuit surligné est en jaune
        self._draw_hint("Haut / Bas : choisir    Entrée : valider    Échap : annuler")  # Rappel des touches

    def _draw_car_choice(self, model: GameModel) -> None:
        """Affiche l'écran de sélection des voitures pour les deux joueurs."""
        self._draw_title("Choisir les voitures", 160)

        for i in range(NUMBER_OF_PLAYERS):
            car_name = CAR_NAMES[model.car_choice[i]]
            y_pos = 320 + i * 110  # Espacement vertical augmenté pour laisser la place à l'image

            # 1. Dessine le bouton du joueur
            label = f"Joueur {i + 1} :  < {car_name} >"
            self._draw_button(label, y_pos, True)

            # 2. Charge et affiche l'aperçu de la voiture à droite du bouton
            preview_img = pygame.image.load(f"{car_name}.png").convert_alpha()
            preview_img = pygame.transform.smoothscale(preview_img, (CAR_WIDTH * 2, CAR_HEIGHT * 2))  # Agrandi x2 pour bien voir

            # Positionne l'image à droite du centre de l'écran, à 250 px du centre
            img_rect = preview_img.get_rect(center=(self.screen.get_width() // 2 + 250, y_pos))
            self.screen.blit(preview_img, img_rect)

        self._draw_hint("J1 : Q / D  -  J2 : Gauche / Droite  -  Entrée : valider -  Échap : annuler")

    def _draw_hud(self, model: GameModel) -> None:
        """Affiche en haut de l'écran les tours et les points de passage de chaque joueur."""
        # Récupère le nombre total de points de passage présents sur le circuit
        total_cp = model.circuit.total_checkpoints

        # Prépare pour chaque joueur sa position horizontale (x) et son texte d'information
        infos = [
            (
                16,  # Position à gauche de l'écran pour le joueur 1
                f"J1 ({CAR_NAMES[model.car_choice[0]]}) | Tours : {model.car1.laps}/{TOTAL_LAPS} | Points : {len(model.car1.visited_checkpoints)}/{total_cp}",
            ),
            (
                WINDOW_WIDTH - 366,  # Position à droite de l'écran pour le joueur 2 (1024 - 350 - 16)
                f"J2 ({CAR_NAMES[model.car_choice[1]]}) | Tours : {model.car2.laps}/{TOTAL_LAPS} | Points : {len(model.car2.visited_checkpoints)}/{total_cp}",
            ),
        ]

        # Parcourt les informations des deux joueurs pour dessiner leurs panneaux
        for x, texte in infos:
            # Crée un rectangle de 350x38 pixels placé à 12 pixels du haut de la fenêtre
            panel = pygame.Rect(x, 12, 350, 38)

            # Dessine le fond du panneau avec des coins arrondis de 6 pixels
            pygame.draw.rect(self.screen, COLOR_PANEL, panel, border_radius=6)

            # Dessine le contour du panneau avec une épaisseur de 2 pixels
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER, panel, 2, border_radius=6)

            # Transforme la chaîne de caractères en image avec lissage (True)
            text_surf = self.small_font.render(texte, True, COLOR_TEXT)

            # Colle l'image du texte exactement au centre du panneau
            self.screen.blit(text_surf, text_surf.get_rect(center=panel.center))

    def _draw_racing(self, model: GameModel) -> None:  # Dessine l'écran de course : le circuit puis les voitures
        """Dessine l'écran de course : le circuit, les deux voitures puis le panneau d'information."""

        for row_idx, row in enumerate(model.circuit.grid):  # Parcourt chaque ligne de la grille avec son numéro de ligne
            for col_idx, tile in enumerate(row):  # Parcourt chaque case de la ligne avec son numéro de colonne
                sprite = tile.get_sprite(TILE_SIZE)  # Récupère l'image de la case (créée une fois puis gardée en cache)
                self.screen.blit(
                    sprite, (col_idx * TILE_SIZE, row_idx * TILE_SIZE))  # Colle la case à sa position en pixels (numéro de case x 64)

        surf1, rect1 = model.car1.get_rotated_sprite()  # Récupère l'image de la voiture tournée selon son angle et le rectangle centré sur sa position
        self.screen.blit(surf1, rect1)  # Dessine la voiture par-dessus le circuit (l'ordre compte : ce qui est dessiné en dernier apparaît au-dessus)
        surf2, rect2 = model.car2.get_rotated_sprite()
        self.screen.blit(surf2, rect2)

        self._draw_hud(model)  # Dessine les panneaux d'information des deux joueurs en haut de l'écran

    def _draw_pause(self, model: GameModel) -> None:  # Dessine le menu pause par-dessus la course
        """Dessine le menu pause par-dessus la course figée, avec un calque sombre."""
        self._draw_overlay()  # Assombrit la course
        self._draw_title("PAUSE", 240)  # Titre de l'écran
        for i, label in enumerate(PAUSE_OPTIONS):  # Parcourt les options "Continuer" et "Menu principal"
            self._draw_button(label, 340 + i * 80, i == model.pause_index)  # L'option choisie est en jaune
        self._draw_hint("Haut / Bas : choisir    Entrée : valider    Échap : reprendre")  # Rappel des touches

    def _draw_end(self, model: GameModel) -> None:
        """Dessine l'écran de fin par-dessus la course."""
        self._draw_overlay()  # Assombrit la course
        self._draw_title("COURSE TERMINÉE", 260)  # Titre de l'écran
        if model.winner is not None:
            gagnant_surf = self.font.render(f"Vainqueur : Joueur {model.winner}", True, COLOR_ACCENT)
            self.screen.blit(gagnant_surf, gagnant_surf.get_rect(center=(WINDOW_WIDTH // 2, 320)))
        score_text = f"J1 : {model.car1.laps}/{TOTAL_LAPS} tours   |   J2 : {model.car2.laps}/{TOTAL_LAPS} tours"
        score_surf = self.small_font.render(score_text, True, COLOR_TEXT)
        self.screen.blit(score_surf, score_surf.get_rect(center=(WINDOW_WIDTH // 2, 390)))
        self._draw_hint("Entrée : menu principal    R : rejouer")  # Rappel des touches