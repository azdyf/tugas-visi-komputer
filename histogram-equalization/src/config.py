import os

# Lokasi file ini
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Root project (naik satu folder dari src)
PROJECT_ROOT = os.path.abspath(os.path.join(BASE_DIR, ".."))

# Folder utama
IMAGES_DIR = os.path.join(PROJECT_ROOT, "images")
RESULTS_DIR = os.path.join(PROJECT_ROOT, "results")

# Subfolder khusus
HIST_EQ_RESULTS = os.path.join(RESULTS_DIR, "hist-equalization")
EDGE_RESULTS = os.path.join(RESULTS_DIR, "edge-detection")
