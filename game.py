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
        
        player1 = randomMove(role=0) 
        player2 = Minimax(role=1, depth=4)
        
        players = [player1, player2]
        
        consecutive_passes = 0
        game_over = False
        
        while not game_over:
            current_role = game.current_player
            current_agent = players[current_role]
            role_name = 'Black' if current_role == 0 else 'White'

            move = current_agent.next_move(game)
            
            if move:
                # print(f"Algorithm chooses: {move}")
                game.make_move(move)
                consecutive_passes = 0
            else:
                print(f"Player {role_name} has no legal moves. PASS.")
                consecutive_passes += 1

            # Cập nhật giao diện sau mỗi nước đi
            turtle.update()

            # Điều kiện kết thúc game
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

            # Đổi lượt
            game.current_player = 1 - game.current_player
            
            # Tạm nghỉ rất ngắn để mắt người kịp thấy (hoặc comment lại nếu muốn chạy nhanh)
            # time.sleep(0.1) 

        # Tổng kết ván đấu
        black_score = game.num_tiles[0]
        white_score = game.num_tiles[1]
        print(f"Result Game {i+1}: Black {black_score} - White {white_score}")
        
        if black_score > white_score:
            print(">>> Winner: Random AI (Black)")
            randomwin += 1
        elif white_score > black_score:
            print(">>> Winner: Minimax AI (White)")
            miniwin += 1
        else:
            print(">>> Draw!")
        
        # Đợi 1 giây trước khi qua ván mới để người dùng kịp nhìn kết quả
        # time.sleep(1)
        
        i += 1

    # SỬA LỖI 1: Đưa kết quả và turtle.done() ra ngoài vòng lặp
    print("\n==================================")
    print(f"FINAL SCORE after 10 games:")
    print(f"Minimax Wins: {miniwin}")
    print(f"Random Wins: {randomwin}")
    print("==================================")
    
    turtle.done()

if __name__ == "__main__":
    main()