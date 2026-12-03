import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
import csv
from sklearn.mixture import GaussianMixture
from scipy.stats import gamma


def get_D(path):
    D_l = []
    with open(path, 'r') as csvfile:
        reader = list(csv.reader(csvfile))

        for line in reader[1:]:
            D_l.append(2 * np.sqrt(float(line[1])) / np.pi)

    return D_l


def fit(D_l):
    x = np.array(D_l)
    mean_D = np.mean(x)
    number_den = len(x) * 1
    print(f"{mean_D:.2f}")
    print(f"{number_den}")


file_path = Path(
    r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\26 5 26 confocal\50 cst"
)
version = "data 70 - oil.csv"
# D = get_D(file_path / version)
# fit(D)

# gly as continuous phase (10-60)
perc_gly = np.array([30, 50, 60])
avg_D_gly = np.array([2.30, 1.51, 1.50])
num_den_gly = (1 / 1360) * np.array([1037, 1255, 1360])

# oil as continuous phase (60-90)
perc_oil = np.array([70])
avg_D_oil = np.array([4.59])
num_den_oil = (1 / 1360) * np.array([14])

size = 30
# avg D
plt.scatter(perc_gly, avg_D_gly, s=size, label='oil droplets')
# plt.scatter(perc_oil, avg_D_oil, s=size, label='gly droplets')
plt.title('50 cst      Average Diameter')
plt.xlabel('oil percentage (%)')
plt.ylabel('avg Diameter (um)')
plt.legend()
plt.show()

# number density
plt.scatter(perc_gly, num_den_gly, s=size, label='oil droplets')
# plt.scatter(perc_oil, num_den_oil, s=size, label='gly droplets')
plt.ylim(-0.05, 1.05)
plt.title('50 cst      Number of droplets (normalised)')
plt.xlabel('oil percentage (%)')
plt.ylabel('number density')
plt.legend()
plt.show()