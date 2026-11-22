import pygame  # Bibliothèque graphique utilisée pour créer et dessiner les images (Surface, draw…)
from constants import TILE_SIZE  # Taille d'une case en pixels (64), définie dans constants.py


class RoadTile:  # Représente une case de route du circuit (une seule case de la grille)

    def __init__(self, col: int, row: int):  # Constructeur : crée une case de route à la position (colonne, ligne) de la grille
        self.col = col  # Numéro de colonne de la case dans la grille (0 à 15)
        self.row = row  # Numéro de ligne de la case dans la grille (0 à 11)
        self.sprite: pygame.Surface | None = None  # Image de la case, gardée en mémoire (cache). None au départ, car elle n'est créée qu'au premier affichage

    def get_sprite(self, tile_size: int = TILE_SIZE) -> pygame.Surface:  # Renvoie l'image de la case à la taille demandée (64 px par défaut)
        if self.sprite and self.sprite.get_width() == tile_size:  # Si l'image existe déjà ET a la bonne taille, on la réutilise sans la redessiner
            return self.sprite  # Renvoie directement l'image déjà en cache
        surface = pygame.Surface((tile_size, tile_size))  # Sinon, crée une nouvelle image carrée de tile_size x tile_size pixels
        surface.fill((80, 80, 90))  # Remplit toute la case en gris foncé légèrement bleuté (couleur de l'asphalte)
        pygame.draw.rect(surface, (60, 60, 70), surface.get_rect(), 2)  # Dessine une bordure plus foncée de 2 px d'épaisseur autour de la case (le dernier argument 2 = épaisseur, sans remplissage)

        self.sprite = surface  # Enregistre l'image dans le cache pour les prochains appels
        return self.sprite  # Renvoie l'image qu'on vient de créer
