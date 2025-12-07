import tensorflow as tf
from tensorflow.keras import layers, models, Input

def build_model(input_shape_board=(8,8,2), input_shape_feat=(10,), num_outputs=64):
    # Board branch (CNN)
    board_in = Input(shape=input_shape_board, name="board_input")
    x = layers.Conv2D(32, 3, padding="same", activation="relu")(board_in)
    x = layers.Conv2D(64, 3, padding="same", activation="relu")(x)
    x = layers.Flatten()(x)
    x = layers.Dense(128, activation="relu")(x)
    board_out = layers.Dense(64, activation="relu")(x)

    # Feature branch (MLP)
    feat_in = Input(shape=input_shape_feat, name="feat_input")
    f = layers.Dense(32, activation="relu")(feat_in)
    f = layers.Dense(32, activation="relu")(f)

    # Merge
    merged = layers.concatenate([board_out, f])
    m = layers.Dense(128, activation="relu")(merged)
    m = layers.Dense(64, activation="relu")(m)
    out = layers.Dense(num_outputs, activation="softmax", name="policy_out")(m)

    model = models.Model(inputs=[board_in, feat_in], outputs=out)
    model.compile(optimizer=tf.keras.optimizers.Adam(learning_rate=1e-3),
                  loss='sparse_categorical_crossentropy',
                  metrics=['accuracy'])
    return model

if __name__ == "__main__":
    m = build_model()
    m.summary()