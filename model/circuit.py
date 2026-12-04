"""Modèle du circuit : grille de cases, positions de départ et points de passage."""

from constants import TILE_SIZE
from model.road_tile import RoadTile


class Circuit:
    """Représente le circuit complet sous forme de grille 2D de cases.

    Attributes:
        grid: Grille des cases, accessible avec grid[ligne][colonne].
        rows: Nombre de lignes de la grille.
        cols: Nombre de colonnes de la grille.
        total_checkpoints: Nombre de points de passage numérotés sur le circuit.
    """

    def __init__(self, grid: list[list[RoadTile]]) -> None:
        """Initialise le circuit à partir d'une grille déjà construite.

        Args:
            grid: Liste de lignes, chaque ligne étant une liste de cases.
        """
        self.grid = grid
        self.rows = len(grid)
        # Une grille vide n'a pas de grid[0] : on compte alors 0 colonne
        self.cols = len(grid[0]) if grid else 0
        self.total_checkpoints = self._init_checkpoints()

    def get_start_positions(self) -> tuple[tuple[int, int], tuple[int, int]]:
        """Recherche les positions des blocs de départ des deux joueurs.

        Si un bloc de départ est absent, une position par défaut est utilisée.

        Returns:
            Un tuple ((col_j1, row_j1), (col_j2, row_j2)).
        """
        pos1 = (1, 1)
        pos2 = (1, 2)

        for row in range(self.rows):
            for col in range(self.cols):
                tile_type = self.grid[row][col].type
                if tile_type == "depart_1":
                    pos1 = (col, row)
                elif tile_type == "depart_2":
                    pos2 = (col, row)

        return pos1, pos2

    def _init_checkpoints(self) -> int:
        """Numérote les points de passage dans l'ordre du circuit.

        Le parcours part de la ligne d'arrivée, dans le sens qui va du bloc
        de départ du joueur 1 vers l'arrivée, puis avance case par case
        sur la piste (parcours en largeur). Les cases checkpoint collées
        entre elles forment un seul point de passage et reçoivent le même
        numéro.

        Returns:
            Le nombre total de points de passage trouvés (0 s'il n'y a pas
            de ligne d'arrivée).
        """
        arrivee = None
        pos_j1 = None

        # 1. Repère la ligne d'arrivée et le départ du joueur 1
        for row in range(self.rows):
            for col in range(self.cols):
                tile_type = self.grid[row][col].type
                if tile_type == "arrivee":
                    arrivee = (col, row)
                elif tile_type == "depart_1":
                    pos_j1 = (col, row)

        if arrivee is None:
            return 0

        # 2. Teste en premier la direction qui va du bloc 1 vers l'arrivée
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        if pos_j1 is not None:
            dx = arrivee[0] - pos_j1[0]
            dy = arrivee[1] - pos_j1[1]
            sens_principal = (
                0 if dx == 0 else (1 if dx > 0 else -1),
                0 if dy == 0 else (1 if dy > 0 else -1),
            )
            if sens_principal in directions:
                directions.remove(sens_principal)
                directions.insert(0, sens_principal)

        # 3. Trouve la première case roulable juste après l'arrivée
        a_explorer = []
        for dc, dr in directions:
            voisin = self.get_tile(arrivee[0] + dc, arrivee[1] + dr)
            if voisin is not None and voisin.type not in (
                "herbe", "vide", "depart_1", "depart_2"
            ):
                a_explorer.append((arrivee[0] + dc, arrivee[1] + dr))
                break

        checkpoint_id = 0
        visites = {arrivee}

        # 4. Parcourt la piste case par case à partir de cette case
        while a_explorer:
            col, row = a_explorer.pop(0)
            tile = self.get_tile(col, row)

            if (
                tile is None
                or (col, row) in visites
                or tile.type in ("herbe", "vide")
            ):
                continue
            visites.add((col, row))

            # Donne le même numéro à tout le groupe de checkpoints collés
            if tile.type == "checkpoint" and tile.checkpoint_id is None:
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

            for dc, dr in ((1, 0), (0, 1), (-1, 0), (0, -1)):
                a_explorer.append((col + dc, row + dr))

        return checkpoint_id

    def get_tile(self, col: int, row: int) -> RoadTile | None:
        """Renvoie la case située à une position de la grille.

        Args:
            col: Numéro de colonne.
            row: Numéro de ligne.

        Returns:
            La case correspondante, ou None si la position est hors du
            circuit (ce qui compte comme du vide).
        """
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.grid[row][col]
        return None

    def get_tile_at_pixel(self, px: float, py: float) -> RoadTile | None:
        """Renvoie la case située sous un point de l'écran.

        Args:
            px: Position horizontale en pixels.
            py: Position verticale en pixels.

        Returns:
            La case sous ce point, ou None s'il est hors du circuit.
        """
        col = int(px // TILE_SIZE)
        row = int(py // TILE_SIZE)
        return self.get_tile(col, row)

    def pixel_width(self) -> int:
        """Renvoie la largeur totale du circuit en pixels."""
        return self.cols * TILE_SIZE

    def pixel_height(self) -> int:
        """Renvoie la hauteur totale du circuit en pixels."""
        return self.rows * TILE_SIZE
