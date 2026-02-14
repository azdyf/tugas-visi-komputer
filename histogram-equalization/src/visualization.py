import matplotlib.pyplot as plt
import cv2
import os

from config import HIST_EQ_RESULTS
from utils import ensure_directory
from histogram_equalization import compute_histogram, compute_pdf, compute_cdf

# Fungsi save hasil visualisasi
def save_visualization(original, equalized, histogram, cdf, name):
    # Path penyimpanan
    output_dir = os.path.join(HIST_EQ_RESULTS, name)
    ensure_directory(output_dir)

    # Simpan citra original & equalized
    cv2.imwrite(f"{output_dir}/img_original.png", original)
    cv2.imwrite(f"{output_dir}/img_equalized.png", equalized)

    # Histogram sebelum
    plt.figure()
    plt.title("Histogram Before")
    plt.plot(histogram)
    plt.xlabel("Intensity Level")
    plt.ylabel("Number of Pixels")
    plt.xlim([0, 255])
    plt.savefig(f"{output_dir}/histogram_before.png")
    plt.close()

    # Histogram Sesudah
    hist_after = compute_histogram(equalized)

    plt.figure()
    plt.title("Histogram After")
    plt.plot(hist_after)
    plt.xlabel("Intensity Level")
    plt.ylabel("Number of Pixels")
    plt.xlim([0, 255])
    plt.savefig(f"{output_dir}/histogram_after.png")
    plt.close()

    # CDF sebelum
    plt.figure()
    plt.title("CDF Before")
    plt.plot(cdf)
    plt.xlabel("Intensity Level")
    plt.ylabel("Cumulative Probability")
    plt.xlim([0, 255])
    plt.savefig(f"{output_dir}/cdf_before.png")
    plt.close()

    # CDF sesudah
    total_pixels = equalized.shape[0] * equalized.shape[1]
    pdf_after = compute_pdf(hist_after, total_pixels)
    cdf_after = compute_cdf(pdf_after)

    plt.figure()
    plt.title("CDF After")
    plt.plot(cdf_after)
    plt.xlabel("Intensity Level")
    plt.ylabel("Cumulative Probability")
    plt.xlim([0, 255])
    plt.savefig(f"{output_dir}/cdf_after.png")
    plt.close()