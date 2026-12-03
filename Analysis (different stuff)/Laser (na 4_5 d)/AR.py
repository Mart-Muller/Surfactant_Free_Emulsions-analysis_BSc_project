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

    # minima detectie
    if method == 'min':
        intens = '_'
        outer_peaks, _ = find_peaks(y, prominence=3)
        back = 2
        begin = 0
        end = 1
        length = 80

        zoom_y = y[outer_peaks[-back] - length:outer_peaks[-back] + length]
        zoom_x = x[outer_peaks[-back] - length:outer_peaks[-back] + length]

        # # finding begin
        begin_length = 50
        begin_y = y[begin_length:100]
        begin_x = x[begin_length:100]
        begin_peaks, _ = find_peaks(begin_y, prominence=2)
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
        plt.title("70/30    500 cst./Gly - intensity spectrum")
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

        b = 92
        print(
            f"begin: {(smooth_peaks[-1] + outer_peaks[-back] - length - b) / (outer_peaks[-end] - b)}"
        )

        print(
            f"middle: {(1790 - begin_peaks[0]) / (outer_peaks[-end] - begin_peaks[0])}"
        )

        print(
            f"middle (same): {(353 - begin_peaks[0]) / (outer_peaks[-end] - begin_peaks[0])}"
        )

        print(
            f"middle & end: {(2740 - outer_peaks[begin]) / (2372 - outer_peaks[begin])}"
        )

        print(
            f"end: {(smooth_peaks[-1] + outer_peaks[-back] - length - begin_peaks[0]) / (2510 - begin_peaks[0])}"
        )

        print(
            f"smooth(1): {(smooth_peaks[-1] + outer_peaks[-back] - length - begin_peaks[0]) / (outer_peaks[-end] - begin_peaks[0])}"
        )

    if method == 'intensity':
        outer_peaks, _ = find_peaks(y, prominence=3)
        back = 2
        begin = 0
        end = 1
        length = 35

        # # finding begin
        begin_length = 50
        begin_y = y[begin_length:120]
        begin_x = x[begin_length:120]
        begin_peaks, _ = find_peaks(begin_y, prominence=1)
        begin_peaks = begin_peaks + begin_length

        full_intens = np.mean(y[begin_peaks[0]:outer_peaks[-end]])
        print(f"{full_intens:.2f}")

    return


def intensity_plot():
    intens_l = [49.88, 34.56, 30.68, 16.93, 49.34, 58.69, 58.74, 60.85, 56.55]

    ratio_l = [10, 20, 30, 40, 50, 60, 70, 80, 90]
    plt.plot(ratio_l, intens_l, 'o', markersize=5)
    plt.title(f"AR: Mean Intensity per height")
    plt.ylim(10,108)
    plt.xlabel('oil percentage (%)')
    plt.ylabel('pixelvalue (#)')
    # plt.savefig(f"40% 50cst. Mean Intensity of emulsion layer.jpg")
    plt.show()


def interface_plot():
    ratio_l = [10, 20, 30, 40, 50, 60, 70, 80, 90]
    height_ratio_l = [0.944, 0.954, 0.964, 0.982, 0.852, 0.843, 0.845, 0.843, 0.797]
    second_ratio_l = [10, 20, 30, 40, 50]
    second_height_ratio_l = [0.609, 0.483, 0.471, 0.532, 0.126]
    substance_ratio_l = [0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2, 0.1]

    plt.plot(ratio_l,
             height_ratio_l,
             'o',
             markersize=5,
             label="upper interface height")
    plt.plot(second_ratio_l,
             second_height_ratio_l,
             'o',
             markersize=5,
             label="lower interface height")
    plt.plot(ratio_l,
             substance_ratio_l,
             linestyle='dotted',
             c='grey',
             label="volume ratio")
    # plt.axhline(0.7742530431575064, c='green', linestyle='dotted', label='after 5 days')
    plt.title(f"AR - Interface-height")
    plt.xlabel("oil percentage (%)")
    plt.ylabel("height ratio")
    # plt.ylim(0,1)
    plt.legend()
    # plt.savefig(f"500cst. 50% - Interface height.jpg")
    plt.show()


# file_path = Path(
#     r"C:\Users\martt\Pictures\digiCamControl\Session1\AR\everything"
# )

# for n in range(10, 91, 10):
#     version = f"data {str(n)}.csv"

#     x, y = get_x_y(file_path / version)
#     find_stuff(x, y, method='intensity')


intensity_plot()