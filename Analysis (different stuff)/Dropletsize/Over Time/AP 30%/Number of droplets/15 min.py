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
    D_std = np.std(D_l)

    w = np.ones_like(D_l) * 100 / len(D_l)
    
    print(f"30 AP% - 15 min: D_mean = {D_mean:.4f} \u00B1 {D_std:.4f} um")

    # finding number of droplets per microliter
    N = 0.3 * (10**(-3))**3 /((4/3) * np.pi * (0.5 * D_mean * 10**(-6))**3)
    print(f"30% AP - 15 min: N = {N:.2e}")
    print(N)
    
    return


file_path = Path(r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\24 4 26 confocal\30% AP over time")
version_1 = "30% AP 12 min.csv"
version_2 = "30% AP 15 min.csv"
version_3 = "30% AP 16 min.csv"
version_4 = "30% AP 17 min.csv"

D_1 = get_D(file_path/version_1)
D_2 = get_D(file_path/version_2)
D_3 = get_D(file_path/version_3)
D_4 = get_D(file_path/version_4)
Results(D_1 + D_2 + D_3 + D_4)