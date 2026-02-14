"""
===========================================================
Histogram Equalization - Implementasi Secara Manual
Tanpa fungsi otomatis OpenCV dan tanpa vectorized NumPy.
Semua proses dilakukan menggunakan loop eksplisit.

Tahapan:
1. Hitung histogram
2. Hitung PDF
3. Hitung CDF
4. Bentuk fungsi mapping
5. Terapkan mapping ke citra
===========================================================
"""

import numpy as np

# Menghitung histogram secara manual dengan mengakses setiap piksel satu per satu.
def compute_histogram(image):
    histogram = np.zeros(256, dtype=int)
    rows, cols = image.shape

    for i in range(rows):
        for j in range(cols):
            intensity = image[i, j]
            histogram[intensity] += 1

    return histogram


# Menghitung PDF secara manual.
def compute_pdf(histogram, total_pixels):
    pdf = np.zeros(256, dtype=float)

    for i in range(256):
        pdf[i] = histogram[i] / total_pixels

    return pdf


# Menghitung CDF secara kumulatif manual.
def compute_cdf(pdf):
    cdf = np.zeros(256, dtype=float)
    cumulative = 0.0

    for i in range(256):
        cumulative += pdf[i]
        cdf[i] = cumulative

    return cdf

# Membentuk fungsi transformasi: s_k = round((L-1) * cdf(r_k))
def compute_mapping(cdf):
    L = 256
    mapping = np.zeros(256, dtype=np.uint8)

    for i in range(256):
        mapping[i] = int(round((L - 1) * cdf[i]))

    return mapping

# Menerapkan mapping ke setiap piksel secara manual (pixel-by-pixel).
def apply_mapping(image, mapping):
    rows, cols = image.shape
    equalized_image = np.zeros((rows, cols), dtype=np.uint8)

    for i in range(rows):
        for j in range(cols):
            original_intensity = image[i, j]
            new_intensity = mapping[original_intensity]
            equalized_image[i, j] = new_intensity

    return equalized_image

# Fungsi utama Histogram Equalization Manual.
def equalize_image(image):
    total_pixels = image.shape[0] * image.shape[1]

    # 1. Hitung histogram
    histogram = compute_histogram(image)

    # 2. Hitung PDF
    pdf = compute_pdf(histogram, total_pixels)

    # 3. Hitung CDF
    cdf = compute_cdf(pdf)

    # 4. Hitung mapping
    mapping = compute_mapping(cdf)

    # 5. Terapkan mapping
    equalized_image = apply_mapping(image, mapping)

    return equalized_image, histogram, cdf