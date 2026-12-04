"""Modèle d'une case du circuit et génération de son image."""

import random

import pygame

from constants import TILE_SIZE


class RoadTile:
    """Représente une case de la grille du circuit.

    Attributes:
        col: Numéro de colonne de la case dans la grille.
        row: Numéro de ligne de la case dans la grille.
        type: Type de la case (« route », « herbe », « terre », « glace »,
            « vide », « boost », « checkpoint », « arrivee », « depart_1 »
            ou « depart_2 »).
        checkpoint_id: Numéro du point de passage si la case en est un,
            sinon None.
        sprite: Image de la case gardée en cache, ou None tant qu'elle
            n'a pas été dessinée.
    """

    def __init__(self, col: int, row: int, type: str) -> None:
        """Initialise une case à une position donnée de la grille.

        Args:
            col: Numéro de colonne.
            row: Numéro de ligne.
            type: Type de la case.
        """
        self.col = col
        self.row = row
        self.type = type
        self.checkpoint_id: int | None = None
        self.sprite: pygame.Surface | None = None

    def _draw_asphalt(
        self, surface: pygame.Surface, s: int, rng: random.Random
    ) -> None:
        """Dessine un fond d'asphalte granuleux, parfois avec une fissure.

        Args:
            surface: Surface sur laquelle dessiner.
            s: Taille de la case en pixels.
            rng: Générateur aléatoire propre à la case.
        """
        surface.fill((62, 63, 70))
        # Grain du gravier
        for _ in range(s * s // 4):
            g = rng.randint(-18, 18)
            surface.set_at(
                (rng.randrange(s), rng.randrange(s)),
                (62 + g, 63 + g, 70 + g),
            )
        # Fissure en zigzag sur environ 40 % des cases
        if rng.random() < 0.4:
            x, y = rng.randrange(s), rng.randrange(s)
            for _ in range(5):
                nx, ny = x + rng.randint(-6, 6), y + rng.randint(-6, 6)
                pygame.draw.line(surface, (42, 42, 48), (x, y), (nx, ny), 1)
                x, y = nx, ny

    def get_sprite(self, tile_size: int = TILE_SIZE) -> pygame.Surface:
        """Renvoie l'image de la case, en la dessinant si nécessaire.

        L'image est gardée en cache et n'est redessinée que si la taille
        demandée change. Le générateur aléatoire dépend de la position de
        la case : chaque case garde toujours le même dessin, mais deux
        cases du même type ne sont pas identiques.

        Args:
            tile_size: Taille de la case en pixels.

        Returns:
            L'image de la case. Une case « vide » reste transparente.
        """
        if self.sprite and self.sprite.get_width() == tile_size:
            return self.sprite

        s = tile_size
        rng = random.Random(self.col * 1000 + self.row)
        # Surface transparente par défaut, utile pour la case « vide »
        surface = pygame.Surface((s, s), pygame.SRCALPHA)

        if self.type == "route":
            self._draw_asphalt(surface, s, rng)

        elif self.type == "herbe":
            surface.fill((58, 125, 48))
            # Variations de teinte
            for _ in range(s * s // 3):
                g = rng.randint(-15, 15)
                surface.set_at(
                    (rng.randrange(s), rng.randrange(s)),
                    (58 + g, 125 + g, 48 + g // 2),
                )
            # Brins d'herbe
            for _ in range(s * 2):
                x, y = rng.randrange(s), rng.randrange(s)
                couleur = rng.choice(
                    [(78, 160, 60), (45, 105, 38), (95, 178, 72)]
                )
                pygame.draw.line(
                    surface,
                    couleur,
                    (x, y),
                    (x + rng.randint(-2, 2), y - rng.randint(3, 6)),
                )
            # Quelques fleurs
            for _ in range(rng.randint(0, 2)):
                pygame.draw.circle(
                    surface,
                    rng.choice([(240, 225, 90), (250, 250, 250)]),
                    (rng.randrange(s), rng.randrange(s)),
                    1,
                )

        elif self.type == "terre":
            surface.fill((122, 86, 54))
            # Grain de la terre
            for _ in range(s * s // 3):
                g = rng.randint(-20, 20)
                surface.set_at(
                    (rng.randrange(s), rng.randrange(s)),
                    (122 + g, 86 + g, 54 + g),
                )
            # Cailloux avec une ombre décalée en bas à droite
            for _ in range(s // 6):
                x, y = rng.randrange(s), rng.randrange(s)
                r = rng.randint(1, 3)
                pygame.draw.circle(surface, (90, 64, 42), (x + 1, y + 1), r)
                pygame.draw.circle(surface, (155, 135, 110), (x, y), r)

        elif self.type == "glace":
            surface.fill((185, 220, 240))
            # Variations de bleu
            for _ in range(s * s // 5):
                g = rng.randint(-12, 12)
                surface.set_at(
                    (rng.randrange(s), rng.randrange(s)),
                    (185 + g, 220 + g, 240 + g // 2),
                )
            # Reflets diagonaux semi-transparents, dessinés sur un calque
            reflets = pygame.Surface((s, s), pygame.SRCALPHA)
            for _ in range(3):
                x = rng.randrange(-s, s)
                pygame.draw.line(
                    reflets,
                    (255, 255, 255, 70),
                    (x, s),
                    (x + s, 0),
                    rng.randint(2, 6),
                )
            surface.blit(reflets, (0, 0))
            # Fines fissures blanches
            for _ in range(2):
                x, y = rng.randrange(s), rng.randrange(s)
                for _ in range(4):
                    nx, ny = x + rng.randint(-8, 8), y + rng.randint(-8, 8)
                    pygame.draw.line(
                        surface, (240, 250, 255), (x, y), (nx, ny), 1
                    )
                    x, y = nx, ny

        elif self.type == "boost":
            self._draw_asphalt(surface, s, rng)
            # Losange orange centré, avec un contour jaune clair
            centre = s // 2
            demi = s // 4
            losange = [
                (centre, centre - demi),
                (centre + demi, centre),
                (centre, centre + demi),
                (centre - demi, centre),
            ]
            pygame.draw.polygon(surface, (255, 140, 0), losange)
            pygame.draw.polygon(surface, (255, 210, 80), losange, 3)

        elif self.type == "checkpoint":
            surface.fill((45, 130, 215))
            for _ in range(s * s // 4):
                g = rng.randint(-15, 15)
                surface.set_at(
                    (rng.randrange(s), rng.randrange(s)),
                    (45 + g, 130 + g, 215 + g),
                )
            # Bordure dorée et lettre « C » au centre
            pygame.draw.rect(surface, (255, 215, 0), (0, 0, s, s), 4)
            font = pygame.font.SysFont("Arial", s // 2, bold=True)
            label = font.render("C", True, (255, 255, 255))
            surface.blit(label, label.get_rect(center=(s // 2, s // 2)))

        elif self.type == "arrivee":
            self._draw_asphalt(surface, s, rng)
            # Damier de 4 lignes sur 2 colonnes, centré horizontalement
            square = s // 4
            for r in range(4):
                for c in range(2):
                    if (r + c) % 2 == 0:
                        color = (245, 245, 245)
                    else:
                        color = (20, 20, 20)
                    x = s // 2 - square + c * square
                    y = r * square
                    pygame.draw.rect(surface, color, (x, y, square, square))

        elif self.type in ("depart_1", "depart_2"):
            self._draw_asphalt(surface, s, rng)
            # Numéro du joueur au centre de la case
            numero = "1" if self.type == "depart_1" else "2"
            font = pygame.font.SysFont("Arial", s // 2, bold=True)
            label = font.render(numero, True, (255, 255, 255))
            surface.blit(label, label.get_rect(center=(s // 2, s // 2)))

        # Une case « vide » n'est pas dessinée : elle reste transparente

        self.sprite = surface
        return self.sprite