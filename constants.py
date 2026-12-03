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

# Course
TOTAL_LAPS = 3        # Nombre de tours à effectuer pour gagner la course

# --- Voiture ---

CAR_ACCELERATION = 0.08   # Vitesse ajoutée à chaque frame quand on accélère (px/frame par frame)
CAR_BRAKE = 0.05            # Vitesse retirée à chaque frame quand on freine
CAR_REVERSE_ACCEL = 0.08   # poussée en marche arrière
CAR_MAX_REVERSE ={"Jaune": 4.0,
                      "Bleu" : 3.9,
                      "Rouge": 8 }        
TURN_FULL_SPEED = 2.0       # vitesse à partir de laquelle on tourne "à fond"
CAR_TURN_SPEED = 3.0        # vitesse de rotation max (degrés/frame)
CAR_TURN_SPEED = 3          # Variation de l'angle à chaque frame quand on tourne
AIR_DRAG = 0.00005   # Frottement de l'air (proportionnel à v²), identique partout
ROLLING_RESISTANCE = 0.02   # Frottement de base des pneus sur la route
CAR_WIDTH = 30              # Largeur de la voiture, en pixels
CAR_HEIGHT = 50             # Longueur de la voiture, en pixels (plus long que large : dessinée verticalement)
CAR_MAX_ACCELERATION={"Jaune": 4.0,
                      "Bleu" : 3.9,
                      "Rouge": 8 } 


# --- États du jeu ---

class GameState:   # Classe servant uniquement à nommer les différents états du jeu
    MENU = "menu"  # État : le joueur est dans le menu de navigation
    CHOIX_CIRCUIT = "choix_circuit"  # Liste des circuits
    CHOIX_VOITURES = "choix_voitures"  # Choix des voitures des deux joueurs
    RACING = "racing"     # État : une course est en cours
    PAUSE = "pause"    # Course suspendue
    FIN_COURSE = "fin_course" # Course terminée


# --- Couleurs de l'interface (format RGB : rouge, vert, bleu, chaque valeur de 0 à 255) ---

COLOR_BG = (15, 15, 25)# Couleur de fond : presque noir, légèrement bleuté
COLOR_TEXT = (240, 240, 240)  # Couleur du texte : presque blanc
COLOR_ACCENT = (255, 200, 0)  # Couleur de mise en valeur : jaune doré (titres, option sélectionnée)
COLOR_PANEL = (30, 30, 50)    # Couleur de fond des panneaux (boutons, encadrés)
COLOR_PANEL_BORDER = (60, 60, 100)   # Couleur de la bordure des panneaux, un peu plus claire que le fond


CAR_GRIP = 1     # Adhérence des pneus (0 = glisse totale, 1 = aucun dérapage)

TERRAIN_GRIP = {  # Adhérence de chaque terrain (1 = asphalte parfait, plus bas = plus glissant)
    "route": 1.0,       # Asphalte : adhérence maximale
    "terre": 0.6,       # Terre : la voiture glisse un peu dans les virages
    "herbe": 0.45,      # Herbe : glissant et ralentit la voiture
    "glace": 0.01,      # Glace : très glissant, la voiture dérape facilement
    "vide": 0.0,        # Vide : aucune adhérence (la voiture tombe ou perd le contrôle)
    "checkpoint": 1.0,  # Point de passage : même adhérence que la route
    "arrivee": 1.0,     # Ligne d'arrivée : même adhérence que la route
    "boost": 1.0,       # Boost : même adhérence que la route
    "depart_1": 1.0,  # Même adhérence que la route
    "depart_2": 1.0,  # Même adhérence que la route
}

TERRAIN_FRICTION = {  # Multiplie ROLLING_RESISTANCE (1 = route, plus haut = freine plus)
    "route": 1.0,
    "terre": 2.5,       # La terre freine un peu
    "herbe": 5.0,       # L'herbe freine beaucoup
    "glace": 0.2,       # La glace ne freine presque pas
    "vide": 0.0,        # Pas de sol, donc pas de frottement (seulement l'air)
    "checkpoint": 1.0,
    "arrivee": 1.0,
    "boost": -3000.0,      # Frottement négatif : la case pousse la voiture
    "depart_1": 1.0,  # Même frottement que la route
    "depart_2": 1.0,  # Même frottement que la route
}

LEGENDE = {"R": "route", "H": "herbe", "T": "terre", "G": "glace", "V": "vide",
            "B": "boost", "C": "checkpoint", "F": "arrivee",
            "1": "depart_1",
            "2": "depart_2"}  # Lettre -> type de case

CIRCUITS = [
        [
     "HHHHHHHHHHHHHHHH",
     "HH1FRRBBTTTTTRHH",
     "HH2HHHHHHHHHHRHH",
     "HHRHHHHHHHHHHCHH",
     "HHRHVVVVHHHHHRHH",
     "HHRHVVVVHRRRRRHH",
     "HHCHVVVVHRHHHHHH",
     "HHRHVVVVHCHHHHHH",
     "HHRHHHHHHRBBBRHH",
     "HHRHHHHHHHHHHRHH",
     "HHRRRGGGGGGRRRHH",
     "HHHHHHHHHHHHHHHH",
 ] ,

        [
     "HHHHHHHHHHHHHHHH",
     "HHHHHHHHHHHHHHHH",
     "HH1RFRRBBBRRRHHH",
     "HH2RHHHHHHHHRRHH",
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
     "HTTTT1FRBBRTTTTH",
     "HTHHH2HHHHHHHHTH",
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
     "V1RFRRRVVVVVVVVV",
     "V2VVVVRVVVVVVVVV",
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
     "H1RFRRRRBBBRRRRH",
     "H2HHHHHHHHHHHHRH",
     "HRHHVVVHHHHHHHGH",
     "HRHHVVVHHHHHHHGH",
     "HRHHHHHHHHHHHHCH",
     "HCHHHHTTCCTHHHRH",
     "HRHHHHTHHHTHHHRH",
     "HRHHHHTHHHTHHHRH",
     "HRHHHHTHHHTHHHRH",
     "HRBBBBTHHHTRRRRH",
     "HHHHHHHHHHHHHHHH",
        ]
]


# --- Options des menus ---
MENU_OPTIONS = ["JOUER", "CHOISIR LE CIRCUIT", "CHOISIR LES VOITURES", "QUITTER"]
MENU_JOUER = 0           # Index de l'option JOUER
MENU_CHOISIR_CIRCUIT = 1 # Index de l'option CHOISIR LE CIRCUIT
MENU_CHOISIR_VOITURES = 2       # Index de l'option CHOISIR LES VOITURES
MENU_QUITTER = 3  # Index de l'option QUITTER

PAUSE_OPTIONS = ["Continuer", "Menu principal"]
PAUSE_CONTINUER = 0      # Index de l'option Continuer
PAUSE_MENU_PRINCIPAL = 1        # Index de l'option Menu principal


# --- Contenu des choix ---
NUMBER_OF_PLAYERS = 2
CAR_NAMES = ["Rouge", "Bleu", "Jaune"]
CIRCUIT_NAMES = ["circuit 1", "circuit 2", "circuit 3", "circuit 4", "circuit 5"]

##if friction >= 0 and abs(self.speed) <= friction:# il peut etre négatif dans le cas des boosts 
        #    self.speed = 0.0                                    # La voiture s'arrête net, sans osciller
        #else:
