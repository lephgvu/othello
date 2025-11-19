# minimax.py
from solution import Algorithm
import copy

# Định nghĩa lại các hướng để tính toán nội bộ (giống trong othello.py)
MOVE_DIRS = [(-1, -1), (-1, 0), (-1, +1),
             (0, -1),           (0, +1),
             (+1, -1), (+1, 0), (+1, +1)]

class Minimax(Algorithm):
    def __init__(self, role, depth=3):
        super().__init__(role)
        self.depth = depth

    def next_move(self, game_instance):
        # Lấy trạng thái hiện tại của bàn cờ (chỉ lấy dữ liệu, không lấy giao diện)
        board_matrix = game_instance.get_board_matrix()
        
        # Gọi hàm minimax
        best_score = -float('inf')
        best_move = None
        
        legal_moves = game_instance.get_legal_moves()
        if not legal_moves:
            return None
            
        # Duyệt qua các nước đi ở lớp đầu tiên
        for move in legal_moves:
            # Tạo bàn cờ giả lập cho nước đi này
            simulated_board = self.simulate_move(board_matrix, move, self.role)
            
            # Gọi đệ quy (bên kia sẽ là minimizing player)
            score = self.minimax(simulated_board, self.depth - 1, False, self.role)
            
            if score > best_score:
                best_score = score
                best_move = move
                
        return best_move

    def minimax(self, board, depth, is_maximizing, my_role):
        if depth == 0:
            return self.evaluate(board, my_role)
        
        # Xác định role của lượt này
        current_role = my_role if is_maximizing else (1 - my_role)
        possible_moves = self.get_moves_from_matrix(board, current_role)
        
        if not possible_moves:
            return self.evaluate(board, my_role)

        if is_maximizing:
            max_eval = -float('inf')
            for move in possible_moves:
                new_board = self.simulate_move(board, move, current_role)
                eval_score = self.minimax(new_board, depth - 1, False, my_role)
                max_eval = max(max_eval, eval_score)
            return max_eval
        else:
            min_eval = float('inf')
            for move in possible_moves:
                new_board = self.simulate_move(board, move, current_role)
                eval_score = self.minimax(new_board, depth - 1, True, my_role)
                min_eval = min(min_eval, eval_score)
            return min_eval

    def evaluate(self, board, my_role):
        # Hàm lượng giá đơn giản: Số quân mình - Số quân địch
        my_score = 0
        opp_score = 0
        target_val = my_role + 1 # board lưu 1,2; role lưu 0,1
        
        for row in board:
            for cell in row:
                if cell == target_val:
                    my_score += 1
                elif cell != 0:
                    opp_score += 1
        return my_score - opp_score

    # --- Các hàm hỗ trợ logic trên ma trận thuần (không dùng game object) ---
    def is_valid_coord(self, row, col):
        return 0 <= row < 8 and 0 <= col < 8

    def get_moves_from_matrix(self, board, role):
        moves = []
        for r in range(8):
            for c in range(8):
                if board[r][c] == 0 and self.check_legal(board, (r,c), role):
                    moves.append((r,c))
        return moves

    def check_legal(self, board, move, role):
        # Logic kiểm tra hợp lệ trên ma trận
        curr_tile = role + 1
        for direction in MOVE_DIRS:
            i = 1
            while True:
                row = move[0] + direction[0] * i
                col = move[1] + direction[1] * i
                if not self.is_valid_coord(row, col) or board[row][col] == 0:
                    break
                elif board[row][col] == curr_tile:
                    if i > 1: return True # Kẹp được ít nhất 1 quân
                    break
                else:
                    i += 1
        return False

    def simulate_move(self, board, move, role):
        # Trả về một ma trận bàn cờ MỚI sau khi đi nước đi này
        new_board = copy.deepcopy(board)
        curr_tile = role + 1
        r, c = move
        new_board[r][c] = curr_tile
        
        for direction in MOVE_DIRS:
            # Kiểm tra xem hướng này có lật được không
            tiles_to_flip = []
            i = 1
            while True:
                row = r + direction[0] * i
                col = c + direction[1] * i
                if not self.is_valid_coord(row, col) or new_board[row][col] == 0:
                    tiles_to_flip = []
                    break
                elif new_board[row][col] == curr_tile:
                    break # Gặp quân mình, chốt danh sách lật
                else:
                    tiles_to_flip.append((row, col))
                    i += 1
            
            # Thực hiện lật
            for fr, fc in tiles_to_flip:
                new_board[fr][fc] = curr_tile
                
        return new_board