import matplotlib.pyplot as plt
import numpy as np
from scipy.signal import find_peaks
from pathlib import Path
import sys

sys.path.append(
    r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis")
from functions import get_x_y, rewriting_data
"""finding:
- the interface over time
- intensity of emulsion & inverse emulsion layer
- ratio of intensity between emulsion & inverse emulsion layer
- avg slope of emulsion & inverse emulsion layer
- 
"""


def cutting_data(x, y, plot):
    x = np.array(x)
    y = np.array(y)

    # end
    outer_peaks, _ = find_peaks(y, prominence=1.5)
    end = 1

    # begin
    length = 30
    begin_y = y[length:120]
    begin_x = x[length:120]
    begin_peaks, _ = find_peaks(begin_y, prominence=2)
    begin_peaks = begin_peaks

    if plot:
        plt.plot(x, y, alpha=0.4, c='orange')
        plt.scatter(x[outer_peaks[-end]], y[outer_peaks[-end]], c='r')
        plt.scatter(x[begin_peaks[0] + length],
                    y[begin_peaks[0] + length],
                    c='g')
        plt.xlabel('height (# pixel)')
        plt.ylabel('intensity (pixelvalue)')
        plt.show()

    # cutting
    y = y[begin_peaks[0] + length:outer_peaks[-end] + 1]
    x = x[begin_peaks[0] + length:outer_peaks[-end] + 1]

    return x, y


oil = 'AP'
# getting data
for percentage in range(60, 71, 10):
    file_path = Path(
        rf"C:\Users\martt\Pictures\digiCamControl\Session1 - 4 oils\{oil}\{percentage}%"
    )
    version_l = [
        f"data 0 h 45 min.csv", f"data 1 h 15 min.csv", f"data 2 h 15 min.csv",
        f"data 3 h 15 min.csv", f"data 5 d.csv", f"data 6 d.csv",
        f"data 7 d.csv", f"data 8 d.csv", f"data 11 d.csv", f"data 13 d.csv",
        f"data 15 d.csv"
    ]
    version_l = [f"data 15 d.csv"]

    for version in version_l:
        x, y = get_x_y(file_path / version)

        # cutting data
        x, y = cutting_data(x, y, plot=False)

        # rewriting data
        # rewriting_data(x, y, file_path / version)
