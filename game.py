import time
import turtle
from GameUI_Logic import othello
from randomMove import randomMove
from minimax import Minimax

def main():
    miniwin = 0
    randomwin = 0
    i = 0 
    
    while i < 100:
        turtle.clearscreen()
        turtle.tracer(0, 0)
        
        print(f"\n=== STARTING GAME {i + 1} ===")
        
        game = othello.Othello()
        game.draw_board()
        game.initialize_board()
        
        turtle.update()
        
        # --- PHẦN CHỈNH SỬA: ĐỔI LƯỢT ---
        # Biến lưu tên để in kết quả cho đúng
        p1_name = "" 
        p2_name = ""
        
        if i % 2 == 0:
            # Ván chẵn: Random đi trước (Đen - role 0)
            print(">>> Configuration: Black = Random | White = Minimax")
            player1 = randomMove(role=0) 
            player2 = Minimax(role=1, depth=4)
            p1_name = "Random"
            p2_name = "Minimax"
        else:
            # Ván lẻ: Minimax đi trước (Đen - role 0)
            print(">>> Configuration: Black = Minimax | White = Random")
            player1 = Minimax(role=0, depth=4)
            player2 = randomMove(role=1)
            p1_name = "Minimax"
            p2_name = "Random"
        
        players = [player1, player2]
        # --------------------------------
        
        consecutive_passes = 0
        game_over = False
        
        while not game_over:
            current_role = game.current_player
            current_agent = players[current_role]
            
            # Xác định tên người đang đi để in log (tùy chọn)
            current_name = p1_name if current_role == 0 else p2_name
            # role_name = 'Black' if current_role == 0 else 'White'

            move = current_agent.next_move(game)
            
            if move:
                game.make_move(move)
                consecutive_passes = 0
            else:
                print(f"Player {current_name} ({'Black' if current_role==0 else 'White'}) has no legal moves. PASS.")
                consecutive_passes += 1

            turtle.update()

            if consecutive_passes >= 2:
                print("Both players have no moves.")
                game_over = True
            elif sum(game.num_tiles) == 64:
                print("Board is full.")
                game_over = True
            elif game.num_tiles[0] == 0 or game.num_tiles[1] == 0:
                print("One player has lost all pieces (Wipeout).")
                game_over = True
            
            if game_over:
                break

            game.current_player = 1 - game.current_player

        # --- TÍNH ĐIỂM VÀ XÁC ĐỊNH NGƯỜI THẮNG ---
        black_score = game.num_tiles[0]
        white_score = game.num_tiles[1]
        print(f"Result Game {i+1}: Black ({p1_name}) {black_score} - White ({p2_name}) {white_score}")
        
        winner_name = "Draw"
        
        if black_score > white_score:
            winner_name = p1_name # Người cầm quân Đen thắng
        elif white_score > black_score:
            winner_name = p2_name # Người cầm quân Trắng thắng
            
        print(f">>> WINNER: {winner_name}")

        # Cộng điểm tổng kết
        if winner_name == "Minimax":
            miniwin += 1
        elif winner_name == "Random":
            randomwin += 1
        else:
            print(">>> Draw!")
        
        i += 1
        # time.sleep(1) # Bật lên nếu muốn xem kết quả mỗi ván lâu hơn

    print("\n==================================")
    print(f"FINAL SCORE after {i} games:")
    print(f"Minimax Wins: {miniwin}")
    print(f"Random Wins: {randomwin}")
    print("==================================")
    
    turtle.done()

if __name__ == "__main__":
    main()