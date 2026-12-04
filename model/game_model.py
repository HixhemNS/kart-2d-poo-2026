"""Modèle principal du jeu : état de la partie, menus, circuit et voitures."""

from constants import (
    CAR_NAMES,
    CIRCUIT_NAMES,
    CIRCUITS,
    GRID_COLS,
    GRID_ROWS,
    LEGENDE,
    MENU_JOUER,
    MENU_OPTIONS,
    NUMBER_OF_PLAYERS,
    PAUSE_CONTINUER,
    PAUSE_OPTIONS,
    TOTAL_LAPS,
    GameState,
)
from model.car import Car
from model.circuit import Circuit
from model.road_tile import RoadTile


class GameModel:
    """Modèle principal du jeu (le « M » du MVC).

    Contient tout l'état de la partie : l'état courant de l'automate,
    les sélections dans les menus, le circuit et les deux voitures.

    Attributes:
        state: État actuel du jeu (menu, course, pause, etc.).
        menu_index: Option surlignée dans le menu principal.
        pause_index: Option surlignée dans le menu pause.
        circuit_index: Circuit surligné dans l'écran de choix du circuit.
        selected_circuit: Circuit validé, utilisé pour la course.
        car_choice: Voiture choisie par chaque joueur (indice dans CAR_NAMES).
        player_cursor: Joueur dont on modifie la voiture dans le menu.
        circuit: Circuit en cours, ou None tant qu'aucune course n'est lancée.
        car1: Voiture du joueur 1, ou None avant la course.
        car2: Voiture du joueur 2, ou None avant la course.
        winner: Numéro du gagnant (1 = J1, 2 = J2), ou None.
    """

    def __init__(self) -> None:
        """Initialise un modèle vide, placé dans le menu principal."""
        self.state: str = GameState.MENU
        self.menu_index: int = MENU_JOUER
        self.pause_index: int = PAUSE_CONTINUER
        self.circuit_index: int = 0
        self.selected_circuit: int = 0
        self.car_choice: list[int] = [0] * NUMBER_OF_PLAYERS
        # Copie des choix de voitures, restaurée si le joueur annule
        self._car_backup: list[int] = list(self.car_choice)
        self.player_cursor: int = 0
        self.circuit: Circuit | None = None
        self.car1: Car | None = None
        self.car2: Car | None = None
        self.winner: int | None = None

    # --- Menu principal ---

    def move_menu(self, delta: int) -> None:
        """Déplace la sélection dans le menu principal.

        Args:
            delta: Décalage de la sélection (-1 pour monter, +1 pour descendre).
        """
        self.menu_index = (self.menu_index + delta) % len(MENU_OPTIONS)

    # --- Choix du circuit ---

    def open_circuit_choice(self) -> None:
        """Surligne le circuit déjà validé à l'ouverture du choix du circuit."""
        self.circuit_index = self.selected_circuit

    def move_circuit_choice(self, delta: int) -> None:
        """Déplace la sélection dans la liste des circuits.

        Args:
            delta: Décalage de la sélection (-1 ou +1).
        """
        self.circuit_index = (self.circuit_index + delta) % len(CIRCUIT_NAMES)

    def confirm_circuit_choice(self) -> None:
        """Valide le circuit actuellement surligné."""
        self.selected_circuit = self.circuit_index

    def cancel_circuit_choice(self) -> None:
        """Annule la sélection et revient au circuit déjà validé."""
        self.circuit_index = self.selected_circuit

    # --- Choix des voitures ---

    def open_car_choice(self) -> None:
        """Sauvegarde les voitures actuelles à l'ouverture du choix des voitures.

        Cette sauvegarde permet de restaurer les choix si le joueur annule.
        """
        self._car_backup = list(self.car_choice)
        self.player_cursor = 0

    def change_car(self, player: int, delta: int) -> None:
        """Change la voiture d'un joueur.

        Args:
            player: Indice du joueur (0 = J1, 1 = J2).
            delta: Décalage dans la liste des voitures (-1 ou +1).
        """
        self.car_choice[player] = (
            (self.car_choice[player] + delta) % len(CAR_NAMES)
        )

    def confirm_car_choice(self) -> None:
        """Valide les voitures choisies par les deux joueurs."""
        self._car_backup = list(self.car_choice)

    def cancel_car_choice(self) -> None:
        """Restaure les voitures sauvegardées à l'ouverture du menu."""
        self.car_choice = list(self._car_backup)

    # --- Course ---

    def start_race(self) -> None:
        """Lance une course sur le circuit validé.

        Utilisée à la fois pour « Jouer » et pour « Rejouer » : réinitialise
        le gagnant, charge le circuit et replace les voitures.
        """
        self.winner = None
        self.load_circuit(CIRCUIT_NAMES[self.selected_circuit])
        self.pause_index = PAUSE_CONTINUER

    def load_circuit(self, circuit_name: str) -> None:
        """Construit le circuit à partir de son nom, puis place les voitures.

        Args:
            circuit_name: Nom du circuit (par exemple « circuit 1 »).
        """
        if circuit_name == "circuit 1":
            circuit = CIRCUITS[0]
        elif circuit_name == "circuit 2":
            circuit = CIRCUITS[1]
        elif circuit_name == "circuit 3":
            circuit = CIRCUITS[2]
        elif circuit_name == "circuit 4":
            circuit = CIRCUITS[3]
        else:
            circuit = CIRCUITS[4]

        # Convertit chaque caractère de la carte en case du type correspondant
        grid = [[RoadTile(col=col_idx, row=row_idx,
                          type=LEGENDE[circuit[row_idx][col_idx]])
                 for col_idx in range(GRID_COLS)]
                for row_idx in range(GRID_ROWS)]
        self.circuit = Circuit(grid=grid)
        self.spawn_car()

    def spawn_car(self) -> None:
        """Place les deux voitures sur leurs blocs de départ."""
        (col1, row1), (col2, row2) = self.circuit.get_start_positions()

        self.car1 = Car(col1, row1, CAR_NAMES[self.car_choice[0]])
        self.car2 = Car(col2, row2, CAR_NAMES[self.car_choice[1]])

    def is_race_finished(self) -> bool:
        """Indique si la course est terminée et enregistre le gagnant.

        La course se termine dès qu'un joueur atteint TOTAL_LAPS tours.

        Returns:
            True si un joueur a gagné, False sinon.
        """
        if self.car1 is not None and self.car1.laps >= TOTAL_LAPS:
            self.winner = 1
            return True

        if self.car2 is not None and self.car2.laps >= TOTAL_LAPS:
            self.winner = 2
            return True

        return False

    def end_race(self) -> None:
        """Action exécutée lors du passage à l'écran de fin de course.

        Aucune action n'est nécessaire pour l'instant.
        """
        pass

    # --- Pause ---

    def move_pause(self, delta: int) -> None:
        """Déplace la sélection dans le menu pause.

        Args:
            delta: Décalage de la sélection (-1 ou +1).
        """
        self.pause_index = (self.pause_index + delta) % len(PAUSE_OPTIONS)

    def reset_pause(self) -> None:
        """Replace la sélection du menu pause sur « Continuer »."""
        self.pause_index = PAUSE_CONTINUER

    # --- Mise à jour d'une frame ---

    def update(self, type_de_la_case1: str, type_de_la_case2: str) -> None:
        """Met à jour les voitures pour une frame de course.

        Déplace chaque voiture selon le terrain sous elle, puis vérifie
        le passage sur les points de passage et la ligne d'arrivée.

        Args:
            type_de_la_case1: Type de terrain sous la voiture du joueur 1.
            type_de_la_case2: Type de terrain sous la voiture du joueur 2.
        """
        if self.state != GameState.RACING or self.circuit is None:
            return

        self.car1.update_position(type_de_la_case1)
        self.car2.update_position(type_de_la_case2)

        tile1 = self.circuit.get_tile_at_pixel(self.car1.x, self.car1.y)
        tile2 = self.circuit.get_tile_at_pixel(self.car2.x, self.car2.y)

        self.car1.check_tile(tile1, self.circuit.total_checkpoints)
        self.car2.check_tile(tile2, self.circuit.total_checkpoints)