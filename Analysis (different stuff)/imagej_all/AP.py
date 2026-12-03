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
    r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\26 5 26 confocal\AP"
)
version = "data 60 - oil.csv"
# D = get_D(file_path / version)
# fit(D)

# gly as continuous phase (10-60)
perc_gly = np.array([10, 20, 30, 40, 50, 60])
avg_D_gly = np.array([1.53, 3.57, 5.89, 10.58, 1.48, 1.75])
num_den_gly = (1 / 1857) * np.array([1857, 1528, 698, 211, 562, 287])

# oil as continuous phase (60-90)
perc_oil = np.array([50, 60])
avg_D_oil = np.array([2.40, 2.75])
num_den_oil = (1 / 1857) * np.array([510, 353])

size = 30
# avg D
plt.scatter(perc_gly, avg_D_gly, s=size, label='oil droplets')
plt.scatter(perc_oil, avg_D_oil, s=size, label='gly droplets')
plt.title('AP      Average Diameter')
plt.xlabel('oil percentage (%)')
plt.ylabel('avg Diameter (um)')
plt.legend()
plt.show()

# number density
plt.scatter(perc_gly, num_den_gly, s=size, label='oil droplets')
plt.scatter(perc_oil, num_den_oil, s=size, label='gly droplets')
plt.ylim(-0.05,1.05)
plt.title('AP      Number of droplets (normalised)')
plt.xlabel('oil percentage (%)')
plt.ylabel('number density')
plt.legend()
plt.show()