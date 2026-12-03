from model.road_tile import RoadTile  # Importe la classe RoadTile (une case de route) pour l'utiliser dans les annotations de type
from constants import TILE_SIZE  # Taille d'une case en pixels (64), utilisée pour convertir pixels <-> cases


class Circuit:
    """Représente le circuit complet : une grille 2D de cases."""

    def __init__(self,  grid: list[list[RoadTile]]):  # Constructeur : reçoit la grille déjà construite (une liste de lignes, chaque ligne étant une liste de cases)
        self.grid = grid  # Stocke la grille. On y accède avec grid[ligne][colonne]
        self.rows = len(grid)  # Nombre de lignes = nombre de listes dans la grille
        self.cols = len(grid[0]) if grid else 0  # Nombre de colonnes = longueur de la première ligne (0 si la grille est vide, pour éviter une erreur avec grid[0])
        self.total_checkpoints = self._init_checkpoints() # Nombre total de checkpoints dans le circuit

        
    def get_start_positions(self) -> tuple[tuple[int, int], tuple[int, int]]:
        """Recherche les coordonnées (colonne, ligne) des blocs de départ des deux joueurs.

        Returns:
            Un tuple contenant ((col_j1, row_j1), (col_j2, row_j2)).
        """
        # Positions par défaut si le circuit ne contient pas de bloc de départ
        pos1 = (1, 1)
        pos2 = (1, 2)

        # Parcourt toute la grille pour repérer les cases "depart_1" et "depart_2"
        for row in range(self.rows):
            for col in range(self.cols):
                tile_type = self.grid[row][col].type
                if tile_type == "depart_1":
                    pos1 = (col, row)
                elif tile_type == "depart_2":
                    pos2 = (col, row)

        return pos1, pos2
    def _init_checkpoints(self) -> int:
            """Numérote les checkpoints dans l'ordre du circuit depuis la ligne d'arrivée."""
            # 1. Cherche la position (colonne, ligne) de la ligne d'arrivée
            depart = None
            for row in range(self.rows):
                for col in range(self.cols):
                    if self.grid[row][col].type == "arrivee":
                        depart = (col, row)
    
            if depart is None:
                return 0
    
            checkpoint_id = 0
            visites = {depart}  # Mémorise les cases déjà parcourues pour ne pas boucler
            a_explorer = [(depart[0] + 1, depart[1])]  # Commence à droite de l'arrivée (sens du circuit)
    
            # 2. Suit la route case par case jusqu'à revenir à l'arrivée
            while a_explorer:
                col, row = a_explorer.pop(0)  # Récupère la prochaine case du chemin
                tile = self.get_tile(col, row)
    
                # Ignore les cases hors grille, déjà visitées ou hors piste (herbe, vide)
                if tile is None or (col, row) in visites or tile.type in ("herbe", "vide"):
                    continue
                visites.add((col, row))
    
                # Si on découvre un checkpoint non numéroté, on lui donne le numéro suivant
                if tile.type == "checkpoint" and tile.checkpoint_id is None:
                    # Regroupe les cases "checkpoint" collées entre elles sous le même numéro
                    pile = [(col, row)]
                    tile.checkpoint_id = checkpoint_id
                    while pile:
                        c, r = pile.pop()
                        for dc, dr in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                            voisin = self.get_tile(c + dc, r + dr)
                            if (
                                voisin is not None
                                and voisin.type == "checkpoint"
                                and voisin.checkpoint_id is None
                            ):
                                voisin.checkpoint_id = checkpoint_id
                                pile.append((c + dc, r + dr))
                    checkpoint_id += 1
    
                # Ajoute les 4 cases voisines pour continuer à suivre la piste
                for dc, dr in ((1, 0), (0, 1), (-1, 0), (0, -1)):
                    a_explorer.append((col + dc, row + dr))
    
            return checkpoint_id

    def get_tile(self, col: int, row: int) -> RoadTile | None:  # Renvoie la case située à (colonne, ligne), ou None si cette position est hors du circuit
        if 0 <= row < self.rows and 0 <= col < self.cols:  # Vérifie que la ligne et la colonne sont bien dans les limites de la grille
            return self.grid[row][col]  # Renvoie la case. Attention à l'ordre : la ligne d'abord, puis la colonne
        return None  # Hors de la grille : aucune case, ce qui correspondra au vide d'après le sujet

    def get_tile_at_pixel(self, px: float, py: float) -> RoadTile | None:  # Renvoie la case qui se trouve sous un point de l'écran (en pixels), par exemple le centre d'une voiture
        col = int(px // TILE_SIZE)  # Convertit la position x en numéro de colonne (division entière par 64)
        row = int(py // TILE_SIZE)  # Convertit la position y en numéro de ligne
        return self.get_tile(col, row)  # Réutilise get_tile, qui gère déjà le cas où la position est hors du circuit

    def pixel_width(self) -> int:  # Renvoie la largeur totale du circuit en pixels
        return self.cols * TILE_SIZE  # Nombre de colonnes x taille d'une case (16 x 64 = 1024)

    def pixel_height(self) -> int:  # Renvoie la hauteur totale du circuit en pixels
        return self.rows * TILE_SIZE  # Nombre de lignes x taille d'une case (12 x 64 = 768)
