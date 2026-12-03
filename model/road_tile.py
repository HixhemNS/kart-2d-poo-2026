import pygame  # Bibliothèque graphique utilisée pour créer et dessiner les images (Surface, draw…)
from constants import TILE_SIZE , TERRAIN_GRIP  # Taille d'une case en pixels (64), définie dans constants.py


import random


class RoadTile:
    """Représente une case du circuit (une seule case de la grille)."""

    def __init__(self, col: int, row: int, type: str):  # Constructeur : crée une case à la position (colonne, ligne) de la grille
        self.col = col  # Numéro de colonne de la case dans la grille (0 à 15)
        self.row = row  # Numéro de ligne de la case dans la grille (0 à 11)
        self.type = type  # Type de la case : "route", "herbe", "terre", "glace" ou "vide"
        self.checkpoint_id: int | None = None  # Numéro du checkpoint si la case est un checkpoint, sinon None
        self.sprite: pygame.Surface | None = None  # Image de la case, gardée en mémoire (cache). None au départ, car elle n'est créée qu'au premier affichage
        self.coef= TERRAIN_GRIP[type]

    def _draw_asphalt(self, surface: pygame.Surface, s: int, rng: random.Random) -> None:
        """Dessine l'asphalte de base sur la surface donnée, avec un peu de grain et éventuellement une fissure."""
        surface.fill((62, 63, 70))  # Gris foncé de base
        for _ in range(s * s // 4):  # Petits grains de gravier clairs et foncés
            g = rng.randint(-18, 18)
            surface.set_at((rng.randrange(s), rng.randrange(s)), (62 + g, 63 + g, 70 + g))
        if rng.random() < 0.4:  # Une fissure sur environ 40 % des cases
            x, y = rng.randrange(s), rng.randrange(s)
            for _ in range(5):  # La fissure est une suite de petits segments en zigzag
                nx, ny = x + rng.randint(-6, 6), y + rng.randint(-6, 6)
                pygame.draw.line(surface, (42, 42, 48), (x, y), (nx, ny), 1)
                x, y = nx, ny

    def get_sprite(self, tile_size: int = TILE_SIZE) -> pygame.Surface:  # Renvoie l'image de la case à la taille demandée (64 px par défaut)
        if self.sprite and self.sprite.get_width() == tile_size:  # Si l'image existe déjà ET a la bonne taille, on la réutilise sans la redessiner
            return self.sprite  # Renvoie directement l'image déjà en cache

        s = tile_size  # Raccourci pour la taille de la case
        rng = random.Random(self.col * 1000 + self.row)  # Hasard "fixe" propre à chaque case : chaque case garde le même dessin, mais elles sont toutes un peu différentes
        surface = pygame.Surface((s, s), pygame.SRCALPHA)  # Image carrée qui accepte la transparence (utile pour la case "vide")

        if self.type == "route":  # ---- ASPHALTE ----
            self._draw_asphalt(surface, s, rng)  # Dessine l'asphalte de base

        elif self.type == "herbe":  # ---- HERBE ----
            surface.fill((58, 125, 48))  # Vert de base
            for _ in range(s * s // 3):  # Variations de teinte pour éviter un aplat uniforme
                g = rng.randint(-15, 15)
                surface.set_at((rng.randrange(s), rng.randrange(s)), (58 + g, 125 + g, 48 + g // 2))
            for _ in range(s * 2):  # Brins d'herbe (petits traits verticaux de plusieurs verts)
                x, y = rng.randrange(s), rng.randrange(s)
                couleur = rng.choice([(78, 160, 60), (45, 105, 38), (95, 178, 72)])
                pygame.draw.line(surface, couleur, (x, y), (x + rng.randint(-2, 2), y - rng.randint(3, 6)))
            for _ in range(rng.randint(0, 2)):  # Quelques petites fleurs jaunes ou blanches
                pygame.draw.circle(surface, rng.choice([(240, 225, 90), (250, 250, 250)]), (rng.randrange(s), rng.randrange(s)), 1)

        elif self.type == "terre":  # ---- TERRE ----
            surface.fill((122, 86, 54))  # Marron de base
            for _ in range(s * s // 3):  # Grain de la terre
                g = rng.randint(-20, 20)
                surface.set_at((rng.randrange(s), rng.randrange(s)), (122 + g, 86 + g, 54 + g))
            for _ in range(s // 6):  # Petits cailloux avec une ombre, pour donner du relief
                x, y, r = rng.randrange(s), rng.randrange(s), rng.randint(1, 3)
                pygame.draw.circle(surface, (90, 64, 42), (x + 1, y + 1), r)  # Ombre (décalée en bas à droite)
                pygame.draw.circle(surface, (155, 135, 110), (x, y), r)  # Caillou

        elif self.type == "glace":  # ---- GLACE ----
            surface.fill((185, 220, 240))  # Bleu très clair de base
            for _ in range(s * s // 5):  # Légères variations de bleu
                g = rng.randint(-12, 12)
                surface.set_at((rng.randrange(s), rng.randrange(s)), (185 + g, 220 + g, 240 + g // 2))
            reflets = pygame.Surface((s, s), pygame.SRCALPHA)  # Calque transparent pour les reflets
            for _ in range(3):  # Reflets diagonaux semi-transparents (effet brillant)
                x = rng.randrange(-s, s)
                pygame.draw.line(reflets, (255, 255, 255, 70), (x, s), (x + s, 0), rng.randint(2, 6))
            surface.blit(reflets, (0, 0))  # Colle les reflets sur la glace
            for _ in range(2):  # Fines fissures blanches dans la glace
                x, y = rng.randrange(s), rng.randrange(s)
                for _ in range(4):
                    nx, ny = x + rng.randint(-8, 8), y + rng.randint(-8, 8)
                    pygame.draw.line(surface, (240, 250, 255), (x, y), (nx, ny), 1)
                    x, y = nx, ny

        elif self.type == "boost":
            # Dessine la texture d'asphalte comme fond de la case
            self._draw_asphalt(surface, s, rng)

            # Répète le dessin deux fois avec un décalage horizontal (à gauche puis à droite du centre)
            for offset in (-s // 6, s // 6):
                # Définit les trois sommets (haut, pointe droite, bas) pour former un chevron
                points = [
                    (s // 2 - 10 + offset, s // 4),
                    (s // 2 + 8 + offset, s // 2),
                    (s // 2 - 10 + offset, 3 * s // 4),
                ]
                # Trace une ligne brisée orange (RGB : 255, 140, 0) de 5 pixels d'épaisseur
                pygame.draw.lines(surface, (255, 140, 0), False, points, 5)

        elif self.type == "checkpoint": # ---- CHECKPOINT ----
            surface.fill((45, 130, 215))  # Remplit toute la case avec un fond bleu vif
            for _ in range(s * s // 4):  # Ajoute un léger grain pour garder le style texturé du jeu
                g = rng.randint(-15, 15)
                surface.set_at((rng.randrange(s), rng.randrange(s)), (45 + g, 130 + g, 215 + g))
            # Dessine une bordure jaune doré tout autour de la case
            pygame.draw.rect(surface, (255, 215, 0), (0, 0, s, s), 4)
            # Dessine la lettre "C" en blanc au centre de la case
            font = pygame.font.SysFont("Arial", s // 2, bold=True)
            label = font.render("C", True, (255, 255, 255))
            surface.blit(label, label.get_rect(center=(s // 2, s // 2)))
            
        elif self.type == "arrivee": # --- LIGNE D'ARRIVÉE ----
            self._draw_asphalt(surface, s, rng) # Dessine l'asphalte de base
            square = s // 4 # Largeur d'une case du damier (4 cases noires et blanches sur toute la largeur de la case)
            for r in range(4): # Dessine les 4 lignes du damier, en alternant noir et blanc
                for c in range(2): # Dessine les 2 colonnes du damier, en alternant noir et blanc
                    color = (245, 245, 245) if (r + c) % 2 == 0 else (20, 20, 20) # Couleur blanc cassé et noir pour le damier de la ligne d'arrivée
                    x = s // 2 - square + c * square # Calcul de la position x de la case du damier (2 cases sur toute la largeur de la case)
                    y = r * square # Calcul de la position y de la case du damier (4 cases sur toute la hauteur de la case)
                    pygame.draw.rect(surface, color, (x, y, square, square)) # Dessine une case du damier à la position (x, y) avec la couleur choisie

        elif self.type in ("depart_1", "depart_2"):  # ---- BLOCS DE DÉPART ----
            # Dessine l'asphalte de base
            self._draw_asphalt(surface, s, rng)

            # Choisit le chiffre "1" ou "2" selon le type de bloc
            numero = "1" if self.type == "depart_1" else "2"

            # Affiche le numéro en blanc au centre de la case
            font = pygame.font.SysFont("Arial", s // 2, bold=True)
            label = font.render(numero, True, (255, 255, 255))
            surface.blit(label, label.get_rect(center=(s // 2, s // 2)))

        # ---- VIDE ---- : on ne dessine rien, la case reste transparente (on voit le fond de la fenêtre)

        self.sprite = surface  # Enregistre l'image dans le cache pour les prochains appels
        return self.sprite  # Renvoie l'image qu'on vient de créer

