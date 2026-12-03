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
    
    D_l_p = D_l[D_l>4.16]
    D_mean_p = np.mean(D_l_p)
    
    D_l_left = D_l[D_l<4.16]
    D_mean_left = np.mean(D_l_left)

    perc_peak = (100/len(D_l)) * len(D_l_p)
    perc_left = 100 - perc_peak
 
    # finding number of droplets per microliter
    N = 0.3 * perc_peak*10**(-2) * (10**(-3))**3 /((4/3) * np.pi * (0.5 * D_mean_p * 10**(-6))**3)\
        + 0.3 * perc_left*10**(-2) * (10**(-3))**3 /((4/3) * np.pi * (0.5 * D_mean_left * 10**(-6))**3)
    
    N_p = 0.3 * perc_peak*10**(-2) * (10**(-3))**3 /((4/3) * np.pi * (0.5 * D_mean_p * 10**(-6))**3)
    N_l = 0.3 * perc_left*10**(-2) * (10**(-3))**3 /((4/3) * np.pi * (0.5 * D_mean_left * 10**(-6))**3)
    print(N)
    print(f"30% AP - 1 h 30 min:\n N_p = {N_p}\n N_l = {N_l}")

    return


file_path = Path(r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\29 4 26 confocal\30% AP")
version_1 = "30 AP 4.csv"
version_2 = "30 AP 5.csv"
version_3 = "30 AP 6.csv"
version_4 = "30 AP 7.csv"
version_5 = "30 AP 8.csv"
version_6 = "30 AP 9.csv"
version_7 = "30 AP 10.csv"
version_8 = "30 AP 11.csv"

D_1 = get_D(file_path/version_1)
D_2 = get_D(file_path/version_2)
D_3 = get_D(file_path/version_3)
D_4 = get_D(file_path/version_4)
Results(D_1 + D_2 + D_3 + D_4)