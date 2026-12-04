"""Modèle de la voiture : physique de déplacement, dérapage et progression.

Ce module définit la classe Car, qui gère l'accélération, le freinage,
la direction, le dérapage et le passage sur les points de passage et
la ligne d'arrivée.
"""

import math

import pygame

from constants import (
    AIR_DRAG,
    CAR_ACCELERATION,
    CAR_GRIP,
    CAR_HEIGHT,
    CAR_MAX_ACCELERATION,
    CAR_MAX_REVERSE,
    CAR_REVERSE_ACCEL,
    CAR_TURN_SPEED,
    CAR_WIDTH,
    DRIFT_FRICTION_MULT,
    DRIFT_THRESHOLD,
    TERRAIN_FRICTION,
    TERRAIN_GRIP,
    TERRAIN_TRACTION,
    TILE_SIZE,
    TURN_FULL_SPEED,
)
from model.road_tile import RoadTile


class Car:
    """Voiture pilotée par un joueur.

    La voiture possède deux angles distincts : son orientation (``angle``),
    qui indique où pointe le nez de la voiture, et sa direction de
    déplacement réelle (``move_angle``). Lorsque ces deux angles diffèrent
    trop, la voiture dérape.

    Les angles sont en degrés : 0 correspond au haut de l'écran et
    l'angle augmente dans le sens horaire.

    Attributes:
        x: Position horizontale du centre de la voiture, en pixels.
        y: Position verticale du centre de la voiture, en pixels.
        speed: Vitesse longitudinale (négative en marche arrière).
        angle: Orientation de la voiture, en degrés.
        move_angle: Direction réelle du déplacement, en degrés.
        laps: Nombre de tours effectués.
        visited_checkpoints: Identifiants des points de passage déjà
            franchis pendant le tour en cours.
        sprite: Image de la voiture, non tournée.
        type: Modèle de voiture, qui fixe ses vitesses maximales et son image.
        last_checkpoint_x: Abscisse du point de retour.
        last_checkpoint_y: Ordonnée du point de retour.
        last_checkpoint_angle: Orientation de la voiture au point de retour.
    """

    def __init__(self, start_col: int, start_row: int, type_of_car: str):
        """Place la voiture au centre de sa case de départ.

        Args:
            start_col: Colonne de la case de départ dans la grille.
            start_row: Ligne de la case de départ dans la grille.
            type_of_car: Modèle de voiture. Il sert aussi de nom à son
                image (``<type_of_car>.png``).
        """
        self.x = start_col * TILE_SIZE + TILE_SIZE // 2
        self.y = start_row * TILE_SIZE + TILE_SIZE // 2
        self.speed: float = 0.0
        self.angle: float = 90
        self.move_angle = self.angle
        self.laps: int = 0
        self.visited_checkpoints: set[int] = set()
        self.sprite = self.build_sprite(type_of_car)
        self.type: str = type_of_car
        # Tant qu'aucun point de passage n'est validé, le point de retour
        # est la case de départ.
        self.last_checkpoint_x = self.x
        self.last_checkpoint_y = self.y
        self.last_checkpoint_angle = self.angle

    def _steer_factor(self) -> float:
        """Calcule l'efficacité de la direction selon la vitesse.

        Une voiture à l'arrêt ne peut pas tourner. En marche arrière,
        le facteur est négatif, ce qui inverse le sens du virage.

        Returns:
            Un coefficient entre -1 et 1 : 0 à l'arrêt, 1 à pleine vitesse
            en marche avant, -1 à pleine vitesse en marche arrière.
        """
        return max(-1.0, min(1.0, self.speed / TURN_FULL_SPEED))

    def accelerate(self, t: str) -> None:
        """Augmente la vitesse vers l'avant selon la traction du terrain.

        Args:
            t: Type de terrain sous la voiture. Un terrain inconnu a une
                traction de 1.
        """
        traction = TERRAIN_TRACTION.get(t, 1.0)
        self.speed = min(self.speed + CAR_ACCELERATION * traction,
                         CAR_MAX_ACCELERATION[self.type])

    def brake(self, t: str) -> None:
        """Freine, puis recule une fois la voiture arrêtée.

        La décélération dépend de la traction du terrain, et la vitesse
        en marche arrière est limitée selon le modèle de voiture.

        Args:
            t: Type de terrain sous la voiture. Un terrain inconnu a une
                traction de 1.
        """
        traction = TERRAIN_TRACTION.get(t, 1.0)
        self.speed = max(-CAR_MAX_REVERSE[self.type],
                         self.speed - CAR_REVERSE_ACCEL * traction)

    def turn_left(self) -> None:
        """Tourne l'orientation de la voiture vers la gauche."""
        self.angle -= CAR_TURN_SPEED * self._steer_factor()

    def turn_right(self) -> None:
        """Tourne l'orientation de la voiture vers la droite."""
        self.angle += CAR_TURN_SPEED * self._steer_factor()

    def update_position(self, type_de_case: str | None) -> None:
        """Met à jour la vitesse, le dérapage et la position pour une frame.

        Sur un terrain praticable, la méthode applique dans l'ordre :
        le frottement de l'air, le calcul du dérapage, le frottement du sol,
        la limite de vitesse, puis le déplacement.

        Sur le vide ou hors du circuit, la voiture est renvoyée à son
        dernier point de passage, avec une vitesse nulle.

        Args:
            type_de_case: Type de terrain sous la voiture, ou une valeur
                absente de TERRAIN_TRACTION pour le vide.
        """
        if type_de_case in TERRAIN_TRACTION:
            self.terrain = type_de_case

            terrain_grip = TERRAIN_GRIP[type_de_case]
            friction = 0.01 * TERRAIN_FRICTION[type_de_case]

            # 1) Frottement de l'air : opposé au mouvement et proportionnel
            #    au carré de la vitesse.
            self.speed -= AIR_DRAG * self.speed * abs(self.speed)

            # 2) Dérapage : écart entre l'orientation et la trajectoire,
            #    ramené entre -180 et 180 degrés.
            diff = (self.angle - self.move_angle + 180) % 360 - 180
            lateral_force = abs(diff) * abs(self.speed)

            if lateral_force < DRIFT_THRESHOLD[type_de_case]:
                # Adhérence : la trajectoire suit l'orientation.
                self.move_angle = self.angle
            else:
                # Dérapage : la trajectoire rejoint peu à peu l'orientation
                # et le sol freine plus fort.
                self.move_angle += diff * CAR_GRIP * terrain_grip
                if friction > 0:
                    friction *= DRIFT_FRICTION_MULT

            # 3) Frottement du sol, qui ne fait jamais changer de sens.
            if abs(self.speed) <= friction:
                self.speed = 0.0
            else:
                self.speed -= friction * (1 if self.speed > 0 else -1)

            # 4) Limite de vitesse en marche avant et en marche arrière.
            max_speed = CAR_MAX_ACCELERATION[self.type]
            if type_de_case == "boost":
                max_speed += 10
            self.speed = max(-CAR_MAX_REVERSE[self.type],
                             min(max_speed, self.speed))
            self.move_angle %= 360

            # 5) Déplacement selon la direction réelle du mouvement.
            #    L'axe y de l'écran est orienté vers le bas.
            rad = math.radians(self.move_angle)
            self.x += self.speed * math.sin(rad)
            self.y -= self.speed * math.cos(rad)

        else:
            self.x = self.last_checkpoint_x
            self.y = self.last_checkpoint_y
            self.angle = self.last_checkpoint_angle
            self.move_angle = self.last_checkpoint_angle
            self.speed = 0.0

    def check_tile(self, tile: RoadTile | None,
                   total_checkpoints: int) -> None:
        """Gère le passage sur un point de passage ou la ligne d'arrivée.

        Les points de passage doivent être franchis dans l'ordre. Chaque
        point validé devient le nouveau point de retour. Un tour est compté
        à l'arrivée seulement si tous les points de passage ont été franchis.

        Args:
            tile: Case sous la voiture, ou None hors de la grille.
            total_checkpoints: Nombre de points de passage du circuit.
        """
        if tile is None:
            return

        # Le point de passage attendu est celui dont l'identifiant est égal
        # au nombre de points déjà franchis.
        if (
            tile.type == "checkpoint"
            and tile.checkpoint_id == len(self.visited_checkpoints)
        ):
            self.visited_checkpoints.add(tile.checkpoint_id)
            self.last_checkpoint_x = tile.col * TILE_SIZE + TILE_SIZE // 2
            self.last_checkpoint_y = tile.row * TILE_SIZE + TILE_SIZE // 2
            self.last_checkpoint_angle = self.angle
        elif tile.type == "arrivee":
            if (total_checkpoints > 0
                    and len(self.visited_checkpoints) == total_checkpoints):
                self.laps += 1
                self.visited_checkpoints.clear()

    def build_sprite(self, type_of_car: str) -> pygame.Surface:
        """Charge l'image de la voiture et la met à la bonne taille.

        Args:
            type_of_car: Nom de l'image, sans l'extension ``.png``.

        Returns:
            L'image redimensionnée à CAR_WIDTH x CAR_HEIGHT.
        """
        surf = pygame.image.load(f"{type_of_car}.png").convert_alpha()
        surf = pygame.transform.smoothscale(surf, (CAR_WIDTH, CAR_HEIGHT))
        return surf

    def get_rotated_sprite(self) -> tuple[pygame.Surface, pygame.Rect]:
        """Prépare l'image de la voiture pour l'affichage.

        Returns:
            L'image tournée selon l'orientation de la voiture, et le
            rectangle centré sur sa position, à passer à ``screen.blit``.
        """
        # Pygame tourne dans le sens anti-horaire alors que l'angle de la
        # voiture augmente dans le sens horaire, d'où le signe moins.
        rotated = pygame.transform.rotate(self.sprite, -self.angle)
        rect = rotated.get_rect(center=(int(self.x), int(self.y)))
        return rotated, rect