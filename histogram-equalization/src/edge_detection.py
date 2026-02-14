import cv2
from utils import ensure_directory
from config import EDGE_RESULTS
import os

# Fungsi deteksi tepi
def detect_edges(original, equalized, name):
    output_dir = os.path.join(EDGE_RESULTS, name)
    ensure_directory(output_dir)

    # Deteksi tepi dengan Canny
    edge_before = cv2.Canny(original, 100, 200)
    edge_after = cv2.Canny(equalized, 100, 200)

    cv2.imwrite(f"{output_dir}/edge_before.png", edge_before)
    cv2.imwrite(f"{output_dir}/edge_after.png", edge_after)

    return edge_before, edge_after