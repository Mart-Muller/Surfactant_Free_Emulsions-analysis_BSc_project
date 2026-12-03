import numpy as np
import matplotlib.pyplot as plt
import csv
from pathlib import Path


def get_D(path):
    D_l = []
    with open(path, 'r') as csvfile:
        reader = list(csv.reader(csvfile))

        for line in reader[1:]:
            D_l.append(2 * np.sqrt(float(line[1])) / np.pi)

    return D_l


def Results(D_l):
    D_l = np.array(D_l)
    D_l = D_l[D_l < 3.5]
    D_mean = np.mean(D_l)
    D_std = np.std(D_l)

    w = np.ones_like(D_l) * 100 / len(D_l)

    # histogram
    fig, ax = plt.subplots()
    ax.hist(D_l, bins=150, weights=w, range=(0, 50))
    ax.set_xlim(0, 50)
    ax.set_title(f"30% AP - 1 h: Droplet diameter distribution")
    ax.set_xlabel('Diameter ($\mu$m)')
    ax.set_ylabel('Percentage of droplets (%)')
    inset_ax = ax.inset_axes([0.6, 0.7, 0.3, 0.2])
    inset_ax.text(
        0.5,
        0.5,
        f"$D_{{mean}} = {D_mean:.1f} \ \u00B1 \ {D_std:.1f} \ \mu m$",
        ha='center',
        va='center',
        transform=inset_ax.transAxes)
    inset_ax.axis('off')
    save_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis\Dropletsize\Over Time\AP 30%\Only left peak"
    ) / "1 h - left peak.png"
    plt.savefig(save_path)
    plt.show()
    print(f"30 AP% - 1 h: D_mean = {D_mean:.4f} \u00B1 {D_std:.4f} um")

    return


file_path = Path(
    r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\24 4 26 confocal\30% AP over time"
)
version_1 = "30% AP 57 min.csv"
version_2 = "30% AP 58 min.csv"
version_3 = "30% AP 59 min.csv"
version_4 = "30% AP 1 h.csv"

D_1 = get_D(file_path / version_1)
D_2 = get_D(file_path / version_2)
D_3 = get_D(file_path / version_3)
D_4 = get_D(file_path / version_4)
Results(D_1 + D_2 + D_3 + D_4)
