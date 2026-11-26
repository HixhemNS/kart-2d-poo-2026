from constants import (
    GameState, GRID_ROWS, GRID_COLS,
    MENU_OPTIONS, MENU_JOUER,
    PAUSE_OPTIONS, PAUSE_CONTINUER,
    CIRCUIT_NAMES, CAR_NAMES, NUMBER_OF_PLAYERS,
)
from model.car import Car
from model.circuit import Circuit
from model.road_tile import RoadTile


def build_grid(circuit_index: int) -> list[list[RoadTile]]:
    """Construit la grille de cases du circuit demandé.

    Le circuit 2 utilise encore la même grille que le circuit 1.
    Il reste à le dessiner (exercice 3 du TP).
    """
    # Une liste de lignes ; chaque ligne contient GRID_COLS cases
    return [[RoadTile(col=col, row=row) for col in range(GRID_COLS)]
            for row in range(GRID_ROWS)]


class GameModel:
    """Modèle (M) : garde l'état du jeu et applique les règles de chaque action.

    Le modèle ne lit pas le clavier et ne dessine rien.
    """

    def __init__(self):
        self.state: str = GameState.MENU       # État courant de l'automate
        self.menu_index: int = MENU_JOUER      # Option surlignée dans MENU
        self.pause_index: int = PAUSE_CONTINUER  # Option surlignée dans PAUSE
        self.circuit_index: int = 0            # Circuit surligné dans CHOIX_CIRCUIT
        self.selected_circuit: int = 0         # Circuit validé, utilisé par la course
        self.car_choice: list[int] = [0] * NUMBER_OF_PLAYERS   # Voiture choisie par J1 et J2
        self.player_cursor: int = 0            # Joueur surligné dans CHOIX_VOITURES
        self._car_backup: list[int] = list(self.car_choice)    # Copie pour annuler avec Échap
        self.circuit: Circuit | None = None
        self.car1: Car | None = None
        self.car2: Car | None = None

    # --- Menu principal ---

    def move_menu(self, delta: int) -> None:
        """Change l'option surlignée dans MENU. delta vaut -1 ou +1."""
        self.menu_index = (self.menu_index + delta) % len(MENU_OPTIONS)

    # --- Choix du circuit ---

    def open_circuit_choice(self) -> None:
        """Surligne le circuit validé quand on entre dans CHOIX_CIRCUIT."""
        self.circuit_index = self.selected_circuit

    def move_circuit_choice(self, delta: int) -> None:
        """Change le circuit surligné. delta vaut -1 ou +1."""
        self.circuit_index = (self.circuit_index + delta) % len(CIRCUIT_NAMES)

    def confirm_circuit_choice(self) -> None:
        """Valide le circuit surligné."""
        self.selected_circuit = self.circuit_index

    def cancel_circuit_choice(self) -> None:
        """Annule le surlignage : le circuit surligné revient au circuit validé."""
        self.circuit_index = self.selected_circuit

    # --- Choix des voitures ---

    def open_car_choice(self) -> None:
        """Sauvegarde les voitures actuelles pour pouvoir les restaurer avec Échap."""
        self._car_backup = list(self.car_choice)
        self.player_cursor = 0

    def move_player_cursor(self, delta: int) -> None:
        """Change le joueur surligné. delta vaut -1 ou +1."""
        self.player_cursor = (self.player_cursor + delta) % NUMBER_OF_PLAYERS

    def change_car(self, player: int, delta: int) -> None:
        """Change la voiture du joueur donné (0 = J1, 1 = J2). delta vaut -1 ou +1."""
        self.car_choice[player] = (self.car_choice[player] + delta) % len(CAR_NAMES)

    def confirm_car_choice(self) -> None:
        """Valide les voitures choisies."""
        self._car_backup = list(self.car_choice)

    def cancel_car_choice(self) -> None:
        """Restaure les voitures sauvegardées à l'ouverture de CHOIX_VOITURES."""
        self.car_choice = list(self._car_backup)

    # --- Course ---

    def start_race(self) -> None:
        """Charge le circuit validé et place les voitures. Sert à JOUER et à REJOUER."""
        self.load_circuit(self.selected_circuit)
        self.pause_index = PAUSE_CONTINUER

    def load_circuit(self, circuit_index: int) -> None:
        """Crée la grille du circuit, puis place les deux voitures."""
        self.circuit = Circuit(grid=build_grid(circuit_index))
        self.spawn_cars()

    def spawn_cars(self) -> None:
        """Place les voitures sur leurs cases de départ (1, 1) et (1, 2)."""
        self.car1 = Car(1, 1)
        self.car2 = Car(1, 2)

    def is_race_finished(self) -> bool:
        """Garde de la transition RACING vers FIN_COURSE.

        Renvoie toujours False : les points de passage et les tours ne sont pas encore codés.
        """
        return False

    def use_object(self, player: int) -> None:
        """Utilise l'objet du joueur donné. Les objets ne sont pas encore codés."""
        pass

    def end_race(self) -> None:
        """Action de la transition vers FIN_COURSE. Rien à faire pour l'instant."""
        pass

    # --- Pause ---

    def move_pause(self, delta: int) -> None:
        """Change l'option surlignée dans PAUSE. delta vaut -1 ou +1."""
        self.pause_index = (self.pause_index + delta) % len(PAUSE_OPTIONS)

    def reset_pause(self) -> None:
        """Remet l'option surlignée de PAUSE sur Continuer."""
        self.pause_index = PAUSE_CONTINUER

    # --- Mise à jour d'une frame ---

    def update(self) -> None:
        """Fait avancer les voitures d'une frame. Ne fait rien hors de la course."""
        if self.state != GameState.RACING or self.circuit is None:
            return
        self.car1.update_position()
        self.car2.update_position()
