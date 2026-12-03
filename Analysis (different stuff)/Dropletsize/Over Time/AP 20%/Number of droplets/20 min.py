import numpy as np
import matplotlib.pyplot as plt
import csv
from pathlib import Path


def get_D(path):
    D_l = []
    with open(path, 'r') as csvfile:
        reader = list(csv.reader(csvfile))

        for line in reader[1:]:        
            D_l.append(2*np.sqrt(float(line[1]))/np.pi)

    return D_l

def Results(D_l):
    D_l = np.array(D_l)
    D_mean = np.mean(D_l)
 
    # finding number of droplets per microliter
    N = 0.2 * (10**(-3))**3 /((4/3) * np.pi * (0.5 * D_mean * 10**(-6))**3)
    print(f"20% AP - 20 min: N = {N:.2e}")
    print(N)

    return


file_path = Path(r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\24 4 26 confocal\20% AP over time")
version_1 = "20% AP 20 min.csv"
version_2 = "20% AP 22 min.csv"
version_3 = "20% AP 23 min.csv"
version_4 = "20% AP 24 min.csv"
version_5 = "20% AP 25 min.csv"

D_1 = get_D(file_path/version_1)
D_2 = get_D(file_path/version_2)
D_3 = get_D(file_path/version_3)
D_4 = get_D(file_path/version_4)
D_5 = get_D(file_path/version_5)
Results(D_1 + D_2 + D_3 + D_4 + D_5)