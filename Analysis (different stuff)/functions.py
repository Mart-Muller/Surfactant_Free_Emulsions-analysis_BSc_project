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


def get_data(path):
    im = Image.open(path)
    img_array = np.array(im)

    pvalue_per_height = np.mean(img_array, axis=(1, 2))

    plt.plot(pvalue_per_height[::-1], '-')
    plt.title(f"Iintensity plot")
    plt.xlabel("pixel (horizontal)")
    plt.ylabel("pixelvalue")
    plt.show()

    return pvalue_per_height


def rewriting_data(x, y, file):
    data = np.column_stack((x, y))
    np.savetxt(
        file,
        data,
        delimiter=",",
        header="x,y",
        comments=""
    )


def find_stuff(x, y, method):
    x = np.array(x)
    y = np.array(y)

    # minima detectie
    if method == 'min':
        intens = '_'
        outer_peaks, _ = find_peaks(y, prominence=3)
        back = 3
        begin = 0
        end = 1
        length = 35

        zoom_y = y[outer_peaks[-back] - length:outer_peaks[-back] + length]
        zoom_x = x[outer_peaks[-back] - length:outer_peaks[-back] + length]

        # # finding begin
        begin_length = 50
        begin_y = y[begin_length:120]
        begin_x = x[begin_length:120]
        begin_peaks, _ = find_peaks(begin_y, prominence=1)
        begin_peaks = begin_peaks + begin_length

        # plot with zoom and begin/end peaks
        plt.plot(x, y, alpha=0.4, c='orange')
        plt.plot(zoom_x, zoom_y, c='blue', label='zoom')
        # plt.scatter(outer_peaks, y[outer_peaks], c='r')
        # plt.scatter(outer_peaks[begin], y[outer_peaks[begin]], c='r')
        plt.scatter(outer_peaks[-end], y[outer_peaks[-end]], c='r')
        plt.scatter(outer_peaks[-back], y[outer_peaks[-back]], c='r')
        plt.scatter(begin_peaks[0],
                    begin_y[begin_peaks[0] - begin_length],
                    c='green')
        plt.title("../..    AP/Gly - intensity spectrum")
        plt.xlabel("Height (pixel)")
        plt.ylabel("Intensity (pixelvalue)")
        plt.legend()
        plt.show()

        # finding peaks in smooth data
        window = 50
        smooth = np.convolve(zoom_y, np.ones(window) / window, mode='same')
        smooth_peaks, _ = find_peaks(smooth, prominence=1)
        plt.plot(zoom_x, smooth, c='blue')
        plt.title("middle peak")
        plt.scatter(outer_peaks[-back] - length + smooth_peaks,
                    smooth[smooth_peaks],
                    c='r',
                    s=20)
        plt.show()

        # results
        print(
            f"smooth: {(smooth_peaks[-1] + outer_peaks[-back] - length - begin_peaks[0]) / (outer_peaks[-end] - begin_peaks[0])}"
        )

        b = 115
        print(
            f"begin: {(smooth_peaks[-1] + outer_peaks[-back] - length - b) / (outer_peaks[-end] - b)}"
        )

        print(
            f"middle: {(1355 - begin_peaks[0]) / (outer_peaks[-end] - begin_peaks[0])}"
        )

        print(
            f"middle (same): {(260 - begin_peaks[0]) / (outer_peaks[-end] - begin_peaks[0])}"
        )

        print(
            f"middle & end: {(875 - outer_peaks[begin]) / (2264 - outer_peaks[begin])}"
        )

        print(
            f"end: {(smooth_peaks[-1] + outer_peaks[-back] - length - begin_peaks[0]) / (2280 - begin_peaks[0])}"
        )

        print(
            f"smooth(1): {(smooth_peaks[-1] + outer_peaks[-back] - length - begin_peaks[0]) / (outer_peaks[-end] - begin_peaks[0])}"
        )

    if method == 'intensity':
        height_ratio_l = [
            0.970, 0.979, 0.777, 0.458, 0.666, 0.366, 0.212, 0.213, 0.135
        ]
        outer_peaks, _ = find_peaks(y, prominence=3)
        back = 2
        begin = 0
        end = 1
        length = 35

        # finding begin
        begin_length = 50
        begin_y = y[begin_length:120]
        begin_peaks, _ = find_peaks(begin_y, prominence=1)
        begin_peaks = begin_peaks + begin_length

        first_layer_intens = np.mean(
            y[begin_peaks[0]:int(height_ratio_l[8] *
                                 (outer_peaks[-end] - begin_peaks[0]))])

        print(f"{first_layer_intens:.2f}")

    return


def S_value(y_start_work, y_work):
    """y_start en y moeten allebei slechts bestaan uit waardes
    van beginpunt (begin[peaks[0]]) tot eindpunt (outer_peaks[-end]).
    """
    y_start = np.asarray(y_start_work)
    y = np.asarray(y_work)
    
    n = min(len(y_start), len(y))
    diff = np.abs(y[:n] - y_start[:n])
    S_mean = np.mean(diff)
    S_value = S_mean / n

    return S_value