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


def find_stuff(x, y, method):
    x = np.array(x)
    y = np.array(y)
    x = x[0:3000]
    y = y[0:3000]

    # minima detectie
    if method == 'min':
        intens = '_'
        outer_peaks, _ = find_peaks(y, prominence=5.5)
        back = 2
        begin = 0
        end = 1
        length = 50

        zoom_y = y[outer_peaks[-back] - length:outer_peaks[-back] + length]
        zoom_x = x[outer_peaks[-back] - length:outer_peaks[-back] + length]

        # # finding begin
        begin_length = 50
        begin_y = y[begin_length:100]
        begin_x = x[begin_length:100]
        begin_peaks, _ = find_peaks(begin_y, prominence=1)
        begin_peaks = begin_peaks + begin_length

        # plot with zoom and begin/end peaks
        plt.plot(x, y, alpha=0.4, c='orange')
        plt.plot(zoom_x, zoom_y, c='blue', label='zoom')
        plt.scatter(outer_peaks, y[outer_peaks], c='r')
        plt.scatter(begin_peaks[0], begin_y[begin_peaks[0] - begin_length], c='green')
        # plt.scatter(outer_peaks[begin], y[outer_peaks[begin]], c='r')
        # plt.scatter(outer_peaks[-end], y[outer_peaks[-end]], c='r')
        # plt.scatter(outer_peaks[-back], y[outer_peaks[-back]], c='r')
        plt.title("10/90    50 cst./Gly - phase seperation")
        plt.xlabel("Distance (pixel)")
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

        b = 92
        print(
            f"begin: {(smooth_peaks[-1] + outer_peaks[-back] - length - b) / (outer_peaks[-end] - b)}"
        )

        print(
            f"middle: {(2882 - begin_peaks[0]) / (outer_peaks[-end] - begin_peaks[0])}"
        )

        print(
            f"middle & end: {(1838 - outer_peaks[begin]) / (2372 - outer_peaks[begin])}"
        )

        print(
            f"end: {(smooth_peaks[-1] + outer_peaks[-back] - length - outer_peaks[begin]) / (2370 - outer_peaks[begin])}"
        )

        print(
            f"smooth(1): {(smooth_peaks[-1] + outer_peaks[-back] - length - begin_peaks[0]) / (outer_peaks[-end] - begin_peaks[0])}"
        )

    return


def intensity_plot():
    intens_low = []
    intens_high = []

    # finding intensity
    for n in range(1, 10):
        i = f"00{str(n)}"
        file_path = Path(
            r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\11 5 26 laser\40%"
        )
        version = f"data {i}.csv"

        x, y = get_x_y(file_path / version)
        i_low, i_high = find_stuff(x, y, method='intensity')
        intens_low.append(i_low)
        intens_high.append(i_high)
    for n in range(10, 50):
        i = f"0{str(n)}"
        file_path = Path(
            r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\11 5 26 laser\40%"
        )
        version = f"data {i}.csv"

        x, y = get_x_y(file_path / version)
        intensity = find_stuff(x, y, method='intensity')
        intens_low.append(i_low)
        intens_high.append(i_high)

    time = (1 / 12) * np.array(list(range(1, 50)))
    plt.plot(time, intens_inter, 'o-', markersize=3)
    plt.title(f"40% 50cst: Mean Intensity of emulsion layer")
    # plt.ylim(36,62)
    plt.xlabel('time (h)')
    plt.ylabel('pixelvalue')
    plt.savefig(f"40% 50cst. Mean Intensity of emulsion layer.jpg")
    plt.show()


def interface_plot():
    height_ratio_l = [1, 1, 0.992, 0.993, 0.994,\
                      0.992, 0.991, 0.989, 0.988, 0.986,\
                      0.989, 0.985, 0.984, 0.981, 0.978,\
                      0.979, 0.978, 0.978, 0.978
    ]
    time_l = np.concatenate([
    np.arange(1, 8) / 12,
    np.arange(4, 7) / 6,
    np.arange(5, 13) / 4,
    [14/4]])
    time_l += 24 / 60

    plt.plot(time_l, height_ratio_l, 'o-', markersize=3)  #, label="10%")
    # plt.axhline(0.7742530431575064, c='green', linestyle='dotted', label='after 5 days')
    plt.title(f"500cst. 40% - Interface-height over time")
    plt.xlabel("time (h)")
    plt.ylabel("height ratio")
    # plt.ylim(0,1)
    # plt.legend(loc = 'lower right')
    # plt.savefig(f"500cst. 50% - Interface height.jpg")
    plt.show()


# file_path = Path(
#     r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\21 5 26 laser\40% 500 cst (dye)"
# )
# version = f"data 019.csv"

# x, y = get_x_y(file_path / version)
# find_stuff(x, y, method='min')

interface_plot()



