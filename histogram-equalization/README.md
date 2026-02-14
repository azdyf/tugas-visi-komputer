# Histogram Equalization & Edge Detection

Implementasi manual **Histogram Equalization** pada citra grayscale dan analisis pengaruhnya terhadap **deteksi tepi Canny**.

---

## Overview

Project ini bertujuan untuk:
- Mengimplementasikan histogram equalization tanpa fungsi bawaan OpenCV
- Menganalisis perubahan histogram dan CDF
- Menguji dampaknya terhadap deteksi tepi
- Membandingkan hasil pada berbagai kondisi citra

---

## Test Cases

Eksperimen dilakukan pada lima kondisi:

- Underexposed (gelap)
- Overexposed (terlalu terang)
- Low contrast
- Bimodal histogram
- Noisy image (Gaussian / Salt-and-Pepper)

---

## Method

1. Hitung histogram citra
2. Hitung PDF dan CDF
3. Bentuk fungsi mapping intensitas
4. Terapkan transformasi ke citra
5. Lakukan deteksi tepi Canny sebelum dan sesudah equalization

---

## How to Run

Install dependencies:

```bash
pip install numpy opencv-python matplotlib
