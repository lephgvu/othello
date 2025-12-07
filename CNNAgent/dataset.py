import numpy as np
import random
import os
from tqdm import trange
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from GameUI_Logic import othello as othello_module
from minimax import Minimax
from randomMove import randomMove
import CNNAgent.utils as ue

# Prevent turtle drawing by monkeypatching draw functions (headless)
try:
    othello_module.Board.draw_tile = lambda self, *args, **kwargs: None
    othello_module.Board.draw_board = lambda self, *args, **kwargs: None
    othello_module.Board.initialize_board = lambda self, *args, **kwargs: othello_module.Board.__init__(self) or None
except Exception:
    pass

def generate_dataset(num_games=2000, max_states_per_game=30, minimax_depth=4, out_path="othello_dataset.npz"):
    X_boards = []
    X_feats = []
    y = []

    for g in trange(num_games, desc="Generating games"):
        # create game instance and initialize board _without_ drawing
        game = othello_module.Othello()
        # call internal initialization but avoid draw_tile: use direct setup
        # set initial board directly (same as initialize_board but without drawing)
        coord1 = int(game.n / 2 - 1)
        coord2 = int(game.n / 2)
        initial_squares = [(coord1, coord2), (coord1, coord1), (coord2, coord1), (coord2, coord2)]
        # zero board
        game.board = [[0]*8 for _ in range(8)]
        for i in range(len(initial_squares)):
            color = i % 2
            row = initial_squares[i][0]
            col = initial_squares[i][1]
            game.board[row][col] = color + 1
        game.num_tiles = [2,2]
        game.current_player = 0

        # set agents: expert = minimax, opponent random
        expert_role = 0 if random.random() < 0.5 else 1
        expert_agent = Minimax(role=expert_role, depth=minimax_depth)
        random_agent = randomMove(role=1-expert_role)

        players = [None, None]
        players[expert_role] = expert_agent
        players[1-expert_role] = random_agent

        # play a game, capture states where it's expert's turn
        states_collected = 0
        consecutive_passes = 0
        while states_collected < max_states_per_game:
            cur_role = game.current_player
            cur_agent = players[cur_role]
            legal_moves = game.get_legal_moves()

            if cur_role == expert_role:
                # record this state and the expert's chosen move (using Minimax directly)
                if legal_moves:
                    board_copy = game.get_board_matrix()
                    # ask expert for move
                    best_move = expert_agent.next_move(game)
                    if best_move is None:
                        # rare: expert has no legal move
                        pass
                    else:
                        X_boards.append(ue.board_to_2ch(board_copy, expert_role))
                        X_feats.append(ue.extract_features(board_copy, expert_role, expert_agent.check_legal))
                        y.append(best_move[0]*8 + best_move[1])
                        states_collected += 1

                # then actually perform a move (choose expert's move)
                chosen = expert_agent.next_move(game)
                if chosen:
                    game.make_move(chosen)
                    consecutive_passes = 0
                else:
                    consecutive_passes += 1
            else:
                # opponent plays random
                if legal_moves:
                    chosen = random.choice(legal_moves)
                    game.make_move(chosen)
                    consecutive_passes = 0
                else:
                    consecutive_passes += 1

            # check end conditions
            if consecutive_passes >= 2:
                break
            if sum(game.num_tiles) == 64:
                break
            if game.num_tiles[0] == 0 or game.num_tiles[1] == 0:
                break

            # switch player
            game.current_player = 1 - game.current_player

    # convert lists to numpy arrays
    X_boards = np.array(X_boards, dtype=np.float32)   # (N,8,8,2)
    X_feats  = np.array(X_feats, dtype=np.float32)    # (N,F)
    y = np.array(y, dtype=np.int32)                   # (N,)

    # shuffle
    idx = np.arange(len(y))
    np.random.shuffle(idx)
    X_boards = X_boards[idx]
    X_feats = X_feats[idx]
    y = y[idx]

    # save
    np.savez_compressed(out_path, X_boards=X_boards, X_feats=X_feats, y=y)
    print(f"Saved dataset to {out_path}. Samples: {len(y)}")
    return out_path

if __name__ == "__main__":
    # example usage
    generate_dataset(num_games=800, max_states_per_game=20, minimax_depth=4, out_path="othello_dataset.npz")