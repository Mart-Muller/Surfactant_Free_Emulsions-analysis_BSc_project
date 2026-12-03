from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
import os
import cv2

# hier: probeer automatisch het intensiteits spectrum te krijgen. Plan d'campagne:
# vind zijkanten en ga daarbinnen kijken, neem gemiddelde van een hele (horizontale) rij pixels per hoogte.

def get_num_pixels(file):
    p_width, p_height = Image.open(file).size
    return p_width, p_height

for n in range(1, 50):
    file_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\20 5 26\40% 500 cst")
    version = f"{str(n)}.jpg"

    im = Image.open(file_path/version)
    img_array = np.array(im)

    pvalue_per_height = np.mean(img_array[700:-330], axis=(1, 2))

    plt.plot(pvalue_per_height[::-1], '-')
    plt.title(f"40% 500cst - photo {n}: intensity plot")
    plt.xlabel("pixel (horizontal)")
    plt.ylabel("pixelvalue")
    plt.show()

