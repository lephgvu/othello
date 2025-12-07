import numpy as np
from sklearn.model_selection import train_test_split
from CNNAgent.model import build_model
import tensorflow as tf

def train(dataset_path="othello_dataset.npz", model_out="cnn_feat_othello.h5",
          batch_size=64, epochs=20, test_size=0.1):
    data = np.load(dataset_path)
    X_boards = data["X_boards"]
    X_feats = data["X_feats"]
    y = data["y"]

    # train/test split
    Xb_train, Xb_test, Xf_train, Xf_test, y_train, y_test = train_test_split(
        X_boards, X_feats, y, test_size=test_size, random_state=42
    )

    model = build_model(input_shape_board=Xb_train.shape[1:], input_shape_feat=Xf_train.shape[1:])
    model.summary()

    # callbacks
    cb = [
        tf.keras.callbacks.ModelCheckpoint(model_out, save_best_only=True, monitor='val_loss'),
        tf.keras.callbacks.EarlyStopping(monitor='val_loss', patience=5, restore_best_weights=True)
    ]

    history = model.fit(
        {"board_input": Xb_train, "feat_input": Xf_train},
        y_train,
        validation_data=({"board_input": Xb_test, "feat_input": Xf_test}, y_test),
        epochs=epochs,
        batch_size=batch_size,
        callbacks=cb
    )
    print("Training finished. Model saved to", model_out)
    return model

if __name__ == "__main__":
    train()