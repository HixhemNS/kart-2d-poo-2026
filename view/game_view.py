import pygame  # Bibliothèque graphique : dessin, polices, affichage de la fenêtre
from constants import (  # Importe les constantes utiles pour l'affichage
    WINDOW_WIDTH, WINDOW_HEIGHT, TILE_SIZE,  # Taille de la fenêtre (1024x768) et taille d'une case (64 px)
    COLOR_BG, COLOR_TEXT, COLOR_ACCENT, COLOR_PANEL, COLOR_PANEL_BORDER,  # Couleurs de l'interface (fond, texte, jaune d'accent, boutons, bordures)
    GameState  # États du jeu (MENU, RACING), pour savoir quel écran dessiner
)
from model.game_model import GameModel  # Importé pour les annotations de type (la vue lit le modèle mais ne le modifie jamais)


class GameView:  # La vue (V) du MVC : elle dessine à l'écran l'état actuel du modèle

    def __init__(self, screen: pygame.Surface):  # Constructeur : reçoit la surface de la fenêtre créée par le contrôleur
        self.screen = screen  # Surface de la fenêtre sur laquelle tout sera dessiné
        self.font = pygame.font.SysFont("Arial", 24)  # Police Arial taille 24, chargée une seule fois pour écrire les textes (nécessite pygame.init() avant)

    def draw(self, model: GameModel) -> None:  # Dessine une frame complète selon l'état du jeu (appelée par le contrôleur 60 fois par seconde)
        self.screen.fill(COLOR_BG)  # Efface l'image précédente en remplissant tout l'écran avec la couleur de fond
        if model.state == GameState.MENU:  # Si on est dans le menu…
            self.draw_menu(model)  # …on dessine le menu
        elif model.state == GameState.RACING:  # Si on est en course…
            self._draw_racing(model)  # …on dessine le circuit et la voiture
        pygame.display.flip()  # Affiche réellement à l'écran tout ce qui vient d'être dessiné (double buffering : on dessine en coulisse puis on montre d'un coup)

    def draw_menu(self, model: GameModel) -> None:  # Dessine l'écran du menu (le "_" au début indique une méthode interne, à utiliser seulement dans la classe)
        cx = WINDOW_WIDTH // 2  # Abscisse du centre de la fenêtre (512 px), pour centrer horizontalement le titre et les boutons

        title_surf = self.font.render(
            "Jeu de course 2D", True, COLOR_ACCENT)  # Transforme le texte du titre en image (True = lissage des bords des lettres), en jaune
        self.screen.blit(title_surf, title_surf.get_rect(center=(cx, 160)))  # Colle le titre à l'écran, centré horizontalement à 160 px du haut

        options = [("JOUER (Enter)", GameState.RACING),
                   ("QUITTER (Escape)", None), ("CHOISIR LE CIRCUIT", None),("CHOISIR LES VOITURES ", None) ]  # Liste des boutons du menu : (texte affiché, état associé). Le 2e élément n'est pas utilisé pour l'instant
        for i, (label, _) in enumerate(options):  # Parcourt les boutons avec leur numéro i (0, 1). Le "_" ignore volontairement l'état associé
            y = 320 + i * 80  # Position verticale du bouton : 320 px pour le premier, puis 80 px plus bas pour chaque bouton suivant
            rect = pygame.Rect(cx - 140, y - 25, 280, 50)  # Rectangle du bouton de 280x50 px, centré en (cx, y)
            pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8)  # Dessine le fond du bouton avec des coins arrondis
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER,
                             rect, 2, border_radius=8)  # Dessine par-dessus la bordure du bouton (épaisseur 2 px, sans remplissage)
            text_surf = self.font.render(
                label, True, COLOR_TEXT)  # Crée l'image du texte : en jaune pour le premier bouton (mis en valeur), en blanc pour les autres
            self.screen.blit(text_surf, text_surf.get_rect(center=rect.center))  # Colle le texte au centre du bouton

    def _draw_racing(self, model: GameModel) -> None:  # Dessine l'écran de course : le circuit puis la voiture

        for row_idx, row in enumerate(model.circuit.grid):  # Parcourt chaque ligne de la grille avec son numéro de ligne
            for col_idx, tile in enumerate(row):  # Parcourt chaque case de la ligne avec son numéro de colonne
                sprite = tile.get_sprite(TILE_SIZE)  # Récupère l'image de la case (créée une fois puis gardée en cache)
                self.screen.blit(
                    sprite, (col_idx * TILE_SIZE, row_idx * TILE_SIZE))  # Colle la case à sa position en pixels (numéro de case x 64)

        
        surf1, rect1 = model.car1.get_rotated_sprite()  # Récupère l'image de la voiture tournée selon son angle et le rectangle centré sur sa position
        self.screen.blit(surf1, rect1)  # Dessine la voiture par-dessus le circuit (l'ordre compte : ce qui est dessiné en dernier apparaît au-dessus)
        surf2, rect2 = model.car2.get_rotated_sprite()  
        self.screen.blit(surf2, rect2)  
