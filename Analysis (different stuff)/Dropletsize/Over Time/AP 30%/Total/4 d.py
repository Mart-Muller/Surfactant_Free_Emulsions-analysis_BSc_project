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
    
    # histogram
    fig, ax = plt.subplots()
    ax.hist(D_l, bins=100, weights=w, range=(0,50))
    ax.set_xlim(0, 50)
    ax.set_title(f"30% AP - 4 days: Droplet diameter distribution")
    ax.set_xlabel('Diameter ($\mu$m)')
    ax.set_ylabel('Percentage of droplets (%)')
    inset_ax = ax.inset_axes([0.6, 0.7, 0.3, 0.2])
    inset_ax.text(0.5, 0.5, f"$D_{{mean}} = {D_mean:.1f} \ \u00B1 \ {D_std:.1f} \ \mu m$",
                ha='center', va='center', transform=inset_ax.transAxes)
    inset_ax.axis('off')    
    save_path = Path(r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis\Dropletsize\Over Time\AP 30%\Total") / "4 d.png"
    plt.savefig(save_path)
    plt.show()
    print(f"30 AP% - 3 h: D_mean = {D_mean:.4f} \u00B1 {D_std:.4f} um")

    # plot
    perc, bin_edges = np.histogram(D_l, bins=70, weights=w, range=(0,50))
    bin_centers = 0.5 * (bin_edges[:-1] + bin_edges[1:])
    plt.plot(bin_centers, perc)
    plt.xlim(0, 50)
    plt.title(f"30% AP - 4 days: Droplet diameter distribution")
    plt.xlabel('Diameter ($\mu$m)')
    plt.ylabel('Percentage of droplets (%)')
    plt.show()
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
D_5 = get_D(file_path/version_5)
D_6 = get_D(file_path/version_6)
D_7 = get_D(file_path/version_7)
D_8 = get_D(file_path/version_8)
Results(D_1 + D_2 + D_3 + D_4 + D_5 + D_6 + D_7 + D_8)