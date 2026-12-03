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


def resize_array(arr, new_length):
    old_x = np.linspace(0, 1, len(arr))
    new_x = np.linspace(0, 1, new_length)
    return np.interp(new_x, old_x, arr)


def TSI_value(y_start, y, inter_ratio_start, inter_ratio, start_plot, o_color):
    """Ga ervan uit de emulsielaag dezelfde intensiteit heeft over tijd."""
    y_start = np.asarray(y_start)
    y = np.asarray(y)

    # # resize method
    N = max(len(y), len(y_start))
    y = resize_array(y, N)
    y_start = resize_array(y_start, N)

    # non resize method
    # n = min(len(y_start), len(y))
    # y_start = y_start[:n]
    # y = y[:n]
    
    # normalisation (emulsion layer is upper layer now)
    y_start = y_start / np.mean(y_start[int(inter_ratio_start*len(y_start)):])
    y = y / np.mean(y[int(inter_ratio*len(y)):])

    # if start_plot:
    #     plt.plot(list(range(len(y_start))), y_start, c=o_color, alpha=1)
    
    # else:    
    #     plt.plot(list(range(len(y))), y, c=o_color, alpha=0.3)
    # plt.show()

    return np.sqrt(np.mean((y - y_start)**2))

    