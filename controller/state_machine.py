from dataclasses import dataclass
from typing import Callable, Optional

import pygame

from constants import (
    GameState,
    MENU_JOUER, MENU_CHOISIR_CIRCUIT, MENU_CHOISIR_VOITURES, MENU_QUITTER,
    PAUSE_CONTINUER, PAUSE_MENU_PRINCIPAL,
)
from model.game_model import GameModel


@dataclass(frozen=True)
class Transition:
    """Une flèche de l'automate.

    source : état de départ.
    keys : touches qui déclenchent la transition. Une liste vide désigne une transition automatique.
    target : état d'arrivée. None signifie que l'état ne change pas.
    action : nom de l'action exécutée (voir GameController._build_actions).
    guard : condition supplémentaire. None signifie que la condition est toujours vraie.
    """
    source: str
    keys: tuple
    target: Optional[str]
    action: str
    guard: Optional[Callable[[GameModel], bool]] = None


# Table des transitions. Pour un même état et une même touche,
# la première transition dont la garde est vraie est exécutée.
TRANSITIONS: list[Transition] = [

    # --- MENU ---
    Transition(GameState.MENU, (pygame.K_UP,), GameState.MENU, "menu_up"),
    Transition(GameState.MENU, (pygame.K_DOWN,), GameState.MENU, "menu_down"),
    Transition(GameState.MENU, (pygame.K_RETURN,), GameState.RACING, "menu_start",
               lambda m: m.menu_index == MENU_JOUER),
    Transition(GameState.MENU, (pygame.K_RETURN,), GameState.CHOIX_CIRCUIT, "open_circuit_choice",
               lambda m: m.menu_index == MENU_CHOISIR_CIRCUIT),
    Transition(GameState.MENU, (pygame.K_RETURN,), GameState.CHOIX_VOITURES, "open_car_choice",
               lambda m: m.menu_index == MENU_CHOISIR_VOITURES),
    Transition(GameState.MENU, (pygame.K_RETURN,), None, "quit",
               lambda m: m.menu_index == MENU_QUITTER),
    Transition(GameState.MENU, (pygame.K_ESCAPE,), None, "quit"),

    # --- CHOIX_CIRCUIT ---
    Transition(GameState.CHOIX_CIRCUIT, (pygame.K_UP,), GameState.CHOIX_CIRCUIT, "circuit_up"),
    Transition(GameState.CHOIX_CIRCUIT, (pygame.K_DOWN,), GameState.CHOIX_CIRCUIT, "circuit_down"),
    Transition(GameState.CHOIX_CIRCUIT, (pygame.K_RETURN,), GameState.MENU, "confirm_circuit"),
    Transition(GameState.CHOIX_CIRCUIT, (pygame.K_ESCAPE,), GameState.MENU, "cancel_circuit"),

    # --- CHOIX_VOITURES ---
    Transition(GameState.CHOIX_VOITURES, (pygame.K_UP,), GameState.CHOIX_VOITURES, "player_up"),
    Transition(GameState.CHOIX_VOITURES, (pygame.K_DOWN,), GameState.CHOIX_VOITURES, "player_down"),
    Transition(GameState.CHOIX_VOITURES, (pygame.K_q,), GameState.CHOIX_VOITURES, "car_prev_1"),
    Transition(GameState.CHOIX_VOITURES, (pygame.K_d,), GameState.CHOIX_VOITURES, "car_next_1"),
    Transition(GameState.CHOIX_VOITURES, (pygame.K_LEFT,), GameState.CHOIX_VOITURES, "car_prev_2"),
    Transition(GameState.CHOIX_VOITURES, (pygame.K_RIGHT,), GameState.CHOIX_VOITURES, "car_next_2"),
    Transition(GameState.CHOIX_VOITURES, (pygame.K_RETURN,), GameState.MENU, "confirm_cars"),
    Transition(GameState.CHOIX_VOITURES, (pygame.K_ESCAPE,), GameState.MENU, "cancel_cars"),

    # --- RACING ---
    # La conduite (Z/W/S/Q/A/D et flèches) n'est pas ici : elle est lue en continu dans InputHandler.
    Transition(GameState.RACING, (pygame.K_SPACE,), GameState.RACING, "use_object_1"),
    Transition(GameState.RACING, (pygame.K_RETURN,), GameState.RACING, "use_object_2"),
    Transition(GameState.RACING, (pygame.K_ESCAPE,), GameState.PAUSE, "open_pause"),
    # Transition automatique (pas de touche) : vérifiée à chaque frame
    Transition(GameState.RACING, (), GameState.FIN_COURSE, "end_race",
               lambda m: m.is_race_finished()),

    # --- PAUSE ---
    Transition(GameState.PAUSE, (pygame.K_UP,), GameState.PAUSE, "pause_up"),
    Transition(GameState.PAUSE, (pygame.K_DOWN,), GameState.PAUSE, "pause_down"),
    Transition(GameState.PAUSE, (pygame.K_ESCAPE,), GameState.RACING, "resume"),
    Transition(GameState.PAUSE, (pygame.K_RETURN,), GameState.RACING, "resume",
               lambda m: m.pause_index == PAUSE_CONTINUER),
    Transition(GameState.PAUSE, (pygame.K_RETURN,), GameState.MENU, "back_to_menu",
               lambda m: m.pause_index == PAUSE_MENU_PRINCIPAL),

    # --- FIN_COURSE ---
    Transition(GameState.FIN_COURSE, (pygame.K_RETURN,), GameState.MENU, "back_to_menu"),
    Transition(GameState.FIN_COURSE, (pygame.K_r,), GameState.RACING, "replay"),
]


class StateMachine:
    """Automate du jeu : trouve la transition qui correspond à l'état courant et à l'événement."""

    def __init__(self, model: GameModel, actions: dict[str, Callable[[], None]]):
        self.model = model          # Modèle dont on lit et modifie l'état
        self.actions = actions      # Dictionnaire : nom d'action -> fonction à appeler

    def handle_key(self, key: int) -> None:
        """Exécute la première transition valide pour cette touche. Sinon, ne fait rien."""
        for t in TRANSITIONS:
            if t.source != self.model.state or key not in t.keys:
                continue
            if t.guard is not None and not t.guard(self.model):
                continue
            self._fire(t)
            return

    def check_automatic(self) -> None:
        """Exécute la première transition automatique de l'état courant dont la garde est vraie."""
        for t in TRANSITIONS:
            if t.keys or t.source != self.model.state:
                continue
            if t.guard is None or t.guard(self.model):
                self._fire(t)
                return

    def _fire(self, t: Transition) -> None:
        """Change l'état courant, puis exécute l'action de la transition."""
        if t.target is not None:
            self.model.state = t.target
        self.actions[t.action]()
