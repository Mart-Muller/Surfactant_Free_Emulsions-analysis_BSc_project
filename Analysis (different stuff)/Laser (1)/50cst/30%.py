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


def find_stuff(x, y, method, ratio):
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
        plt.title("30/80    50 cst./Gly - phase seperation")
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
        print(outer_peaks)
        neg_y = -y
        lows, _ = find_peaks(neg_y, prominence=5)
        back = 2
        begin = 0
        end = 1
        length = 550
        zoom_neg_y = neg_y[lows[-back] - length:lows[-back]]
        zoom_x = x[lows[-back] - length:lows[-back]]

        # plot with zoom and begin/end peaks
        plt.plot(x, -neg_y, alpha=0.4, c='orange')
        plt.plot(zoom_x, -zoom_neg_y, c='blue', label='zoom')
        plt.scatter(outer_peaks[begin], y[outer_peaks[begin]], c='r')
        plt.scatter(outer_peaks[-end], y[outer_peaks[-end]], c='r')
        # plt.scatter(outer_peaks[-end - 1], y[outer_peaks[-end - 1]], c='r')
        plt.title("30/80    50 cst./Gly - phase seperation")
        plt.xlabel("Distance (pixel)")
        plt.ylabel("Intensity (pixelvalue)")
        plt.legend()
        plt.show()

        # finding peaks in raw data
        new_y = -zoom_neg_y
        raw_peaks, _ = find_peaks(new_y, prominence=2)

        plt.plot(zoom_x, new_y, c='blue')
        plt.scatter(lows[-back] - length + raw_peaks,
                    new_y[raw_peaks],
                    c='r',
                    s=20)
        plt.title("30/80    50 cst./Gly - phase seperation")
        plt.show()

        # finding peaks in smooth data
        window = 35
        smooth = np.convolve(new_y, np.ones(window) / window, mode='same')
        smooth_peaks, _ = find_peaks(smooth, prominence=0.1)
        plt.plot(zoom_x, smooth, c='blue')
        plt.scatter(lows[-back] - length + smooth_peaks,
                    smooth[smooth_peaks],
                    c='r',
                    s=20)
        plt.show()

        # results
        ## raw
        print(f"raw: {raw_peaks}")
        print(
            f"raw: {(raw_peaks[-1] + lows[-back]-length - outer_peaks[begin]) / (outer_peaks[-end] - outer_peaks[begin])}"
        )
        ## smooth
        print(f"smooth: {smooth_peaks}")
        print(
            f"smooth: {(smooth_peaks[-6] + lows[-back]-length - outer_peaks[begin]) / (outer_peaks[-end] - outer_peaks[begin])}"
        )
        ## handmatig
        print(
            f"handmatig: {(2339 - outer_peaks[begin]) / (outer_peaks[-end] - outer_peaks[begin])}"
        )

    if method == 'intensity':
        outer_peaks, _ = find_peaks(y, prominence=5)
        begin = 0
        end = 1
        interface_begin = outer_peaks[begin]
        interface_end = int(ratio * (outer_peaks[-end] - outer_peaks[begin]) +
                            outer_peaks[begin])
        new_y = -y[outer_peaks[begin]:interface_end]
        # lows, _ = find_peaks(new_y, prominence=5)
        # print(lows + outer_peaks[begin])
        # print(-new_y[lows])

        # plt.plot(x, y, alpha=0.4, c='orange')
        # plt.scatter(outer_peaks[begin], y[outer_peaks[begin]], c='r')
        # plt.scatter(outer_peaks[-end], y[outer_peaks[-end]], c='r')
        # plt.axvline(interface_begin, c='orange')
        # plt.axvline(interface_end, c='orange')
        # # plt.scatter(lows + outer_peaks[begin], -new_y[lows], c='b')
        # plt.title("20/80    50 cst./Gly - phase seperation")
        # plt.xlabel("Distance (pixel)")
        # plt.ylabel("Intensity (pixelvalue)")
        # plt.show()

        intens = np.mean(y[outer_peaks[begin]:interface_end])
        # intens = np.mean(y[outer_peaks[begin]:outer_peaks[end]])
        # intens = np.mean(y[0:3000])

    return intens


def interface_plot():
    time = (1 / 12) * np.array(list(range(1, 50)))
    height_ratio = np.array([0.9831903945111492, 0.9807890222984562, 0.9824501032346868, 0.9803312629399586, 0.9775319737296924,\
                            0.9753814147018031, 0.9753814147018031, 0.9701596113809854, 0.9687174139728885, 10,\
                            0.9508539560822586, 0.9468531468531468, 0.9411764705882353, 0.9410526315789474, 0.9348820837733193,\
                            0.9249471458773785, 0.9264497878359265, 0.9259915014164306, 0.916222932197373, 0.9060832443970117,\
                            0.9062054208273894, 0.8956024311762603, 0.8944543828264758, 0.8905240488155061, 0.8864534674811355,\
                            0.8786897048236141, 0.8714337305886601, 0.860960635608523, 0.86526620789569, 0.8569876900796525,\
                            0.8529411764705882, 0.8462377317339149, 0.8463219227967953, 0.8478893740902474, 0.8479212253829321,\
                            0.8398978847556529, 0.8434877781831448, 0.8425858290723156, 0.8417975886006577, 0.8358318098720292,\
                            0.8426637394804244, 0.8331503841931943, 0.8319296960820213, 44, 0.8343108504398827,\
                            0.8324145534729879, 0.8312545854732208, 0.8303964757709251, 0.8288652221814176])

    time = np.delete(time, [9, 43])
    height_ratio = np.delete(height_ratio, [9, 43])

    plt.plot(time, height_ratio, 'o-', markersize=3)
    plt.title(f"30% 50cst: The interface-height over time")
    plt.axhline(0.7742530431575064, c='orange', linestyle='dotted', label='after 3 days')
    plt.ylim(0.75, 1)
    plt.xlabel("time (h)")
    plt.ylabel("ratio")
    plt.legend()
    plt.savefig(f"50cst. 30% - interface plot.jpg")
    plt.show()


def intensity_plot():
    height_ratio_use = np.array([0.9831903945111492, 0.9807890222984562, 0.9824501032346868, 0.9803312629399586, 0.9775319737296924,\
                                0.9753814147018031, 0.9753814147018031, 0.9701596113809854, 0.9687174139728885, 0.01,\
                                0.9508539560822586, 0.9468531468531468, 0.9411764705882353, 0.9410526315789474, 0.9348820837733193,\
                                0.9249471458773785, 0.9264497878359265, 0.9259915014164306, 0.916222932197373, 0.9060832443970117,\
                                0.9062054208273894, 0.8956024311762603, 0.8944543828264758, 0.8905240488155061, 0.8864534674811355,\
                                0.8786897048236141, 0.8714337305886601, 0.860960635608523, 0.86526620789569, 0.8569876900796525,\
                                0.8529411764705882, 0.8462377317339149, 0.8463219227967953, 0.8478893740902474, 0.8479212253829321,\
                                0.8398978847556529, 0.8434877781831448, 0.8425858290723156, 0.8417975886006577, 0.8358318098720292,\
                                0.8426637394804244, 0.8331503841931943, 0.8319296960820213, 0.1, 0.8343108504398827,\
                                0.8324145534729879, 0.8312545854732208, 0.8303964757709251, 0.8288652221814176])
    intens_lows = np.array([11, 12, 41.969290951694305, 44.69473304442037, 43.685308181818186,\
                            47.6581795145274, 44.764143016759775, 49.54592497196262, 46.776970842824596, 20,\
                            49.07807259908536, 52.33629807173158, 51.41983472493171, 54.23828685148516, 15,\
                            16, 17, 56.29154958158995, 19, 20,\
                            21, 22, 23, 24, 25,\
                            26, 27, 28, 29, 30,\
                            31, 32, 33, 34, 35,\
                            36, 37, 38, 39, 40,\
                            41, 42, 43, 44, 45,\
                            46, 47, 48, 49])
    intens_inter = []

    # finding intensity
    for n in range(1, 10):
        i = f"00{str(n)}"
        file_path = Path(
            r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\8 5 26 laser\30%"
        )
        version = f"data {i}.csv"

        x, y = get_x_y(file_path / version)
        intensity = find_stuff(x, y, 'intensity', height_ratio_use[n - 1])
        intens_inter.append(intensity)
    for n in range(10, 50):
        i = f"0{str(n)}"
        file_path = Path(
            r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\8 5 26 laser\30%"
        )
        version = f"data {i}.csv"

        x, y = get_x_y(file_path / version)
        intensity = find_stuff(x, y, 'intensity', height_ratio_use[n - 1])
        intens_inter.append(intensity)

    time = (1 / 12) * np.array(list(range(1, 50)))
    time = np.delete(time, [9, 43])
    intens_inter = np.delete(intens_inter, [9, 43])
    plt.plot(time, intens_inter, 'o-', markersize=3)
    plt.title(f"30% 50cst: Mean Intensity of emulsion layer")
    plt.ylim(36,62)
    plt.xlabel('time (h)')
    plt.ylabel('pixelvalue')
    plt.savefig(f"30% 50cst. Mean Intensity of emulsion layer.jpg")
    plt.show()



# file_path = Path(r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\8 5 26 laser\30%")
# version = f"data 3 d later.csv"

# x, y = get_x_y(file_path / version)
# intens = find_stuff(x, y, method='intensity', ratio=0.7742530431575064)
# print(intens)

intensity_plot()

# note for the interface placement:
# - the detection of the relevant peak of 1-4 (i think) were done manually
# - for lower times only the second peak (from the right) was considered
# - 10, 11, 12 were done manually as well (this was the beginning of the third peak)
