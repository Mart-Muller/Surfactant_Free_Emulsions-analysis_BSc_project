import matplotlib.pyplot as plt
import numpy as np
from scipy.signal import find_peaks, peak_widths
from pathlib import Path
import csv
import sys

sys.path.append(
    r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis Laser")
from functions import get_x_y, TSI_value


oil = '50 cst'

if oil == '1000 cst':
    version_l = [
        "0 h 45 min", "1 h 45 min", "2 h 45 min", "4 h 15 min", "1 d", "4 d",
        "6 d", "7 d", "8 d", "11 d", "12 d"
    ]

if oil == '750 cst':
    version_l = [
                    "0 h 30 min", "1 h 30 min", "2 h 30 min", "3 h 30 min",
                    "5 h 0 min", "1 d", "4 d", "6 d", "7 d", "8 d", "11 d", "12 d"
                ]

if oil == '500 cst':
    version_l = [
    '0 h 45 min', '2 h 15 min', '3 h 45 min', '1 d', '4 d', '6 d', '7 d',
    '8 d', '11 d'
    ]

if oil == '50 cst':
    version_l = ['1 h', '2 h 30 min', '1 d', '4 d', '6 d', '7 d']
    ratio_l = [1, 0.8, 0.7, 0.55, 0.45, 0.3, 0.15, 0.15]

if oil == 'AR':
    version_l = [
        "0 h 45 min", "1 h 15 min", "2 h 15 min", "3 h 45 min", "5 d", "6 d",
        "7 d", "8 d", "11 d", "13 d", '15 d'
        ]

if oil == 'AP':
    version_l = [
        "0 h 45 min", "1 h 15 min", "2 h 15 min", "3 h 15 min", "5 d", "6 d",
        "7 d", "8 d", "11 d", "13 d", '15 d'
    ]


colors = plt.cm.YlOrRd(np.linspace(0.1, 0.7, len(version_l)))
for percentage in range(10, 81, 10):
    for n in range(len(version_l)):

        
        file_path = Path(
            rf"c:\Users\martt\Pictures\digiCamControl\Session2 - Sigma oils\{oil}\{percentage}%"
        )
        version = f"data {version_l[n]}.csv"

        # start
        x_start, y_start = get_x_y(file_path / f"data {version_l[0]}.csv")
        x, y = get_x_y(file_path / version)

        # find TSI
        if n == 0:
            TSI = TSI_value(y_start,
                            y,
                            ratio_l[int((percentage - 10) / 10)],
                            ratio_l[int((percentage - 10) / 10)],
                            start_plot=True,
                            o_color=colors[n])
        else:
            TSI = TSI_value(y_start,
                            y,
                            ratio_l[int((percentage - 10) / 10)],
                            ratio_l[int((percentage - 10) / 10)],
                            start_plot=False,
                            o_color=colors[n])
    plt.xlabel('Height (pixels)')
    plt.ylabel('Intensity (pixelvalue)')
    plt.title(f"Intensity over the emulsion height - {percentage}% {oil}")
    plt.savefig(
        rf"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Presentations\TSI & IH\{oil}\TSI visualization\{percentage}%"
    )
    plt.show()
