import time
import turtle
from GameUI_Logic import othello
from randomMove import randomMove
from minimax import Minimax

def main():
    # 1. Khởi tạo game và giao diện
    game = othello.Othello()
    game.draw_board()
    game.initialize_board()
    
    # 2. Khởi tạo 2 thuật toán
    # Player 0 (Black): Random
    player1 = randomMove(role=0) 
    
    # Player 1 (White): Minimax (Depth 3)
    player2 = Minimax(role=1, depth=5)
    
    players = [player1, player2]
    
    print("Game Start: Random (Black) vs Minimax (White)")

    # Biến đếm số lần bỏ lượt liên tiếp (để xử lý trường hợp cả 2 bên đều bí nước)
    consecutive_passes = 0
    
    game_over = False
    while not game_over:
        current_role = game.current_player
        current_agent = players[current_role]
        role_name = 'Black' if current_role == 0 else 'White'
        
        print(f"--- Turn: Player {current_role + 1} ({role_name}) ---")
        
        # Bước 1: Kiểm tra xem người chơi hiện tại có nước đi hợp lệ không
        if game.has_legal_move():
            consecutive_passes = 0 # Reset biến đếm bỏ lượt
            
            # Yêu cầu AI tính toán nước đi
            move = current_agent.next_move(game)
            
            if move:
                print(f"Algorithm chooses: {move}")
                # Thực hiện nước đi
                game.make_move(move)
                turtle.update() # Cập nhật giao diện ngay sau khi đi
            else:
                print("Error: AI returns None but moves exist!")
                break
        else:
            # Không có nước đi -> Bỏ lượt
            print(f"Player {role_name} has no legal moves. PASS.")
            consecutive_passes += 1

        # Bước 2: Kiểm tra điều kiện kết thúc game
        # Điều kiện 1: Cả 2 người chơi đều không đi được (2 lần pass liên tiếp)
        if consecutive_passes >= 2:
            print("Both players have no moves.")
            game_over = True
            
        # Điều kiện 2: Bàn cờ đầy (Tổng số quân = 64)
        elif sum(game.num_tiles) == 64:
            print("Board is full.")
            game_over = True
            
        # Điều kiện 3: Một bên bị ăn hết sạch quân (Wipeout)
        elif game.num_tiles[0] == 0 or game.num_tiles[1] == 0:
            print("One player has lost all pieces (Wipeout).")
            game_over = True

        if game_over:
            break

        # Bước 3: Đổi lượt cho người kia
        game.current_player = 1 - game.current_player
        
        # Dừng 1 chút để người xem kịp nhìn (0.5 giây)
        # Nếu muốn máy đánh nhanh hết tốc độ thì comment dòng này lại
        time.sleep(0.5) 

    # 4. Kết thúc và công bố kết quả
    print("\n----------- GAME OVER -----------")
    black_score = game.num_tiles[0]
    white_score = game.num_tiles[1]
    print(f"Black (Random): {black_score}")
    print(f"White (Minimax): {white_score}")
    
    if black_score > white_score:
        print(">>> Winner: Random AI (Black)")
    elif white_score > black_score:
        print(">>> Winner: Minimax AI (White)")
    else:
        print(">>> Draw!")
        
    turtle.done()

if __name__ == "__main__":
    main()