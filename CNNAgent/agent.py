import numpy as np
from solution import Algorithm
import tensorflow as tf
import os
from . import utils as ue

class MLAgent(Algorithm):
    def __init__(self, role, model_path=None):
        super().__init__(role)
        # load model
        if model_path is None:
            base_dir = os.path.dirname(__file__)
            model_path = os.path.join(base_dir, "cnn_feat_othello.h5")
            
        print(f"Loading model from: {model_path}")
        self.model = tf.keras.models.load_model(model_path)
        self._fake_check_legal = self._fake_check_legal

    def _fake_check_legal(self, board_matrix, coord, role):
        return True

    def next_move(self, cur_state):
        legal_moves = cur_state.get_legal_moves()
        if not legal_moves:
            return None

        board_mat = cur_state.get_board_matrix()
        # encode board relative to this agent's role
        Xb = ue.board_to_2ch(board_mat, self.role)
        Xf = ue.extract_features(board_mat, self.role, cur_state.is_valid_coord and self._fake_check_legal or cur_state.is_valid_coord)

        # The above tries to use cur_state.check_legal if available; but cur_state doesn't expose check_legal.
        # So we'll provide a helper to call cur_state's logic:
        # We'll prepare a proper feature using helper below

        # Better: compute features using cur_state methods; use a closure function:
        def check_legal_wrapper(board_matrix, move, role):
            # Use cur_state's methods - need to call Minimax.check_legal; but cur_state lacks global check_legal function.
            # We'll implement a local check using cur_state methods if present.
            # To be safe, we implement a simple local legal check identical to othello logic:
            r,c = move
            if not (0 <= r < 8 and 0 <= c < 8): return False
            if board_matrix[r][c] != 0: return False
            my_tile = role + 1
            for dr,dc in [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]:
                i = 1
                found = False
                while True:
                    rr = r + dr*i
                    cc = c + dc*i
                    if rr < 0 or rr >= 8 or cc < 0 or cc >= 8: break
                    if board_matrix[rr][cc] == 0: break
                    if board_matrix[rr][cc] == my_tile:
                        if i > 1:
                            found = True
                        break
                    i += 1
                if found:
                    return True
            return False

        Xf = ue.extract_features(board_mat, self.role, check_legal_wrapper)

        Xb = np.expand_dims(Xb, axis=0)
        Xf = np.expand_dims(Xf, axis=0)
        probs = self.model.predict({"board_input": Xb, "feat_input": Xf}, verbose=0)[0]

        # mask invalid moves
        mask = np.zeros(64, dtype=np.float32)
        for r,c in legal_moves:
            mask[r*8 + c] = 1.0
        masked = probs * mask
        if masked.sum() == 0:
            # fallback: pick random legal move
            idx = np.random.choice(len(legal_moves))
            return legal_moves[idx]
        best_index = int(np.argmax(masked))
        return (best_index // 8, best_index % 8)