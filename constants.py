# --- Fenêtre et affichage ---
WINDOW_WIDTH = 1024    # Largeur de la fenêtre, en pixels (= GRID_COLS * TILE_SIZE)
WINDOW_HEIGHT = 768    # Hauteur de la fenêtre, en pixels (= GRID_ROWS * TILE_SIZE)
FPS = 60               # Nombre de frames par seconde

# --- Grille du circuit ---
TILE_SIZE = 64         # Côté d'une case, en pixels
GRID_COLS = 16         # Nombre de colonnes de la grille
GRID_ROWS = 12         # Nombre de lignes de la grille

# --- Voiture ---
CAR_ACCELERATION = 0.05   # Vitesse ajoutée à chaque frame quand on accélère
CAR_BRAKE = 0.05          # Vitesse retirée à chaque frame quand on freine
CAR_TURN_SPEED = 3        # Variation de l'angle à chaque frame quand on tourne
CAR_WIDTH = 30            # Largeur de la voiture, en pixels
CAR_HEIGHT = 50           # Longueur de la voiture, en pixels
CAR_GRIP = 1              # Adhérence des pneus (0 = glisse totale, 1 = aucun dérapage)
TERRAIN_GRIP = 1          # Adhérence du terrain (1 = asphalte parfait)

# --- Couleurs de l'interface (RGB, 0 à 255) ---
COLOR_BG = (15, 15, 25)              # Couleur de fond
COLOR_TEXT = (240, 240, 240)         # Couleur du texte
COLOR_ACCENT = (255, 200, 0)         # Couleur de mise en valeur (titres, option sélectionnée)
COLOR_PANEL = (30, 30, 50)           # Couleur de fond des boutons
COLOR_PANEL_BORDER = (60, 60, 100)   # Couleur de la bordure des boutons


# --- États du jeu (nœuds de l'automate) ---
class GameState:
    MENU = "menu"                    # Menu principal
    CHOIX_CIRCUIT = "choix_circuit"  # Liste des circuits
    CHOIX_VOITURES = "choix_voitures"  # Choix des voitures des deux joueurs
    RACING = "racing"                # Course en cours
    PAUSE = "pause"                  # Course suspendue
    FIN_COURSE = "fin_course"        # Course terminée


# --- Options des menus ---
MENU_OPTIONS = ["JOUER", "CHOISIR LE CIRCUIT", "CHOISIR LES VOITURES", "QUITTER"]
MENU_JOUER = 0                  # Index de l'option JOUER
MENU_CHOISIR_CIRCUIT = 1        # Index de l'option CHOISIR LE CIRCUIT
MENU_CHOISIR_VOITURES = 2       # Index de l'option CHOISIR LES VOITURES
MENU_QUITTER = 3                # Index de l'option QUITTER

PAUSE_OPTIONS = ["Continuer", "Menu principal"]
PAUSE_CONTINUER = 0             # Index de l'option Continuer
PAUSE_MENU_PRINCIPAL = 1        # Index de l'option Menu principal


# --- Contenu des choix ---
NUMBER_OF_PLAYERS = 2
CIRCUIT_NAMES = ["Circuit 1", "Circuit 2"]
CAR_NAMES = ["Rouge", "Bleue", "Jaune"]
