import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
import csv
from scipy.signal import find_peaks


def get_x_y(path):
    x_l = []
    y_l = []
    with open(path, 'r') as csvfile:
        reader = list(csv.reader(csvfile))

        for line in reader[17:]:
            x_l.append(float(line[0]))
            y_l.append(float(line[1]))

    return x_l, y_l


def plot(x, y):
    x = np.array(x)
    y = (1000/2850.3) * np.array(y)

    peaks, _ = find_peaks(y, prominence=20)
    print(x[peaks])

    plt.plot(x, y, '-')
    plt.scatter(x[peaks], y[peaks], c='r', s=5)
    plt.title("Raman spectroscopy: AP1000")
    plt.xlabel("Raman shift (1/cm)")
    plt.ylabel("Intensity (normalized)")
    plt.show()


file_path = Path(
    r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\20 5 26 laser\Raman Spectra"
)
AP_version = r"AP1000--Spectrum--005--Spec.Data 1.csv"
AR_version = r"AR1000--Spectrum--002--Spec.Data 1.csv"
fifty_cst_version = r"Sigma50cst--Spectrum--008--Spec.Data 1.csv"

shift, intens = get_x_y(file_path / fifty_cst_version)
plot(shift, intens)
