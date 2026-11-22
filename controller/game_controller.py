import pygame  # Bibliothèque du jeu : fenêtre, horloge, clavier, événements
import sys  # Module système, utilisé ici pour arrêter complètement le programme avec sys.exit()
from constants import (  # Importe plusieurs constantes depuis constants.py (les parenthèses permettent d'écrire l'import sur plusieurs lignes)
    WINDOW_WIDTH, WINDOW_HEIGHT, FPS,  # Taille de la fenêtre (1024x768) et nombre d'images par seconde (60)
    GameState  # États possibles du jeu (MENU, RACING)
)
from model.game_model import GameModel  # Le modèle (M) : contient l'état de la partie (circuit, voiture…)
from view.game_view import GameView  # La vue (V) : dessine le modèle à l'écran
from controller.input_handler import InputHandler  # Traduit les touches du clavier en actions ("accelerate", "brake"…)


class GameController:  # Le contrôleur (C) du MVC : il fait tourner le jeu, lit les entrées du joueur et fait le lien entre le modèle et la vue

    def __init__(self):  # Constructeur : prépare tout ce qu'il faut pour lancer le jeu
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))  # Ouvre la fenêtre du jeu (1024x768) et garde la surface sur laquelle on dessinera
        self.clock = pygame.time.Clock()  # Horloge qui sert à limiter la vitesse de la boucle à FPS images par seconde
        self.model = GameModel()  # Crée le modèle du jeu (au départ dans l'état MENU, sans circuit ni voiture)
        self.view = GameView(self.screen)  # Crée la vue en lui donnant l'écran sur lequel dessiner
        self.input_handler = InputHandler()  # Crée le gestionnaire des touches du clavier
        self.running = True  # Indique si le jeu doit continuer à tourner. Passer à False arrête la boucle principale

    def run(self) -> None:  # Boucle principale du jeu : tourne tant que self.running vaut True
        while self.running:  # Chaque tour de boucle correspond à une frame (une image)
            self.handle_events()  # 1. Traite les événements ponctuels (fermeture de la fenêtre, appui sur une touche)
            self.update()  # 2. Met à jour la logique du jeu (entrées continues, déplacement de la voiture)
            self.render()  # 3. Dessine le nouvel état du jeu à l'écran
            self.clock.tick(FPS)  # 4. Attend le temps qu'il faut pour ne pas dépasser 60 frames par seconde

    def handle_events(self) -> None:  # Parcourt tous les événements reçus depuis la frame précédente
        for event in pygame.event.get():  # Récupère et vide la file d'événements de pygame (clics, touches, fermeture…)
            if event.type == pygame.QUIT:  # Si le joueur a cliqué sur la croix de la fenêtre…
                self.quit()  # …on quitte le jeu

            elif event.type == pygame.KEYDOWN:  # Si une touche vient d'être enfoncée (une seule fois par appui, contrairement à get_pressed)…
                self.handle_keydown(event.key)  # …on traite cette touche selon l'état du jeu

    def handle_keydown(self, key: int) -> None:  # Choisit quoi faire d'un appui de touche selon l'état actuel du jeu

        state = self.model.state  # Récupère l'état actuel (MENU ou RACING)

        if state == GameState.MENU:  # Si on est dans le menu…
            self.handle_menu_key(key)  # …on traite la touche comme une commande du menu

    def handle_menu_key(self, key: int) -> None:  # Gère les touches quand on est dans le menu
        if key == pygame.K_RETURN:  # Touche Entrée : lancer la course
            self.model.load_circuit()  # Construit le circuit et fait apparaître la voiture
            self.model.state = GameState.RACING  # Passe en mode course : update() fera maintenant bouger la voiture
        elif key == pygame.K_ESCAPE:  # Touche Échap : quitter le jeu depuis le menu
            self.quit()  # Ferme le jeu

    def update(self) -> None:  # Met à jour la partie d'une frame
        if self.model.state != GameState.RACING:  # Si on n'est pas en course (par exemple dans le menu)…
            return  # …il n'y a rien à mettre à jour

        p12_input = self.input_handler.get_inputs()  # Lit les touches actuellement enfoncées, ex. {"accelerate": True, "brake": False, ...}
        car1 = self.model.car1  # Récupère la voiture du joueur
        car2 = self.model.car2
        self.apply_input(car1,car2 , p12_input)  # Applique les actions du joueur à la voiture (accélérer, tourner…)
        self.model.update()  # Fait avancer la simulation : la voiture se déplace selon sa vitesse et son angle

    def apply_input(self, car1,car2, player_input) -> None:  # Traduit les actions demandées par le joueur en appels de méthodes sur sa voiture
        if player_input['accelerate_1']:  # Si la touche pour avancer est enfoncée…
            car1.accelerate()  # …la voiture accélère vers l'avant
        if player_input['brake_1']:  # Si la touche pour reculer est enfoncée…
            car1.brake()  # …la voiture freine, puis recule une fois arrêtée
        if player_input['turn_left_1']:  # Si la touche pour tourner à gauche est enfoncée…
            car1.turn_left()  # …la voiture tourne à gauche
        if player_input['turn_right_1']:  # Si la touche pour tourner à droite est enfoncée…
            car1.turn_right()  # …la voiture tourne à droite
        if player_input['accelerate_2']:  
            car2.accelerate()  
        if player_input['brake_2']:  
            car2.brake()  
        if player_input['turn_left_2']: 
            car2.turn_left()  
        if player_input['turn_right_2']:  
            car2.turn_right()  

    def render(self) -> None:  # Affiche l'état actuel du jeu
        self.view.draw(self.model)  # Demande à la vue de dessiner le modèle (le contrôleur ne dessine rien lui-même)

    def quit(self) -> None:  # Arrête proprement le jeu
        self.running = False  # Arrête la boucle principale
        pygame.quit()  # Ferme la fenêtre et libère les ressources de pygame
        sys.exit()  # Termine immédiatement le programme Python
