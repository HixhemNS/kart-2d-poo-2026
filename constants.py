# =============================================================================
# constants.py
# Regroupe toutes les valeurs fixes du jeu au même endroit.
# Convention Python (PEP 8) : les constantes s'écrivent en MAJUSCULES.
# =============================================================================


# --- Fenêtre et affichage ---

WINDOW_WIDTH = 1024   # Largeur de la fenêtre pygame, en pixels (= GRID_COLS * TILE_SIZE)
WINDOW_HEIGHT = 768   # Hauteur de la fenêtre pygame, en pixels (= GRID_ROWS * TILE_SIZE)
FPS = 60# Images par seconde : la boucle de jeu s'exécute 60 fois par seconde


# --- Grille du circuit ---

TILE_SIZE = 64        # Côté d'une case du circuit, en pixels (une case = 64 x 64 px)
GRID_COLS = 16        # Nombre de colonnes de la grille (16 * 64 = 1024 px de large)
GRID_ROWS = 12 # Nombre de lignes de la grille (12 * 64 = 768 px de haut)


# --- Voiture ---

CAR_ACCELERATION = 0.05   # Vitesse ajoutée à chaque frame quand on accélère (px/frame par frame)
CAR_BRAKE = 0.05
CAR_TURN_SPEED = 3
CAR_WIDTH = 30     # Largeur de la voiture, en pixels
CAR_HEIGHT = 50           # Longueur de la voiture, en pixels (plus long que large : dessinée verticalement)


# --- États du jeu ---

class GameState:          # Classe servant uniquement à nommer les différents états du jeu
    MENU = "menu"  # État : le joueur est dans le menu de navigation
    RACING = "racing"     # État : une course est en cours


# --- Couleurs de l'interface (format RGB : rouge, vert, bleu, chaque valeur de 0 à 255) ---

COLOR_BG = (15, 15, 25)# Couleur de fond : presque noir, légèrement bleuté
COLOR_TEXT = (240, 240, 240)         # Couleur du texte : presque blanc
COLOR_ACCENT = (255, 200, 0)  # Couleur de mise en valeur : jaune doré (titres, option sélectionnée)
COLOR_PANEL = (30, 30, 50)           # Couleur de fond des panneaux (boutons, encadrés)
COLOR_PANEL_BORDER = (60, 60, 100)   # Couleur de la bordure des panneaux, un peu plus claire que le fond


CAR_GRIP = 1     # Adhérence des pneus (0 = glisse totale, 1 = aucun dérapage)
TERRAIN_GRIP = 1  # Adhérence du terrain (1 = asphalte parfait, plus bas = plus glissant)
