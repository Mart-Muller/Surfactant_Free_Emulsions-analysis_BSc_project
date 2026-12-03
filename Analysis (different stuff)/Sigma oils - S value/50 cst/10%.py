import matplotlib.pyplot as plt
import numpy as np
from scipy.signal import find_peaks
from pathlib import Path
import sys
sys.path.append(r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis")
from functions import get_x_y, S_value, rewriting_data

"""data 45 min is de eerste.
"""

def cutting_data(x, y):
    x = np.array(x)
    y = np.array(y)

    # end
    outer_peaks, _ = find_peaks(y, prominence=2)
    end = 1

    # begin
    begin_y = y[0:120]
    begin_x = x[0:120]
    begin_peaks, _ = find_peaks(begin_y, prominence=1)
    begin_peaks = begin_peaks

    plt.plot(x, y, alpha=0.4, c='orange')
    plt.scatter(x[outer_peaks[-end]], y[outer_peaks[-end]], c='r')
    plt.scatter(x[begin_peaks[0]], y[begin_peaks[0]], c='g')
    plt.xlabel('height (# pixel)')
    plt.ylabel('intensity (pixelvalue)')
    plt.show()

    # cutting
    y = y[begin_peaks[0]:outer_peaks[-end]+1]
    x = x[begin_peaks[0]:outer_peaks[-end]+1]

    return x, y


# y start
file_path = Path(
    r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\28 5 26 laser\50 cst\10%")
version = f"data 1 h.csv"
x_start, y_start = get_x_y(file_path / version)


# S_value list. We are at 2 h 30 min
S_l = np.array([0.0014812835929762765])
d_l = np.array([2.5/24])


# getting data
file_path = Path(
    r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\28 5 26 laser\50 cst\10%")
version = f"data 2 h 30 min.csv"
x, y = get_x_y(file_path / version)

# cutting data
# x, y = cutting_data(x, y)

# rewriting data
######rewriting_data(x, y, file_path / version)

# finding S_value
S = S_value(y_start, y)
print(S)