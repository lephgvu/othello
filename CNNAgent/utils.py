import numpy as np

MOVE_DIRS = [(-1, -1), (-1, 0), (-1, +1),
             (0, -1),           (0, +1),
             (+1, -1), (+1, 0), (+1, +1)]

def board_to_2ch(board_matrix, role):
    """
    board_matrix: 8x8 with {0,1,2}
    role: 0 or 1 -> agent role (0 = black, 1 = white)
    returns: 8x8x2 float32
    Channel 0: agent discs==1
    Channel 1: opponent discs==1
    """
    my_tile = role + 1
    opp_tile = (1 - role) + 1
    a = (np.array(board_matrix) == my_tile).astype(np.float32)
    b = (np.array(board_matrix) == opp_tile).astype(np.float32)
    return np.stack([a, b], axis=-1)

def legal_moves_from_board(board_matrix, role, check_legal_fn):
    """Return list of (r,c) legal moves using provided check_legal_fn"""
    moves = []
    for r in range(8):
        for c in range(8):
            if board_matrix[r][c] == 0 and check_legal_fn(board_matrix, (r,c), role):
                moves.append((r,c))
    return moves

# ---------- Feature extractor ----------
def extract_features(board_matrix, role, check_legal_fn):
    """
    Returns a numpy vector of features (shape (F,))
    Features (suggested):
      0: my mobility (num legal moves)
      1: opp mobility
      2: my corner count
      3: opp corner count
      4: my edge count
      5: opp edge count
      6: disc difference (my - opp)
      7: my frontier discs
      8: opp frontier discs
      9: parity (1 if even empty squares else 0)
    """
    b = board_matrix
    my_tile = role + 1
    opp_tile = (1 - role) + 1

    # mobility
    my_moves = len(legal_moves_from_board(b, role, check_legal_fn))
    opp_moves = len(legal_moves_from_board(b, 1-role, check_legal_fn))

    # corners
    corners = [(0,0),(0,7),(7,0),(7,7)]
    my_corners = sum(1 for r,c in corners if b[r][c] == my_tile)
    opp_corners = sum(1 for r,c in corners if b[r][c] == opp_tile)

    # edges (excluding corners)
    edge_positions = []
    for i in range(1,7):
        edge_positions += [(0,i),(7,i),(i,0),(i,7)]
    my_edges = sum(1 for r,c in edge_positions if b[r][c] == my_tile)
    opp_edges = sum(1 for r,c in edge_positions if b[r][c] == opp_tile)

    # disc diff
    my_discs = sum(1 for r in range(8) for c in range(8) if b[r][c] == my_tile)
    opp_discs = sum(1 for r in range(8) for c in range(8) if b[r][c] == opp_tile)
    disc_diff = my_discs - opp_discs

    # frontier discs = discs adjacent to at least one empty square
    def frontier_count(tile):
        cnt = 0
        for r in range(8):
            for c in range(8):
                if b[r][c] == tile:
                    for dr,dc in MOVE_DIRS:
                        rr, cc = r+dr, c+dc
                        if 0 <= rr < 8 and 0 <= cc < 8 and b[rr][cc] == 0:
                            cnt += 1
                            break
        return cnt
    my_frontier = frontier_count(my_tile)
    opp_frontier = frontier_count(opp_tile)

    # parity: number empty squares even?
    empty_cnt = sum(1 for r in range(8) for c in range(8) if b[r][c] == 0)
    parity = 1 if empty_cnt % 2 == 0 else 0

    features = np.array([
        my_moves,
        opp_moves,
        my_corners,
        opp_corners,
        my_edges,
        opp_edges,
        disc_diff,
        my_frontier,
        opp_frontier,
        parity
    ], dtype=np.float32)

    # Optionally normalize features (simple scale)
    # mobility up to ~30 -> divide by 30, discs by 64, edges by 28, corners by 4
    norm = np.array([30.0, 30.0, 4.0,4.0,28.0,28.0,64.0,64.0,64.0,1.0], dtype=np.float32)
    features = features / norm
    return features