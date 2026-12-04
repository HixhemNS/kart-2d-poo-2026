"""Contrôleur principal du jeu : boucle de jeu, entrées clavier et lien modèle-vue."""

import sys

import pygame

from constants import FPS, WINDOW_HEIGHT, WINDOW_WIDTH, GameState
from controller.input_handler import InputHandler
from controller.state_machine import StateMachine
from model.game_model import GameModel
from view.game_view import GameView


class GameController:
    """Contrôleur principal (le « C » du MVC).

    Fait tourner la boucle de jeu : il lit les entrées du clavier, met à
    jour le modèle, puis demande à la vue de dessiner le nouvel état.

    Attributes:
        screen: Surface de la fenêtre du jeu.
        clock: Horloge qui limite le nombre d'images par seconde.
        model: Modèle contenant l'état de la partie.
        view: Vue chargée de dessiner le modèle.
        input_handler: Lecteur des touches enfoncées par les joueurs.
        state_machine: Automate qui gère les transitions entre les écrans.
        running: Indique si la boucle principale doit continuer.
    """

    def __init__(self) -> None:
        """Ouvre la fenêtre et crée le modèle, la vue et l'automate."""
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()
        self.model = GameModel()
        self.view = GameView(self.screen)
        self.input_handler = InputHandler()
        self.state_machine = StateMachine(self.model, self._build_actions())
        self.running = True

    def _build_actions(self) -> dict:
        """Associe le nom de chaque action de l'automate à une fonction.

        Returns:
            Un dictionnaire {nom de l'action: fonction à appeler}.
        """
        m = self.model
        return {
            # Menu principal
            "menu_up": lambda: m.move_menu(-1),
            "menu_down": lambda: m.move_menu(1),
            "menu_start": m.start_race,
            "open_circuit_choice": m.open_circuit_choice,
            "open_car_choice": m.open_car_choice,
            "quit": self.quit,
            # Choix du circuit
            "circuit_up": lambda: m.move_circuit_choice(-1),
            "circuit_down": lambda: m.move_circuit_choice(1),
            "confirm_circuit": m.confirm_circuit_choice,
            "cancel_circuit": m.cancel_circuit_choice,
            # Choix des voitures
            "car_prev_1": lambda: m.change_car(0, -1),
            "car_next_1": lambda: m.change_car(0, 1),
            "car_prev_2": lambda: m.change_car(1, -1),
            "car_next_2": lambda: m.change_car(1, 1),
            "confirm_cars": m.confirm_car_choice,
            "cancel_cars": m.cancel_car_choice,
            # Course
            "open_pause": m.reset_pause,
            "end_race": m.end_race,
            # Pause
            "pause_up": lambda: m.move_pause(-1),
            "pause_down": lambda: m.move_pause(1),
            "resume": m.reset_pause,
            "back_to_menu": m.reset_pause,
            # Fin de course
            "replay": m.start_race,
        }

    def run(self) -> None:
        """Exécute la boucle principale du jeu.

        Chaque tour de boucle correspond à une image : traitement des
        événements, mise à jour du jeu, affichage, puis attente pour
        respecter FPS images par seconde.
        """
        while self.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(FPS)

    def handle_events(self) -> None:
        """Traite les événements ponctuels : fermeture de la fenêtre et appuis sur une touche."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.quit()
            elif event.type == pygame.KEYDOWN:
                self.handle_keydown(event.key)

    def handle_keydown(self, key: int) -> None:
        """Transmet une touche pressée à l'automate.

        Args:
            key: Code pygame de la touche pressée.
        """
        self.state_machine.handle_key(key)

    def update(self) -> None:
        """Met à jour le jeu pour une image.

        Pendant la course, applique les commandes des joueurs et déplace
        les voitures selon le terrain sous elles. Vérifie ensuite les
        transitions automatiques de l'automate (par exemple la fin de course).
        """
        if self.model.state == GameState.RACING:
            p12_input = self.input_handler.get_inputs()
            car1 = self.model.car1
            car2 = self.model.car2
            le_circuit = self.model.circuit
            la_case1 = le_circuit.get_tile_at_pixel(px=car1.x, py=car1.y)
            la_case2 = le_circuit.get_tile_at_pixel(px=car2.x, py=car2.y)
            # Hors de la grille, la voiture est considérée sur du vide
            terrain1 = la_case1.type if la_case1 is not None else "vide"
            terrain2 = la_case2.type if la_case2 is not None else "vide"
            self.apply_input(car1, car2, p12_input, terrain1, terrain2)
            self.model.update(terrain1, terrain2)
        self.state_machine.check_automatic()

    def apply_input(
        self,
        car1,
        car2,
        player_input: dict[str, bool],
        t1: str,
        t2: str,
    ) -> None:
        """Applique les commandes clavier des deux joueurs à leurs voitures.

        Args:
            car1: Voiture du joueur 1.
            car2: Voiture du joueur 2.
            player_input: État de chaque commande (True si la touche est enfoncée).
            t1: Type de terrain sous la voiture du joueur 1.
            t2: Type de terrain sous la voiture du joueur 2.
        """
        if player_input["accelerate_1"]:
            car1.accelerate(t1)
        if player_input["brake_1"]:
            car1.brake(t1)
        if player_input["turn_left_1"]:
            car1.turn_left()
        if player_input["turn_right_1"]:
            car1.turn_right()

        if player_input["accelerate_2"]:
            car2.accelerate(t2)
        if player_input["brake_2"]:
            car2.brake(t2)
        if player_input["turn_left_2"]:
            car2.turn_left()
        if player_input["turn_right_2"]:
            car2.turn_right()

    def render(self) -> None:
        """Demande à la vue de dessiner l'état actuel du modèle."""
        self.view.draw(self.model)

    def quit(self) -> None:
        """Ferme la fenêtre pygame et arrête le programme."""
        self.running = False
        pygame.quit()
        sys.exit()