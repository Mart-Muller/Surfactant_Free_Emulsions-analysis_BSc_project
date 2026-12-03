import matplotlib.pyplot as plt
import numpy as np
from scipy.signal import find_peaks
from pathlib import Path
import csv
from PIL import Image


def get_x_y(path):
    line_l = []
    pixel_l = []
    with open(path, 'r') as csvfile:
        reader = list(csv.reader(csvfile))

        for line in reader[1:]:
            line_l.append(float(line[0]))
            pixel_l.append(float(line[1]))

    return line_l, pixel_l


def find_stuff(x, y, method):
    x = np.array(x)
    y = np.array(y)

    # maximum detectie
    if method == 'max':
        intens = '_'
        smooth_peaks, _ = find_peaks(y, prominence=5)
        # print("x", peaks)
        # print("y", y[peaks])
        # print(f"ratio = {(peaks[-3] - peaks[0])/(peaks[-2] - peaks[0])}")

        # plot
        plt.plot(x, y, alpha=0.4, c='orange', label="original")
        plt.scatter(smooth_peaks[0], y[smooth_peaks[0]], c='r')
        plt.scatter(smooth_peaks[-2], y[smooth_peaks[-2]], c='r')
        plt.title("20/80    50 cst./Gly - phase seperation")
        plt.xlabel("Distance (pixel)")
        plt.ylabel("Intensity (pixelvalue)")
        plt.legend()
        plt.show()

        # handmatig
        print(
            f"{(2570 - smooth_peaks[0]) / (smooth_peaks[-2] - smooth_peaks[0])}"
        )

    # minima detectie
    if method == 'min':
        intens = '_'
        outer_peaks, _ = find_peaks(y, prominence=5)
        back = 1
        begin = 0
        end = 1
        length = 25

        zoom_y = y[outer_peaks[-back] - length:outer_peaks[-back] + length]
        zoom_x = x[outer_peaks[-back] - length:outer_peaks[-back] + length]

        # plot with zoom and begin/end peaks
        plt.plot(x, y, alpha=0.4, c='orange')
        plt.plot(zoom_x, zoom_y, c='blue', label='zoom')
        plt.scatter(outer_peaks[begin], y[outer_peaks[begin]], c='r')
        plt.scatter(outer_peaks[-end], y[outer_peaks[-end]], c='r')
        plt.scatter(outer_peaks[-back], y[outer_peaks[-back]], c='r')
        plt.title("10/90    50 cst./Gly - phase seperation")
        plt.xlabel("Distance (pixel)")
        plt.ylabel("Intensity (pixelvalue)")
        plt.legend()
        plt.show()

        # finding peaks in smooth data
        window = 30
        smooth = np.convolve(zoom_y, np.ones(window) / window, mode='same')
        smooth_peaks, _ = find_peaks(smooth, prominence=0.1)
        plt.plot(zoom_x, smooth, c='blue')
        plt.scatter(outer_peaks[-back] - length + smooth_peaks,
                    smooth[smooth_peaks],
                    c='r',
                    s=20)
        plt.show()

        # results
        print(
            f"raw: {(outer_peaks[-back] - outer_peaks[begin]) / (outer_peaks[-end] - outer_peaks[begin])}"
        )
        print(
            f"smooth: {(smooth_peaks[-1] + outer_peaks[-back] - length - outer_peaks[begin]) / (outer_peaks[-end] - outer_peaks[begin])}"
        )

        print(
            f"handmatig: {(2838 - outer_peaks[begin]) / (outer_peaks[-end] - outer_peaks[begin])}"
        )


    return (smooth_peaks[-1] + outer_peaks[-back] - length - outer_peaks[begin]) / (outer_peaks[-end] - outer_peaks[begin])


def find_everything():
    height_ratio = [0.996462681287584, 0.9868607954545454, 0.9832977967306326]
    for n in range(4, 8):
        file_path = Path(
            r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\18 5 26 laser\10% 50 cst"
        )
        version = f"data 00{str(n)}.csv"

        x, y = get_x_y(file_path / version)
        ratio = find_stuff(x, y, method='min')
        height_ratio.append(ratio)
    for n in range(11, 43):
        file_path = Path(
            r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\18 5 26 laser\10% 50 cst"
        )
        version = f"data 0{str(n)}.csv"

        x, y = get_x_y(file_path / version)
        ratio = find_stuff(x, y, method='min')
        height_ratio.append(ratio)
    
    return height_ratio


def interface_plot():
    time_l = (1 / 12) * np.array(list(range(1, 43)))
    time_l = np.delete(time_l, [8, 9, 10])
    height_ratio_l = find_interface_res()

    print(time_l)
    print(height_ratio_l)

    plt.plot(time_l, height_ratio_l, 'o-', markersize=3)
    plt.title(f"10% 50cst: The interface-height over time")
    # plt.axhline(0.9143426294820717, c='orange', linestyle='dotted', label='after 3 days')
    # plt.ylim(0.75, 1)
    plt.xlabel("time (h)")
    plt.ylabel("ratio")
    plt.savefig(f"50cst. 10% - interface plot.jpg")
    plt.show()
    


file_path = Path(
    r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\20 5 26\40% 500 cst"
)
version = f"data 012.csv"

x, y = get_x_y(file_path / version)
ratio = find_stuff(x, y, method='min')