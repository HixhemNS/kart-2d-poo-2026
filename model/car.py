from numpy import tile
import pygame
import math
from constants import (
    CAR_ACCELERATION, CAR_WIDTH, CAR_HEIGHT, TILE_SIZE , CAR_BRAKE , CAR_TURN_SPEED,CAR_GRIP , TERRAIN_GRIP,
    TERRAIN_FRICTION ,CAR_REVERSE_ACCEL,CAR_MAX_REVERSE,TURN_FULL_SPEED,AIR_DRAG,CAR_MAX_ACCELERATION
    , TERRAIN_TRACTION , DRIFT_THRESHOLD
)
from model.road_tile import RoadTile

class Car:

    def __init__(self, start_col: int, start_row: int,type_of_car:str):
        self.x = start_col * TILE_SIZE + TILE_SIZE // 2
        self.y = start_row * TILE_SIZE + TILE_SIZE // 2
        self.speed: float = 0.0
        self.angle: float = 90
        self.move_angle = self.angle  # Direction dans laquelle la voiture se déplace vraiment
        self.laps: int = 0 # Nombre de tours effectués par la voiture
        self.visited_checkpoints: set[int] = set() # Ensemble des identifiants de checkpoints déjà franchis par la voiture
        self.sprite = self.build_sprite(type_of_car)
        self.type:str = type_of_car
        # Position de repli initiale : le point de départ (en cas de sortie de piste ou franchissement du vide, la voiture revient ici)
        self.last_checkpoint_x = self.x
        self.last_checkpoint_y = self.y
        self.last_checkpoint_angle = self.angle        

    def _steer_factor(self) -> float:
        """0 à l'arrêt, 1 à vitesse normale, négatif en marche arrière."""
        return max(-1.0, min(1.0, self.speed / TURN_FULL_SPEED))

    def accelerate(self,t) -> None:
        """Le moteur pousse vers l'avant, plus ou moins selon la traction."""
        traction = TERRAIN_TRACTION.get(t, 1.0)
        self.speed = min(self.speed + CAR_ACCELERATION * traction,
                         CAR_MAX_ACCELERATION[self.type])

    def brake(self,t) -> None:
        """Frein ou marche arrière, eux aussi limités par la traction."""
        traction = TERRAIN_TRACTION.get(t, 1.0)
        self.speed = max(-CAR_MAX_REVERSE[self.type],
                         self.speed - CAR_REVERSE_ACCEL * traction)

    def turn_left(self) -> None:
        self.angle -= CAR_TURN_SPEED * self._steer_factor()

    def turn_right(self) -> None:
        self.angle += CAR_TURN_SPEED * self._steer_factor() 

    def update_position(self, type_de_case) -> None:
        """Applique les frottements, le dérapage avec seuil, puis déplace la voiture."""
        if type_de_case in TERRAIN_TRACTION:
            # Mémorise le terrain, utilisé par accelerate() et brake() pour la traction
            self.terrain = type_de_case

            terrain_grip = TERRAIN_GRIP[type_de_case]
            friction = 0.01 * TERRAIN_FRICTION[type_de_case]

            # 1) Frottement de l'air : opposé au mouvement, proportionnel à v²
            self.speed -= AIR_DRAG * self.speed * abs(self.speed)

            # 2) Frottement du sol, qui dépend du terrain
            if abs(self.speed) <= friction:
                self.speed = 0.0
            else:
                self.speed -= friction * (1 if self.speed > 0 else -1)

            # Plafond avant et arrière
            self.speed = max(-CAR_MAX_REVERSE[self.type],
                             min(CAR_MAX_ACCELERATION[self.type], self.speed))

            # 3) Dérapage avec seuil de déclenchement
            # Plus court chemin entre l'angle du nez et la direction du mouvement
            diff = (self.angle - self.move_angle + 180) % 360 - 180
            lateral_force = abs(diff) * abs(self.speed)

            if lateral_force < DRIFT_THRESHOLD[type_de_case]:
                # Sous le seuil : les pneus accrochent, la voiture suit son nez
                self.move_angle = self.angle
            else:
                # Au-dessus : la voiture glisse et rattrape lentement sa direction,
                # d'autant plus lentement que le terrain est glissant
                self.move_angle += diff * CAR_GRIP * terrain_grip

            # Garde move_angle entre 0 et 360 pour éviter qu'il grandisse sans fin
            self.move_angle %= 360

            # 4) Déplacement
            rad = math.radians(self.move_angle)
            self.x += self.speed * math.sin(rad)
            self.y -= self.speed * math.cos(rad)

        else:
            # Téléporte la voiture au dernier point de passage validé avec une vitesse nulle
            self.x = self.last_checkpoint_x
            self.y = self.last_checkpoint_y
            self.angle = self.last_checkpoint_angle
            self.move_angle = self.last_checkpoint_angle
            self.speed = 0.0

            
    

    def check_tile(self, tile: RoadTile | None, total_checkpoints: int) -> None:
           """Vérifie le passage sur un checkpoint ou sur la ligne d'arrivée.

            Met à jour le point de sauvegarde de la voiture lorsqu'un nouveau checkpoint est validé,
            et incrémente le compteur de tours à l'arrivée si tous les checkpoints sont franchis.

            Args:
                tile: Case actuelle sous la voiture (None si hors de la grille).
                total_checkpoints: Nombre total de points de passage présents sur le circuit.
            """
           # Ignore la vérification si la voiture sort de la grille
           if tile is None:
               return
   
           
   
           # Valide le checkpoint seulement si son numéro correspond au prochain attendu
           if (
               tile.type == "checkpoint"
               and tile.checkpoint_id == len(self.visited_checkpoints)
           ):
                self.visited_checkpoints.add(tile.checkpoint_id)
                # Enregistre le centre de cette case comme nouveau point de retour
                self.last_checkpoint_x = tile.col * TILE_SIZE + TILE_SIZE // 2
                self.last_checkpoint_y = tile.row * TILE_SIZE + TILE_SIZE // 2
                self.last_checkpoint_angle = self.angle
           # Valide le tour si la voiture franchit l'arrivée après tous les checkpoints
           elif tile.type == "arrivee":
               if total_checkpoints > 0 and len(self.visited_checkpoints) == total_checkpoints:
                   self.laps += 1
                   self.visited_checkpoints.clear()  # Réinitialise pour le tour suivant
   

    def build_sprite(self, type_of_car: str) -> pygame.Surface:  # Crée et renvoie l'image (sprite) de la voiture, dessinée une seule fois puis réutilisée à chaque frame
        colors = {
            "Jaune": (255, 255, 0),
            "Bleu": (0, 120, 255),
            "Rouge": (255, 0, 0),
        }
        color = colors.get(type_of_car, (255, 255, 255))  # Blanc par défaut si nom inconnu

        surf = pygame.Surface((CAR_WIDTH, CAR_HEIGHT), pygame.SRCALPHA)  # Surface vide de 30x50 px, transparente grâce à SRCALPHA (utile pour les coins arrondis et la rotation)
        pygame.draw.rect(surf, color, (0, 0, CAR_WIDTH, CAR_HEIGHT), border_radius=5)  # Dessine sur la surface un rectangle de la couleur choisie avec des coins arrondis de 5 px
        return surf  # Renvoie l'image terminée, que la vue pourra faire tourner et afficher à la position de la voiture


    def get_rotated_sprite(self) -> tuple[pygame.Surface, pygame.Rect]:  # Renvoie l'image de la voiture tournée selon son angle, et le rectangle qui indique où l'afficher
        rotated = pygame.transform.rotate(self.sprite, -self.angle)  # Crée une copie tournée du sprite d'origine (angle en degrés). Le signe "-" inverse le sens car pygame tourne dans le sens anti-horaire
        rect = rotated.get_rect(center=(int(self.x), int(self.y)))  # Crée un rectangle de la taille de l'image tournée, centré sur la position de la voiture (int car pygame veut des pixels entiers)
        return rotated, rect  # Renvoie les deux, pour que la vue fasse : screen.blit(rotated, rect)

