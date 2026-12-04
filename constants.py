"""Constantes du jeu : affichage, physique des voitures, terrains, circuits et menus."""

# --- Grille et affichage ---

TILE_SIZE = 64
GRID_COLS = 16
GRID_ROWS = 12

WINDOW_WIDTH = 1024
WINDOW_HEIGHT = 768
FPS = 60


# --- Règles de course ---

TOTAL_LAPS = 3
NUMBER_OF_PLAYERS = 2


# --- Voitures : dimensions et vitesses ---

CAR_WIDTH = 30
CAR_HEIGHT = 50

# Vitesse maximale en marche avant de chaque voiture, en pixels par frame
CAR_MAX_ACCELERATION = {
    "tesla": 5,
    "ford": 3,
    "bugatti": 8,
}

# Vitesse maximale en marche arrière de chaque voiture, en pixels par frame
CAR_MAX_REVERSE = {
    "tesla": 1.5,
    "ford": 1.4,
    "bugatti": 1.6,
}

# Gain de vitesse par frame quand on accélère
CAR_ACCELERATION = 0.12
# Perte de vitesse par frame quand on freine ou recule
CAR_REVERSE_ACCEL = 0.15


# --- Voitures : direction et résistances ---

# Vitesse à partir de laquelle le braquage est maximal
TURN_FULL_SPEED = 1.8
# Rotation en degrés par frame à braquage maximal
CAR_TURN_SPEED = 3.0
# Coefficient du frottement de l'air (proportionnel à la vitesse au carré)
AIR_DRAG = 0.0015
# Multiplicateur du frottement du sol pendant un dérapage
DRIFT_FRICTION_MULT = 2.5


# --- Terrains : traction, frottement et dérapage ---

# Efficacité de l'accélération et du freinage sur chaque terrain.
# Le vide est absent : une case absente de ce dictionnaire n'est pas roulable.
TERRAIN_TRACTION = {
    "route": 1.00,
    "terre": 0.65,
    "herbe": 0.45,
    "glace": 0.18,
    "checkpoint": 1.00,
    "arrivee": 1.00,
    "boost": 1.00,
    "depart_1": 1.0,
    "depart_2": 1.0,
}

# Frottement du sol, multiplié par 0.01 dans car.py.
# Une valeur positive ralentit la voiture, une valeur négative l'accélère.
TERRAIN_FRICTION = {
    "route": 1.0,
    "terre": 2.2,
    "herbe": 3.2,
    "glace": 0.2,
    "vide": 0.0,
    "checkpoint": 1.0,
    "arrivee": 1.0,
    "boost": -8.0,
    "depart_1": 1.0,
    "depart_2": 1.0,
}

# Pendant un dérapage, la trajectoire se réaligne sur l'orientation
# à un rythme égal à CAR_GRIP * TERRAIN_GRIP[terrain].
CAR_GRIP = 0.45

TERRAIN_GRIP = {
    "route": 1.00,
    "terre": 0.65,
    "herbe": 0.42,
    "glace": 0.16,
    "vide": 0.00,
    "checkpoint": 1.00,
    "arrivee": 1.00,
    "boost": 1.00,
    "depart_1": 1.0,
    "depart_2": 1.0,
}

# Seuil de déclenchement du dérapage, comparé à
# abs(écart d'angle en degrés) * abs(vitesse).
# Plus le seuil est bas, plus la voiture dérape facilement.
DRIFT_THRESHOLD = {
    "route": 11.0,
    "terre": 7.0,
    "herbe": 4.5,
    "glace": 1.8,
    "checkpoint": 11.0,
    "arrivee": 11.0,
    "boost": 11.0,
    "depart_1": 11.0,
    "depart_2": 11.0,
}


# --- Légende et circuits ---

# Correspondance entre une lettre de la carte et un type de case
LEGENDE = {
    "R": "route",
    "H": "herbe",
    "T": "terre",
    "G": "glace",
    "V": "vide",
    "B": "boost",
    "C": "checkpoint",
    "F": "arrivee",
    "1": "depart_1",
    "2": "depart_2",
}

# Cartes des circuits : chaque chaîne est une ligne de la grille
CIRCUITS = [
    [
        "HHHHHHHHHHHHHHHH",
        "H12FRRBBTTTTTRHH",
        "HHHHHHHHHHHHHRHH",
        "HHRHHHHHHHHHHCHH",
        "HHRHVVVVHHHHHRHH",
        "HHRHVVVVHRRRRRHH",
        "HHCHVVVVHRHHHHHH",
        "HHRHVVVVHCHHHHHH",
        "HHRHHHHHHRBBBRHH",
        "HHRHHHHHHHHHHRHH",
        "HHRRRGGGGGGRRRHH",
        "HHHHHHHHHHHHHHHH",
    ],
    [
        "HHHHHHHHHHHHHHHH",
        "HHHHHHHHHHHHHHHH",
        "H12RFRRBBBRRRHHH",
        "HHVRHHHHHHHHRRHH",
        "HHRVHHHHHHHHHRHH",
        "HHCHHVVVVVVHHCHH",
        "HHGHHVVVVVVHHGHH",
        "HHRHHHHHHHHHHRHH",
        "HHRRHHHHHHHHRRHH",
        "HHHRRRRGCGGRRHHH",
        "HHHHHHHHHHHHHHHH",
        "HHHHHHHHHHHHHHHH",
    ],
    [
        "HHHHHHHHHHHHHHHH",
        "HTTT12FRBBRTTTTH",
        "HTHHHHHHHHHHHHTH",
        "HTHHHHHHHHHHHHTH",
        "HTHHHHHHHHHHHHTH",
        "HCHHTTTTCTTTHHCH",
        "HTHHTHHHHHHTHHTH",
        "HTHHTVVVVVVTHHTH",
        "HTHHTVVVVVVTHHTH",
        "HTHHTHHHHHHTHHTH",
        "HTBBTHHHHHHTBBTH",
        "HHHHHHHHHHHHHHHH",
    ],
    [
        "VVVVVVVVVVVVVVVV",
        "V12FRRRVVVVVVVVV",
        "VRVVVVRVVVVVVVVV",
        "VRVVVVRRBBBRRRVV",
        "VCVVVVVVVVVVVRVV",
        "VRVVVVVVVVVVVRVV",
        "VRVVVVVVVVVVVCVV",
        "VRRRRVVVVVVVVRVV",
        "VVVVRVVVVVVVVRVV",
        "VVVVRVVVVVVVVRVV",
        "VVVVRRRRCGGRRRVV",
        "VVVVVVVVVVVVVVVV",
    ],
    [
        "HHHHHHHHHHHHHHHH",
        "H12FRRRRBBBRRRRH",
        "HRHHHHHHHHHHHHRH",
        "HRHHVVVHHHHHHHGH",
        "HRHHVVVHHHHHHHGH",
        "HRHHHHHHHHHHHHCH",
        "HCHHHHTTCCTHHHRH",
        "HRHHHHTHHHTHHHRH",
        "HRHHHHTHHHTHHHRH",
        "HRHHHHTHHHTHHHRH",
        "HRBBBBTHHHTRRRRH",
        "HHHHHHHHHHHHHHHH",
    ],
]


# --- États du jeu ---

class GameState:
    """Noms des états de l'automate, un par écran du jeu."""

    MENU = "menu"
    CHOIX_CIRCUIT = "choix_circuit"
    CHOIX_VOITURES = "choix_voitures"
    RACING = "racing"
    PAUSE = "pause"
    FIN_COURSE = "fin_course"


# --- Couleurs de l'interface (RGB) ---

COLOR_BG = (15, 15, 25)
COLOR_TEXT = (240, 240, 240)
COLOR_ACCENT = (255, 200, 0)
COLOR_PANEL = (30, 30, 50)
COLOR_PANEL_BORDER = (60, 60, 100)


# --- Options des menus ---

MENU_OPTIONS = ["JOUER", "CHOISIR LE CIRCUIT", "CHOISIR LES VOITURES", "QUITTER"]
MENU_JOUER = 0
MENU_CHOISIR_CIRCUIT = 1
MENU_CHOISIR_VOITURES = 2
MENU_QUITTER = 3

PAUSE_OPTIONS = ["Continuer", "Menu principal"]
PAUSE_CONTINUER = 0
PAUSE_MENU_PRINCIPAL = 1


# --- Contenu des choix ---

CAR_NAMES = ["tesla", "ford", "bugatti"]
CIRCUIT_NAMES = ["circuit 1", "circuit 2", "circuit 3", "circuit 4", "circuit 5"]