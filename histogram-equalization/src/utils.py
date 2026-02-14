import cv2
import os

# Load citra dalam grayscale (8-bit).
def load_image(path):
    image = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
    if image is None:
        raise FileNotFoundError(f"Gambar tidak ditemukan: {path}")
    return image

# Membuat direktori jika tidak ada
def ensure_directory(path):
    if not os.path.exists(path):
        os.makedirs(path)
