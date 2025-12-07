import numpy as np
from GameUI_Logic import othello as othello_module
from randomMove import randomMove
from minimax import Minimax
from CNNAgent.agent import MLAgent
import random
import time

# disable drawing
try:
    othello_module.Board.draw_tile = lambda self, *args, **kwargs: None
    othello_module.Board.draw_board = lambda self, *args, **kwargs: None
except Exception:
    pass

def play_game(agent_black, agent_white, show=False):
    game = othello_module.Othello()
    # initialize without drawing
    coord1 = int(game.n / 2 - 1)
    coord2 = int(game.n / 2)
    initial_squares = [(coord1, coord2), (coord1, coord1), (coord2, coord1), (coord2, coord2)]
    game.board = [[0]*8 for _ in range(8)]
    for i in range(len(initial_squares)):
        color = i % 2
        row = initial_squares[i][0]
        col = initial_squares[i][1]
        game.board[row][col] = color + 1
    game.num_tiles = [2,2]
    game.current_player = 0

    players = [agent_black, agent_white]
    consecutive_passes = 0
    while True:
        cur = game.current_player
        agent = players[cur]
        move = agent.next_move(game)
        if move:
            game.make_move(move)
            consecutive_passes = 0
        else:
            consecutive_passes += 1

        if consecutive_passes >= 2:
            break
        if sum(game.num_tiles) == 64:
            break
        if game.num_tiles[0] == 0 or game.num_tiles[1] == 0:
            break

        game.current_player = 1 - game.current_player

    black_score = game.num_tiles[0]
    white_score = game.num_tiles[1]
    if black_score > white_score:
        return 0
    elif white_score > black_score:
        return 1
    else:
        return -1  # draw

def evaluate(agent_cls, agent_args, opponent_cls, opponent_args, n_games=100):
    wins = { "agent":0, "opp":0, "draw":0 }
    for i in range(n_games):
        # alternate starting player
        if i % 2 == 0:
            agent_black = agent_cls(role=0, **agent_args)
            agent_white = opponent_cls(role=1, **opponent_args)
        else:
            agent_black = opponent_cls(role=0, **opponent_args)
            agent_white = agent_cls(role=1, **agent_args)

        res = play_game(agent_black, agent_white)
        if res == 0:
            # black wins
            if i % 2 == 0:
                wins["agent"] += 1
            else:
                wins["opp"] += 1
        elif res == 1:
            # white wins
            if i % 2 == 1:
                wins["agent"] += 1
            else:
                wins["opp"] += 1
        else:
            wins["draw"] += 1

    print("Evaluation over", n_games, "games")
    print("Agent wins:", wins["agent"])
    print("Opponent wins:", wins["opp"])
    print("Draws:", wins["draw"])
    return wins

if __name__ == "__main__":
    # Example: evaluate MLAgent (using saved model) vs randomMove
    wins = evaluate(MLAgent, {"model_path":"cnn_feat_othello.h5"}, randomMove, {}, n_games=100)