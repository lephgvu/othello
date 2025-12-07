import numpy as np
import os
import time
from tqdm import tqdm  # Thư viện thanh tiến trình

# Tắt các log không cần thiết của Tensorflow
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3' 

from GameUI_Logic import othello as othello_module
from randomMove import randomMove
from CNNAgent.agent import MLAgent

# --- VÔ HIỆU HÓA ĐỒ HỌA (HEADLESS MODE) ---
# Bước này cực kỳ quan trọng để tăng tốc độ
try:
    othello_module.Board.draw_tile = lambda self, *args, **kwargs: None
    othello_module.Board.draw_board = lambda self, *args, **kwargs: None
    othello_module.Board.initialize_board = lambda self, *args, **kwargs: othello_module.Board.__init__(self) or None
except Exception:
    pass

def play_game_headless(agent_black, agent_white):
    """Chạy 1 game không giao diện và trả về kết quả"""
    game = othello_module.Othello()
    
    # Setup bàn cờ thủ công thay vì gọi initialize_board (để tránh lỗi turtle)
    coord1 = int(game.n / 2 - 1)
    coord2 = int(game.n / 2)
    initial_squares = [(coord1, coord2), (coord1, coord1), (coord2, coord1), (coord2, coord2)]
    game.board = [[0]*8 for _ in range(8)]
    for i in range(len(initial_squares)):
        color = i % 2
        game.board[initial_squares[i][0]][initial_squares[i][1]] = color + 1
    game.num_tiles = [2, 2]
    game.current_player = 0

    players = [agent_black, agent_white]
    consecutive_passes = 0
    
    while True:
        cur = game.current_player
        agent = players[cur]
        
        # Gọi AI tính nước đi
        move = agent.next_move(game)
        
        if move:
            game.make_move(move)
            consecutive_passes = 0
        else:
            consecutive_passes += 1

        if consecutive_passes >= 2 or sum(game.num_tiles) == 64 or 0 in game.num_tiles:
            break

        game.current_player = 1 - game.current_player

    # Trả về: 0 nếu Đen thắng, 1 nếu Trắng thắng, -1 nếu Hòa
    if game.num_tiles[0] > game.num_tiles[1]:
        return 0
    elif game.num_tiles[1] > game.num_tiles[0]:
        return 1
    else:
        return -1

def run_benchmark(n_games=1000):
    print(f"--- BẮT ĐẦU CHẠY {n_games} TRẬN (CNN vs RANDOM) ---")
    print("Đang khởi tạo Agent... (có thể mất vài giây để load Model)")
    
    # Load model một lần duy nhất
    cnn_agent_black = MLAgent(role=0)
    cnn_agent_white = MLAgent(role=1)
    
    
    stats = {
        "cnn_wins": 0,
        "random_wins": 0,
        "draws": 0
    }
    
    start_time = time.time()
    
    for i in tqdm(range(n_games), desc="Progress"):
        # Đổi phe liên tục: 
        # Ván chẵn: CNN (Đen) vs Random (Trắng)
        # Ván lẻ: Random (Đen) vs CNN (Trắng)
        if i % 2 == 0:
            res = play_game_headless(cnn_agent_black, randomMove(role=1))
            if res == 0: stats["cnn_wins"] += 1
            elif res == 1: stats["random_wins"] += 1
            else: stats["draws"] += 1
        else:
            res = play_game_headless(randomMove(role=0), cnn_agent_white)
            if res == 1: stats["cnn_wins"] += 1   # CNN là trắng thắng
            elif res == 0: stats["random_wins"] += 1 # Random là đen thắng
            else: stats["draws"] += 1

    total_time = time.time() - start_time
    
    print("\n" + "="*40)
    print("KẾT QUẢ THỐNG KÊ")
    print("="*40)
    print(f"Tổng số trận: {n_games}")
    print(f"Thời gian chạy: {total_time:.2f} giây ({total_time/n_games:.4f} s/trận)")
    print("-" * 20)
    print(f"CNN Agent Thắng : {stats['cnn_wins']} ({stats['cnn_wins']/n_games*100:.2f}%)")
    print(f"Random Thắng    : {stats['random_wins']} ({stats['random_wins']/n_games*100:.2f}%)")
    print(f"Hòa             : {stats['draws']} ({stats['draws']/n_games*100:.2f}%)")
    print("="*40)

if __name__ == "__main__":
    run_benchmark(100)