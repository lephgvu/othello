from solution import Algorithm
import copy

MOVE_DIRS = [(-1, -1), (-1, 0), (-1, +1),
             (0, -1),           (0, +1),
             (+1, -1), (+1, 0), (+1, +1)]

# Bảng trọng số vị trí (Positional Weights)
# Góc được điểm rất cao (100), ô sát góc bị trừ điểm nặng (-20)
WEIGHTS = [
    [100, -20, 10,  5,  5, 10, -20, 100],
    [-20, -50, -2, -2, -2, -2, -50, -20],
    [ 10,  -2, -1, -1, -1, -1,  -2,  10],
    [  5,  -2, -1, -1, -1, -1,  -2,   5],
    [  5,  -2, -1, -1, -1, -1,  -2,   5],
    [ 10,  -2, -1, -1, -1, -1,  -2,  10],
    [-20, -50, -2, -2, -2, -2, -50, -20],
    [100, -20, 10,  5,  5, 10, -20, 100]
]

class Minimax(Algorithm):
    def __init__(self, role, depth=4):
        super().__init__(role)
        self.depth = depth

    def next_move(self, game_instance):
        board_matrix = game_instance.get_board_matrix()
        legal_moves = game_instance.get_legal_moves()
        
        if not legal_moves:
            return None
            
        best_score = -float('inf')
        best_move = None
        
        # Alpha-Beta Pruning khởi tạo
        alpha = -float('inf')
        beta = float('inf')

        for move in legal_moves:
            simulated_board = self.simulate_move(board_matrix, move, self.role)
            
            # Gọi hàm minimax với alpha-beta
            score = self.minimax(simulated_board, self.depth - 1, False, self.role, alpha, beta)
            
            if score > best_score:
                best_score = score
                best_move = move
            
            # Cập nhật alpha (giá trị tốt nhất mà MAX tìm được)
            alpha = max(alpha, score)
                
        return best_move

    def minimax(self, board, depth, is_maximizing, my_role, alpha, beta):
        if depth == 0:
            return self.evaluate_positional(board, my_role)
        
        current_role = my_role if is_maximizing else (1 - my_role)
        possible_moves = self.get_moves_from_matrix(board, current_role)
        
        if not possible_moves:
            return self.evaluate_positional(board, my_role)

        if is_maximizing:
            max_eval = -float('inf')
            for move in possible_moves:
                new_board = self.simulate_move(board, move, current_role)
                eval_score = self.minimax(new_board, depth - 1, False, my_role, alpha, beta)
                max_eval = max(max_eval, eval_score)
                
                alpha = max(alpha, eval_score)
                if beta <= alpha:
                    break 
            return max_eval
        else:
            min_eval = float('inf')
            for move in possible_moves:
                new_board = self.simulate_move(board, move, current_role)
                eval_score = self.minimax(new_board, depth - 1, True, my_role, alpha, beta)
                min_eval = min(min_eval, eval_score)
                
                # Cắt tỉa Alpha-Beta
                beta = min(beta, eval_score)
                if beta <= alpha:
                    break
            return min_eval

    def evaluate_positional(self, board, my_role):
        my_score = 0
        opp_score = 0
        my_tile = my_role + 1
        opp_tile = (1 - my_role) + 1
        
        for r in range(8):
            for c in range(8):
                if board[r][c] == my_tile:
                    my_score += WEIGHTS[r][c]
                elif board[r][c] == opp_tile:
                    opp_score += WEIGHTS[r][c]
        
        return my_score - opp_score

    def is_valid_coord(self, row, col):
        return 0 <= row < 8 and 0 <= col < 8

    def get_moves_from_matrix(self, board, role):
        moves = []
        for r in range(8):
            for c in range(8):
                if board[r][c] == 0:
                    if self.check_legal(board, (r,c), role):
                        moves.append((r,c))
        return moves

    def check_legal(self, board, move, role):
        curr_tile = role + 1
        for direction in MOVE_DIRS:
            i = 1
            while True:
                row = move[0] + direction[0] * i
                col = move[1] + direction[1] * i
                if not self.is_valid_coord(row, col) or board[row][col] == 0:
                    break
                elif board[row][col] == curr_tile:
                    if i > 1: return True 
                    break
                else:
                    i += 1
        return False

    def simulate_move(self, board, move, role):
        new_board = [row[:] for row in board]
        curr_tile = role + 1
        r, c = move
        new_board[r][c] = curr_tile
        
        for direction in MOVE_DIRS:
            tiles_to_flip = []
            i = 1
            while True:
                row = r + direction[0] * i
                col = c + direction[1] * i
                if not self.is_valid_coord(row, col) or new_board[row][col] == 0:
                    tiles_to_flip = []
                    break
                elif new_board[row][col] == curr_tile:
                    break 
                else:
                    tiles_to_flip.append((row, col))
                    i += 1
            
            for fr, fc in tiles_to_flip:
                new_board[fr][fc] = curr_tile
                
        return new_board