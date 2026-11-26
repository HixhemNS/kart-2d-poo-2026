import pygame

from constants import WINDOW_WIDTH, WINDOW_HEIGHT, FPS, GameState
from model.game_model import GameModel
from view.game_view import GameView
from controller.input_handler import InputHandler
from controller.state_machine import StateMachine


class GameController:
    """Contrôleur (C) : lit les événements, applique l'automate et fait tourner la boucle."""

    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()
        self.model = GameModel()
        self.view = GameView(self.screen)
        self.input_handler = InputHandler()
        self.state_machine = StateMachine(self.model, self._build_actions())
        self.running = True

    def _build_actions(self) -> dict:
        """Relie le nom de chaque action de l'automate à une méthode du modèle."""
        m = self.model
        return {
            # MENU
            "menu_up": lambda: m.move_menu(-1),
            "menu_down": lambda: m.move_menu(1),
            "menu_start": m.start_race,
            "open_circuit_choice": m.open_circuit_choice,
            "open_car_choice": m.open_car_choice,
            "quit": self.quit,
            # CHOIX_CIRCUIT
            "circuit_up": lambda: m.move_circuit_choice(-1),
            "circuit_down": lambda: m.move_circuit_choice(1),
            "confirm_circuit": m.confirm_circuit_choice,
            "cancel_circuit": m.cancel_circuit_choice,
            # CHOIX_VOITURES
            "player_up": lambda: m.move_player_cursor(-1),
            "player_down": lambda: m.move_player_cursor(1),
            "car_prev_1": lambda: m.change_car(0, -1),
            "car_next_1": lambda: m.change_car(0, 1),
            "car_prev_2": lambda: m.change_car(1, -1),
            "car_next_2": lambda: m.change_car(1, 1),
            "confirm_cars": m.confirm_car_choice,
            "cancel_cars": m.cancel_car_choice,
            # RACING
            "use_object_1": lambda: m.use_object(0),
            "use_object_2": lambda: m.use_object(1),
            "open_pause": m.reset_pause,
            "end_race": m.end_race,
            # PAUSE
            "pause_up": lambda: m.move_pause(-1),
            "pause_down": lambda: m.move_pause(1),
            "resume": m.reset_pause,
            "back_to_menu": m.reset_pause,
            # FIN_COURSE
            "replay": m.start_race,
        }

    def run(self) -> None:
        """Boucle principale : une itération correspond à une frame."""
        while self.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(FPS)

    def handle_events(self) -> None:
        """Traite la fermeture de la fenêtre et les appuis de touche."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.quit()
            elif event.type == pygame.KEYDOWN:
                self.state_machine.handle_key(event.key)

    def update(self) -> None:
        """Lit la conduite pendant RACING, met à jour le modèle, puis vérifie les transitions automatiques."""
        if self.model.state == GameState.RACING:
            p = self.input_handler.get_inputs()
            self.apply_input(self.model.car1, self.model.car2, p)
            self.model.update()
        self.state_machine.check_automatic()

    def apply_input(self, car1, car2, player_input: dict) -> None:
        """Traduit les actions de conduite en appels de méthodes sur les voitures."""
        if player_input["accelerate_1"]:
            car1.accelerate()
        if player_input["brake_1"]:
            car1.brake()
        if player_input["turn_left_1"]:
            car1.turn_left()
        if player_input["turn_right_1"]:
            car1.turn_right()
        if player_input["accelerate_2"]:
            car2.accelerate()
        if player_input["brake_2"]:
            car2.brake()
        if player_input["turn_left_2"]:
            car2.turn_left()
        if player_input["turn_right_2"]:
            car2.turn_right()

    def render(self) -> None:
        """Demande à la vue de dessiner l'état courant."""
        self.view.draw(self.model)

    def quit(self) -> None:
        """Arrête la boucle principale. main.py ferme ensuite pygame."""
        self.running = False
