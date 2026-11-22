from constants import GameState, GRID_ROWS, GRID_COLS  # Importe les états du jeu (MENU, RACING) et la taille de la grille (12 lignes, 16 colonnes)
from model.car import Car  # Classe de la voiture
from model.circuit import Circuit  # Classe du circuit (la grille de cases)
from model.road_tile import RoadTile  # Classe d'une case de route


class GameModel:  # Modèle principal du jeu (le "M" du MVC) : il contient tout l'état de la partie (état, circuit, voiture)

    def __init__(self):  # Constructeur : crée un modèle vide, au départ dans le menu
        self.state: str = GameState.MENU  # État actuel du jeu. On commence dans le menu
        self.circuit: Circuit | None = None  # Le circuit n'existe pas encore (None) : il sera créé quand on lance une course
        self.car1: Car | None = None  # Pas encore de voiture non plus

    def load_circuit(self) -> None:  # Construit le circuit (ici, une grille remplie uniquement de route) puis place la voiture
        grid = [[RoadTile(col=col_idx, row=row_idx)
                for row_idx in range(GRID_COLS)] for col_idx in range(GRID_ROWS)]  # Crée la grille 2D avec une compréhension de liste imbriquée (⚠️ noms de variables inversés, voir plus bas)
        self.circuit = Circuit(grid=grid)  # Crée l'objet Circuit à partir de cette grille
        self.spawn_car()  # Fait apparaître la voiture sur le circuit

    def spawn_car(self) -> None:  # Crée la voiture à sa position de départ
        self.car1 = Car(1, 1)  # Nouvelle voiture placée en (1, 1). Vérifie dans car.py s'il s'agit de pixels ou de cases
        self.car2 = Car(1, 2)

    def update(self) -> None:  # Met à jour le jeu d'une frame (appelée 60 fois par seconde par le contrôleur)
        if self.state != GameState.RACING or self.circuit is None:  # Si on n'est pas en course, ou si aucun circuit n'est chargé…
            return  # …on ne fait rien (par exemple, la voiture ne bouge pas pendant le menu)
        self.car1.update_position()  # Sinon, on fait avancer la voiture selon sa vitesse et sa direction
        self.car2.update_position()
