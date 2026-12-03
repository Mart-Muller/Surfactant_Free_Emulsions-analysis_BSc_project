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
    r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\26 5 26 confocal\500 cst"
)
version = "data 90 - oil.csv"
# D = get_D(file_path / version)
# fit(D)

# gly as continuous phase (10-60)
perc_gly = np.array([10, 20, 30, 40, 50, 60])
avg_D_gly = np.array([1.27, 2.49, 3.59, 15.58, 3.09, 1.80])
num_den_gly = (1 / 3879) * np.array([1594, 1565, 598, 226, 278, 44])

# oil as continuous phase (60-90)
perc_oil = np.array([60, 70, 80, 90])
avg_D_oil = np.array([2.91, 2.56, 2.88, 3.56])
num_den_oil = (1 / 3879) * np.array([3879, 1860, 622, 153])

size = 30
# avg D
plt.scatter(perc_gly, avg_D_gly, s=size, label='oil droplets')
plt.scatter(perc_oil, avg_D_oil, s=size, label='gly droplets')
plt.title('500 cst      Average Diameter')
plt.xlabel('oil percentage (%)')
plt.ylabel('avg Diameter (um)')
plt.legend()
plt.show()

# number density
plt.scatter(perc_gly, num_den_gly, s=size, label='oil droplets')
plt.scatter(perc_oil, num_den_oil, s=size, label='gly droplets')
plt.title('500 cst      Number of droplets (normalised)')
plt.xlabel('oil percentage (%)')
plt.ylabel('number density')
plt.legend()
plt.show()