"""Regroupe les constantes du jeu."""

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

# Vitesses en pixels par tick de physique.
# Ce nom est conservé pour les imports de car.py : il s'agit d'une vitesse max.
CAR_MAX_ACCELERATION = {
    "tesla": 4.1,
    "ford": 3.9,
    "bugatti": 4.6,
}

CAR_MAX_REVERSE = {
    "tesla": 1.5,
    "ford": 1.4,
    "bugatti": 1.6,
}

# Variations de vitesse par tick.
CAR_ACCELERATION = 0.12
CAR_BRAKE = 0.05          # Décélération lors du freinage en marche avant.
CAR_REVERSE_ACCEL = 0.15  # Utilisé à la fois pour freiner et reculer.

# Bonus liés aux cases de boost.
BOOST_ACCEL = 0.08        # Poussée ajoutée sur une case boost.
BOOST_MAX_BONUS = 1.5     # Dépassement autorisé de la vitesse maximale.

# --- Voitures : direction et résistances ---

TURN_FULL_SPEED = 1.8    # Vitesse à partir de laquelle le braquage est maximal.
CAR_TURN_SPEED = 3.0     # Degrés par tick à braquage maximal.
AIR_DRAG = 0.0015        # Résistance de l'air proportionnelle à la vitesse au carré.
ROLLING_RESISTANCE = 0.02  # Conservé : car.py utilise directement 0.01.
DRIFT_FRICTION_MULT = 2.5  # Multiplicateur de frottement quand la voiture dérape.

# --- Terrains : traction, roulement et dérapage ---

# Modifie l'efficacité de l'accélération et du freinage.
# Le vide est absent : car.py s'en sert pour distinguer les cases roulables.
TERRAIN_TRACTION = {
    "route": 1.00,
    "terre": 0.65,
    "herbe": 0.45,
    "glace": 0.18,
    "checkpoint": 1.00,
    "arrivee": 1.00,
    "boost": 1.00,
    "depart_1": 1.0,  # Même  que la route
    "depart_2": 1.0,  # Même  que la route
}

# car.py multiplie ces valeurs par 0.01.
# Une valeur positive ralentit ; une valeur négative augmente la vitesse.
TERRAIN_FRICTION = {
    "route": 1.0,
    "terre": 2.2,
    "herbe": 3.2,
    "glace": 0.2,
    "vide": 0.0,
    "checkpoint": 1.0,
    "arrivee": 1.0,
    "boost": -8.0,
    "depart_1": 1.0,  # Même frottement que la route
    "depart_2": 1.0,  # Même frottement que la route
}

# Après le déclenchement du dérapage, la trajectoire se réaligne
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
    "depart_1": 1.0,  # Même adhérence que la route
    "depart_2": 1.0,  # Même adhérence que la route
}

# car.py compare ce seuil à abs(écart d'angle en degrés) * abs(vitesse).
# Plus le seuil est bas, plus le dérapage se déclenche facilement.
DRIFT_THRESHOLD = {
    "route": 11.0,
    "terre": 7.0,
    "herbe": 4.5,
    "glace": 1.8,
    "checkpoint": 11.0,
    "arrivee": 11.0,
    "boost": 11.0,
    "depart_1": 11.0,  # Même  que la route
    "depart_2": 11.0,  # Même  que la route
}


# --- Légende et circuits ---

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
    "2": "depart_2"   # Lettre -> type de case
            }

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
        "HHHRHHHHHHHHRRHH",
        "HHRHHHHHHHHHHRHH",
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
        "VVVVVVRVVVVVVVVV",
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
