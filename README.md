# 🕹️ Othello ML — Machine Learning Agent for Othello

Dự án này triển khai một tác nhân chơi cờ Othello sử dụng **Deep Learning (CNN)**.  
Quy trình gồm 3 bước chính:

1. **Sinh dataset Othello**
2. **Huấn luyện mô hình CNN**
3. **Đánh giá mô hình bằng MLAgent đấu với random**

TensorFlow chỉ hỗ trợ **Python 3.10**, vì vậy toàn bộ dự án phải chạy trong môi trường Python 3.10.
(Hãy mở dự án từ đúng môi trường Python 3.10 để chạy được Tensorflow!!!)

---

# 1. Chuẩn bị môi trường chạy

Bạn có thể chọn **Miniconda** (khuyến nghị) hoặc **virtualenv**.

## Cách 1 — Sử dụng Miniconda

### 1.1. Tạo môi trường Python 3.10

```bash
conda create -n tf310 python=3.10
```

### 1.2. Kích hoạt môi trường

```bash
conda activate tf310
```

## 1.3. Cài đặt các thư viện cần thiết như tensorflow, sklearn, numpy, tqdm,...

## Cách 2 — Sử dụng virtualenv

### 1.1. Tạo môi trường

```bash
python -m venv venv
```

### 1.2. Kích hoạt môi trường

**Windows:**

```bash
venv\Scripts\activate
```

**Linux/Mac:**

```bash
source venv/bin/activate
```

## 1.3. Cài đặt các thư viện cần thiết như tensorflow, sklearn, numpy, tqdm,...

---

# 2. Cách chạy chương trình

Nếu muốn tự chạy từ đầu thì sau đây là các bước:
Vào thư mục CNNAgent

## B1. Sinh dataset

Tạo file dataset **othello_dataset.npz**:

```bash
python dataset.py
```

## B2. Huấn luyện mô hình CNN

Huấn luyện để tạo file **cnn_feat_othello.h5**:

```bash
python train.py
```

## B3. Đánh giá mô hình hoặc chạy thử

**MLAgent** chơi 100 trận với **Random agent**:

```bash
python evaluate_ml.py
```

**MLAgent** chơi 1 trận với **Random agent**:

```bash
python demo_cnn.py
```

---

# 3. Thoát môi trường

**Với conda:**

```bash
conda deactivate
```

**Với virtualenv:**

```bash
deactivate
```

---

# Cấu trúc dự án thêm vào liên quan đến mô hình học máy và giải thuật minimax

```
Othello\
│
├── demo_cnn.py             # File chạy demo xem CNN vs Random
├── game.py                 # File game giữa Minimax vs Random (chạy 100 ván)
├── solution.py             # Class cha Algorithm
├── minimax.py              # Thuật toán Minimax
├── randomMove.py           # Thuật toán Random
├── evaluate_ml.py          # File đánh giá CNN (tùy chọn)
│
├── CNNAgent/               # Chứa toàn bộ code CNN
│   ├── __init__.py
│   ├── agent.py            # Code logic của AI
│   ├── model.py            # Mạng CNN
│   ├── train.py            # Code huấn luyện
│   ├── dataset.py          # Tạo data
│   ├── utils.py            # Xử lý features
|   ├── othello_dataset.npz # File dữ liệu train (sinh ra sau khi chạy dataset.py)
│   └── cnn_feat_othello.h5 # (QUAN TRỌNG) File model sau khi train xong phải nằm ở đây
│
└── GameUI_Logic/           # Folder logic game và đồ hoạ
```
