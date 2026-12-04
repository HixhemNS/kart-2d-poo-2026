"""Automate du jeu : gère les changements d'écran selon les touches pressées."""

from collections.abc import Callable

import pygame

from constants import (
    MENU_CHOISIR_CIRCUIT,
    MENU_CHOISIR_VOITURES,
    MENU_JOUER,
    MENU_QUITTER,
    PAUSE_CONTINUER,
    PAUSE_MENU_PRINCIPAL,
    GameState,
)
from model.game_model import GameModel


class StateMachine:
    """Machine à états qui gère les écrans du jeu et les touches ponctuelles.

    Chaque écran (menu, choix du circuit, choix des voitures, course, pause,
    fin de course) correspond à un état. Une touche peut déclencher une
    action seule, ou un changement d'état suivi d'une action.

    Attributes:
        model: Modèle du jeu, qui contient l'état courant (model.state).
        actions: Dictionnaire qui associe le nom d'une action à la fonction
            à appeler.
    """

    def __init__(
        self, model: GameModel, actions: dict[str, Callable[[], None]]
    ) -> None:
        """Initialise l'automate.

        Args:
            model: Modèle du jeu à piloter.
            actions: Dictionnaire nom d'action -> fonction à appeler.
        """
        self.model = model
        self.actions = actions

    # --- Outils de transition ---

    def faire(self, action: str) -> None:
        """Exécute une action sans changer d'état.

        Args:
            action: Nom de l'action dans le dictionnaire des actions.
        """
        self.actions[action]()

    def aller_a(self, nouvel_etat: str, action: str) -> None:
        """Change d'état, puis exécute l'action associée à la transition.

        Args:
            nouvel_etat: État vers lequel passer.
            action: Nom de l'action à exécuter après le changement d'état.
        """
        self.model.state = nouvel_etat
        self.actions[action]()

    # --- Aiguillage des touches ---

    def handle_key(self, key: int) -> None:
        """Transmet une touche pressée à la méthode de l'état courant.

        Args:
            key: Code pygame de la touche pressée.
        """
        etat = self.model.state

        if etat == GameState.MENU:
            self.touche_menu(key)
        elif etat == GameState.CHOIX_CIRCUIT:
            self.touche_choix_circuit(key)
        elif etat == GameState.CHOIX_VOITURES:
            self.touche_choix_voitures(key)
        elif etat == GameState.RACING:
            self.touche_course(key)
        elif etat == GameState.PAUSE:
            self.touche_pause(key)
        elif etat == GameState.FIN_COURSE:
            self.touche_fin_course(key)

    # --- Menu principal ---

    def touche_menu(self, key: int) -> None:
        """Gère les touches du menu principal.

        Haut et Bas déplacent la sélection, Entrée valide l'option
        surlignée et Échap quitte le jeu.

        Args:
            key: Code pygame de la touche pressée.
        """
        if key == pygame.K_UP:
            self.faire("menu_up")
        elif key == pygame.K_DOWN:
            self.faire("menu_down")
        elif key == pygame.K_ESCAPE:
            self.faire("quit")
        elif key == pygame.K_RETURN:
            choix = self.model.menu_index
            if choix == MENU_JOUER:
                self.aller_a(GameState.RACING, "menu_start")
            elif choix == MENU_CHOISIR_CIRCUIT:
                self.aller_a(GameState.CHOIX_CIRCUIT, "open_circuit_choice")
            elif choix == MENU_CHOISIR_VOITURES:
                self.aller_a(GameState.CHOIX_VOITURES, "open_car_choice")
            elif choix == MENU_QUITTER:
                self.faire("quit")

    # --- Choix du circuit ---

    def touche_choix_circuit(self, key: int) -> None:
        """Gère les touches de l'écran de choix du circuit.

        Haut et Bas changent le circuit surligné, Entrée le valide et
        Échap annule. Dans les deux cas, on revient au menu principal.

        Args:
            key: Code pygame de la touche pressée.
        """
        if key == pygame.K_UP:
            self.faire("circuit_up")
        elif key == pygame.K_DOWN:
            self.faire("circuit_down")
        elif key == pygame.K_RETURN:
            self.aller_a(GameState.MENU, "confirm_circuit")
        elif key == pygame.K_ESCAPE:
            self.aller_a(GameState.MENU, "cancel_circuit")

    # --- Choix des voitures ---

    def touche_choix_voitures(self, key: int) -> None:
        """Gère les touches de l'écran de choix des voitures.

        Le joueur 1 change de voiture avec Q et D, le joueur 2 avec les
        flèches Gauche et Droite. Entrée valide et Échap annule.

        Args:
            key: Code pygame de la touche pressée.
        """
        if key == pygame.K_q:
            self.faire("car_prev_1")
        elif key == pygame.K_d:
            self.faire("car_next_1")
        elif key == pygame.K_LEFT:
            self.faire("car_prev_2")
        elif key == pygame.K_RIGHT:
            self.faire("car_next_2")
        elif key == pygame.K_RETURN:
            self.aller_a(GameState.MENU, "confirm_cars")
        elif key == pygame.K_ESCAPE:
            self.aller_a(GameState.MENU, "cancel_cars")

    # --- Course ---

    def touche_course(self, key: int) -> None:
        """Gère les touches ponctuelles pendant la course.

        Seule la mise en pause (Échap) est gérée ici. La conduite, qui
        dépend des touches maintenues, est lue par InputHandler.

        Args:
            key: Code pygame de la touche pressée.
        """
        if key == pygame.K_ESCAPE:
            self.aller_a(GameState.PAUSE, "open_pause")

    # --- Menu pause ---

    def touche_pause(self, key: int) -> None:
        """Gère les touches du menu pause.

        Haut et Bas déplacent la sélection, Entrée valide l'option
        surlignée et Échap reprend la course.

        Args:
            key: Code pygame de la touche pressée.
        """
        if key == pygame.K_UP:
            self.faire("pause_up")
        elif key == pygame.K_DOWN:
            self.faire("pause_down")
        elif key == pygame.K_ESCAPE:
            self.aller_a(GameState.RACING, "resume")
        elif key == pygame.K_RETURN:
            choix = self.model.pause_index
            if choix == PAUSE_CONTINUER:
                self.aller_a(GameState.RACING, "resume")
            elif choix == PAUSE_MENU_PRINCIPAL:
                self.aller_a(GameState.MENU, "back_to_menu")

    # --- Fin de course ---

    def touche_fin_course(self, key: int) -> None:
        """Gère les touches de l'écran de fin de course.

        Entrée ramène au menu principal et R relance une course.

        Args:
            key: Code pygame de la touche pressée.
        """
        if key == pygame.K_RETURN:
            self.aller_a(GameState.MENU, "back_to_menu")
        elif key == pygame.K_r:
            self.aller_a(GameState.RACING, "replay")

    # --- Transitions automatiques ---

    def check_automatic(self) -> None:
        """Vérifie les transitions qui ne dépendent d'aucune touche.

        Appelée à chaque frame : si la course est terminée, passe à
        l'écran de fin de course.
        """
        if (
            self.model.state == GameState.RACING
            and self.model.is_race_finished()
        ):
            self.aller_a(GameState.FIN_COURSE, "end_race")