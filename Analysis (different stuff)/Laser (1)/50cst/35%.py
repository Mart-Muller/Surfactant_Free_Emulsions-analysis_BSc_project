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
        outer_peaks, _ = find_peaks(y, prominence=4)
        back = 2
        begin = 0
        end = 1
        length = 100

        zoom_y = y[outer_peaks[-back] - length:outer_peaks[-back] + length]
        zoom_x = x[outer_peaks[-back] - length:outer_peaks[-back] + length]

        # # finding begin
        begin_y = y[0:90]
        begin_x = x[0:90]
        begin_peaks, _ = find_peaks(begin_y, prominence=1)

        # plot with zoom and begin/end peaks
        plt.plot(x, y, alpha=0.4, c='orange')
        plt.plot(zoom_x, zoom_y, c='blue', label='zoom')
        plt.scatter(begin_peaks, begin_y[begin_peaks], c='green')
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
        smooth_peaks, _ = find_peaks(smooth, prominence=1)
        plt.plot(zoom_x, smooth, c='blue')
        plt.scatter(outer_peaks[-back] - length + smooth_peaks,
                    smooth[smooth_peaks],
                    c='r',
                    s=20)
        plt.show()

        # results
        print(
            f"smooth: {(smooth_peaks[-1] + outer_peaks[-back] - length - outer_peaks[begin]) / (outer_peaks[-end] - outer_peaks[begin])}"
        )

        b = 92
        print(
            f"begin: {(smooth_peaks[-1] + outer_peaks[-back] - length - b) / (outer_peaks[-end] - b)}"
        )

        print(
            f"middle: {(1828 - outer_peaks[begin]) / (outer_peaks[-end] - outer_peaks[begin])}"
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

    return (smooth_peaks[-1] + outer_peaks[-back] - length -
            outer_peaks[begin]) / (outer_peaks[-end] - outer_peaks[begin])


n = 41


def everything():
    height_ratio = [0.7573756054601497, 0.7674520069808028, 0.7601395551679023, 0.7679269882659713, 0.7625649913344887,\
                    0.7599480968858131, 0.7595698924731182, 0.7572105036590615, 0.7550668391548081, 0.7551457975986278,\
                        0.756266205704408, 0.7532299741602068, 0.7566638005159071, 0.7530068728522337, 0.7534423407917383,\
                            0.7517182130584192, 0.7472103004291846, 0.7574193548387097, 0.7535422928295405, 0.7515047291487532,\
                                0.7504295532646048, 0.7544010304851868, 0.7526835551738944, 0.7505367110347789, 0.7532188841201717,\
                                    0.7472103004291846, 0.7512864493996569, 0.7544086021505376, 0.7541971588463194, 0.750966079862602,\
                                        0.7502145922746781, 0.7506437768240344, 0.7515021459227468, 0.7497850386930353, 0.7534423407917383,\
                                            10, 0.7492486045513096, 0.7509644234890699, 0.7494628276751182, 0.7477399913904433]
    for n in range(5, 5):
        file_path = Path(
            r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\13 5 26 laser\50cst 35%"
        )
        version = f"data 00{str(n)}.csv"

        x, y = get_x_y(file_path / version)
        ratio = find_stuff(x, y, method='min')
        height_ratio.append(ratio)
    for n in range(10, 41):
        file_path = Path(
            r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\13 5 26 laser\50cst 35%"
        )
        version = f"data 0{str(n)}.csv"

        x, y = get_x_y(file_path / version)
        ratio = find_stuff(x, y, method='min')
        height_ratio.append(ratio)

    return height_ratio


def interface_plot():
    time_l = (1 / 12) * np.array(list(range(1, 43)))
    time_l = np.delete(time_l, [8, 9, 10])
    height_ratio_l = everything()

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
    r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\13 5 26 laser\50cst 35%"
)
version = f"data 0{n}.csv"

x, y = get_x_y(file_path / version)
find_stuff(x, y, method='min')
