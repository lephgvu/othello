import time
import turtle
from GameUI_Logic import othello
from randomMove import randomMove
# Import Agent CNN từ thư mục bạn vừa tạo
from CNNAgent.agent import MLAgent 

def main():
    # --- CẤU HÌNH ---
    DELAY_PER_MOVE = 0.5  # Thời gian nghỉ giữa các nước đi (giây) để mắt thường kịp nhìn
    
    # Khởi tạo màn hình
    turtle.clearscreen()
    turtle.tracer(0, 0)
    turtle.title("Othello Demo: CNN Agent vs Random")
    
    print(">>> KHỞI TẠO BÀN CỜ...")
    game = othello.Othello()
    game.draw_board()
    game.initialize_board()
    turtle.update()
    
    # --- CHỌN PHE ---
    # Case 1: CNN cầm quân Đen (Đi trước), Random cầm quân Trắng
    print(">>> Configuration: Black = CNN Agent | White = Random")
    player1 = MLAgent(role=0) 
    player2 = randomMove(role=1)
    p1_name = "CNN Agent"
    p2_name = "Random"

    # Case 2: Nếu muốn Random đi trước thì bỏ comment dòng dưới và comment phần trên lại
    # print(">>> Configuration: Black = Random | White = CNN Agent")
    # player1 = randomMove(role=0)
    # player2 = MLAgent(role=1)
    # p1_name = "Random"
    # p2_name = "CNN Agent"

    players = [player1, player2]
    
    consecutive_passes = 0
    game_over = False
    
    # --- VÒNG LẶP GAME ---
    while not game_over:
        current_role = game.current_player
        current_agent = players[current_role]
        current_name = p1_name if current_role == 0 else p2_name
        
        # In ra terminal để theo dõi
        print(f"Turn: {current_name} ({'Black' if current_role == 0 else 'White'}) computing...")
        
        # --- QUAN TRỌNG: Gọi AI tính nước đi ---
        move = current_agent.next_move(game)
        
        if move:
            print(f"Action: Places at {move}")
            game.make_move(move)
            consecutive_passes = 0
            
            # Cập nhật giao diện ngay lập tức
            turtle.update()
            # Ngủ một chút để người xem kịp nhìn thấy nước đi
            time.sleep(DELAY_PER_MOVE)
        else:
            print(f"Action: PASS (No legal moves)")
            consecutive_passes += 1
            time.sleep(DELAY_PER_MOVE)

        # Kiểm tra điều kiện kết thúc game
        if consecutive_passes >= 2:
            print(">>> Game Over: Both players pass.")
            game_over = True
        elif sum(game.num_tiles) == 64:
            print(">>> Game Over: Board full.")
            game_over = True
        elif game.num_tiles[0] == 0 or game.num_tiles[1] == 0:
            print(">>> Game Over: Wipeout.")
            game_over = True
        
        if not game_over:
            game.current_player = 1 - game.current_player

    # --- KẾT QUẢ ---
    black_score = game.num_tiles[0]
    white_score = game.num_tiles[1]
    
    print("\n================ FINAL RESULT ================")
    print(f"Black ({p1_name}): {black_score}")
    print(f"White ({p2_name}): {white_score}")
    
    if black_score > white_score:
        print(f">>> WINNER: {p1_name} (Black)")
    elif white_score > black_score:
        print(f">>> WINNER: {p2_name} (White)")
    else:
        print(">>> DRAW!")
    print("==============================================")
    
    print("Click on the game window to exit.")
    turtle.exitonclick()

if __name__ == "__main__":
    main()