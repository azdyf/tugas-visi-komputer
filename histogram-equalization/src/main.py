"""
===========================================================
Image Enhancement Menggunakan Histogram Equalization
Oleh : Azdi Fahmi
===========================================================
"""

from histogram_equalization import equalize_image
from visualization import save_visualization
from edge_detection import detect_edges
from utils import load_image
from config import IMAGES_DIR
import os

image_names = ["dark", "bright", "low_contrast", "bimodal", "noisy"]

for name in image_names:
    print(f"Memproses: {name}")

    # Path citra
    image_path = os.path.join(IMAGES_DIR, f"{name}.png")
    img = load_image(image_path)

    # Histogram Equalization Manual
    equalized_img, hist, cdf = equalize_image(img)

    # Simpan hasil
    save_visualization(img, equalized_img, hist, cdf, name)

    # Studi kasus: Edge Detection
    detect_edges(img, equalized_img, name)

print("Selesai. Semua hasil histogram equalization tersimpan di folder results/histogram-equalization/")
print("Selesai. Semua hasil edge tersimpan di folder results/edge-detection/")

