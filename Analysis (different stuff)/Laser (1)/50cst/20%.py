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
        back = 2
        begin = 0
        end = 1
        length = 300

        zoom_y = y[outer_peaks[-end] - length:outer_peaks[-end] + 10]
        zoom_x = x[outer_peaks[-end] - length:outer_peaks[-end] + 10]

        # plot with zoom and begin/end peaks
        plt.plot(x, y, alpha=0.4, c='orange')
        plt.plot(zoom_x, zoom_y, c='blue', label='zoom')
        plt.scatter(outer_peaks[begin], y[outer_peaks[begin]], c='r')
        plt.scatter(outer_peaks[-end], y[outer_peaks[-end]], c='r')
        plt.scatter(outer_peaks[-back], y[outer_peaks[-back]], c='r')
        plt.title("20/80    50 cst./Gly - phase seperation")
        plt.xlabel("Distance (pixel)")
        plt.ylabel("Intensity (pixelvalue)")
        plt.legend()
        plt.show()

        # finding peaks in smooth data
        window = 30
        smooth = np.convolve(zoom_y, np.ones(window) / window, mode='same')
        smooth_peaks, _ = find_peaks(smooth, prominence=0.1)
        plt.plot(zoom_x, smooth, c='blue')
        plt.scatter(outer_peaks[-end] - length + smooth_peaks,
                    smooth[smooth_peaks],
                    c='r',
                    s=20)
        plt.show()

        # results
        print(
            f"raw: {(outer_peaks[-back] - outer_peaks[begin]) / (outer_peaks[-end] - outer_peaks[begin])}"
        )
        print(
            f"smooth: {(smooth_peaks[-3] + outer_peaks[-end] - length - outer_peaks[begin]) / (outer_peaks[-end] - outer_peaks[begin])}"
        )

        print(
            f"handmatig: {(2693 - outer_peaks[begin]) / (outer_peaks[-end] - outer_peaks[begin])}"
        )

        # print(f"voor lage gevallen: {(outer_peaks[-end-1] - outer_peaks[begin]) / (outer_peaks[-end] - outer_peaks[begin])}")

    if method == 'intensity':
        outer_peaks, _ = find_peaks(y, prominence=5)
        begin = 0
        end = 1

        intens = np.mean(y[outer_peaks[begin]:outer_peaks[-end]])
        # intens = np.mean(y[outer_peaks[begin]:outer_peaks[end]])
        # intens = np.mean(y[0:3000])

    return intens


def intensity_plot():
    intens_inter = []

    # finding intensity
    for n in range(1, 10):
        i = f"00{str(n)}"
        file_path = Path(
            r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\8 5 26 laser\20%"
        )
        version = f"data {i}.csv"

        x, y = get_x_y(file_path / version)
        intensity = find_stuff(x, y, 'intensity')
        intens_inter.append(intensity)
    for n in range(10, 50):
        i = f"0{str(n)}"
        file_path = Path(
            r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\8 5 26 laser\20%"
        )
        version = f"data {i}.csv"

        x, y = get_x_y(file_path / version)
        intensity = find_stuff(x, y, 'intensity')
        intens_inter.append(intensity)

    time = (1 / 12) * np.array(list(range(1, 50)))
    time = np.delete(time, [9, 43])
    intens_inter = np.delete(intens_inter, [9, 43])
    plt.plot(time, intens_inter, 'o-', markersize=3)
    plt.title(f"20% 50cst: Mean Intensity of emulsion layer")
    plt.ylim(36,62)
    plt.xlabel('time (h)')
    plt.ylabel('pixelvalue')
    plt.savefig(f"20% 50cst. Mean Intensity of emulsion layer.jpg")
    plt.show()


def find_interface_res():
    height_ratio = [
        1, 0.9946828712495253, 0.9938977879481312, 0.9840121811952798
    ]
    for n in range(5, 10):
        file_path = Path(
            r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\8 5 26 laser\20%"
        )
        version = f"data 00{str(n)}.csv"

        x, y = get_x_y(file_path / version)
        ratio = find_stuff(x, y, method='min')
        height_ratio.append(ratio)
    for n in range(10, 50):
        file_path = Path(
            r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\8 5 26 laser\20%"
        )
        version = f"data 0{str(n)}.csv"

        x, y = get_x_y(file_path / version)
        ratio = find_stuff(x, y, method='min')
        height_ratio.append(ratio)


def interface_plot():
    time = (1 / 12) * np.array(list(range(1, 50)))
    height_ratio = np.array([
        1, 0.9946828712495253, 0.9938977879481312, 0.9840121811952798,
        0.983587786259542, 0.9809233117130866, 0.9801223241590215,
        0.9789674952198852, 0.9774119448698315, 0.9773773006134969,
        0.9762178749520521, 0.9758157389635317, 0.9757971571263926,
        0.9753940792003076, 0.9734819369715604, 0.973815941470928,
        0.9734206471494607, 0.9737654320987654, 0.972972972972973,
        0.9722222222222222, 0.9725550831078469, 0.9740511231603408,
        0.972147001934236, 0.971727343144849, 0.971716388996513,
        0.9713067080263668, 0.969743987587277, 0.969391708640062,
        0.96972049689441, 0.9708171206225681, 0.9693084693084693,
        0.9688352162056876, 0.9692846034214619, 0.9695906432748538,
        0.9699687987519501, 0.9719298245614035, 0.9680311890838207,
        0.9680436477007015, 0.9707259953161592, 0.9683717297930496,
        0.9675654552559594, 0.9683222526398123, 0.9686888454011742,
        0.9682726204465335, 0.9670975323149236, 0.9694237553900431,
        0.9674892283587936, 0.9697920753236563, 0.9663009404388715
    ])

    plt.plot(time, height_ratio, 'o-', markersize=3)
    plt.title(f"20% 50cst: The interface-height over time")
    plt.axhline(0.9143426294820717, c='orange', linestyle='dotted', label='after 3 days')
    plt.ylim(0.75, 1)
    plt.xlabel("time (h)")
    plt.ylabel("ratio")
    plt.legend()
    plt.savefig(f"50cst. 20% - interface plot.jpg")
    plt.show()
    


intensity_plot()