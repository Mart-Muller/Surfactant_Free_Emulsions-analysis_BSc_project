import matplotlib.pyplot as plt
import numpy as np
from scipy.signal import find_peaks
from pathlib import Path
import csv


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
        back = 2
        begin = 0
        end = 1
        length = 150
        length_end = 50
        zoom_y = y[outer_peaks[-back] - length:outer_peaks[-back]+length]
        zoom_x = x[outer_peaks[-back] - length:outer_peaks[-back]+length]
        zoom_y_end = y[outer_peaks[-end] - length_end:outer_peaks[-end]+length_end]
        zoom_x_end = x[outer_peaks[-end] - length_end:outer_peaks[-end]+length_end]

        #plot with zoom and begin/end peaks
        # plt.plot(x, y, alpha=0.4, c='orange')
        # plt.plot(zoom_x, zoom_y, c='blue', label='middle zoom')
        # plt.plot(zoom_x_end, zoom_y_end, c='blue', label='end zoom')
        # plt.scatter(outer_peaks[begin], y[outer_peaks[begin]], c='r')
        # plt.scatter(outer_peaks[-end], y[outer_peaks[-end]], c='r')
        # plt.scatter(outer_peaks[-back], y[outer_peaks[-back]], c='r')
        # plt.title("30/80    50 cst./Gly - phase seperation")
        # plt.xlabel("Distance (pixel)")
        # plt.ylabel("Intensity (pixelvalue)")
        # plt.legend()
        # plt.show()

        # finding peak in end smooth data
        window = 35
        smooth_end = np.convolve(zoom_y_end, np.ones(window) / window, mode='same')
        smooth_end_peaks, _ = find_peaks(smooth_end, prominence=5)
        # plt.plot(zoom_x_end, smooth_end, c='blue')
        # plt.title('end')
        # plt.scatter(outer_peaks[-end] - length_end + smooth_end_peaks,
        #             smooth_end[smooth_end_peaks],
        #             c='r',
        #             s=20)
        # plt.show()

        # finding peak in middle smooth data
        window = 35
        smooth = np.convolve(zoom_y, np.ones(window) / window, mode='same')
        smooth_peaks, _ = find_peaks(smooth, prominence=5)
        # plt.plot(zoom_x, smooth, c='blue')
        # plt.title('middle')
        # plt.scatter(outer_peaks[-back] - length + smooth_peaks,
        #             smooth[smooth_peaks],
        #             c='r',
        #             s=20)
        # plt.show()

        # results
        ## smooth
        print(f"smooth: {smooth_peaks}")
        print(
            f"smooth: {(smooth_peaks[-1] + outer_peaks[-back] - length - outer_peaks[begin]) / (outer_peaks[-end] - length_end + smooth_end_peaks[-1] - outer_peaks[begin])}"
        )
        ## handmatig
        print(
            f"handmatig: {(2339 - outer_peaks[begin]) / (outer_peaks[-end] - outer_peaks[begin])}"
        )


    if method == 'intensity':
        outer_peaks, _ = find_peaks(y, prominence=5)
        back = 2
        begin = 0
        end = 1
        length = 150
        length_end = 50
        zoom_y = y[outer_peaks[-back] - length:outer_peaks[-back]+length]
        zoom_x = x[outer_peaks[-back] - length:outer_peaks[-back]+length]
        zoom_y_end = y[outer_peaks[-end] - length_end:outer_peaks[-end]+length_end]
        zoom_x_end = x[outer_peaks[-end] - length_end:outer_peaks[-end]+length_end]

        # finding peak in end smooth data
        window = 35
        smooth_end = np.convolve(zoom_y_end, np.ones(window) / window, mode='same')
        smooth_end_peaks, _ = find_peaks(smooth_end, prominence=5)
        
        # finding peak in middle smooth data
        window = 35
        smooth = np.convolve(zoom_y, np.ones(window) / window, mode='same')
        smooth_peaks, _ = find_peaks(smooth, prominence=5)

        # intens lower layer
        intens_low = np.mean(y[outer_peaks[begin]:smooth_peaks[-1] + outer_peaks[-back] - outer_peaks[begin]])

        # intens upper layer
        intens_high = np.mean(y[smooth_peaks[-1] + outer_peaks[-back] - outer_peaks[begin]:smooth_end_peaks[-1] + outer_peaks[-end] - outer_peaks[begin]])

    return (smooth_peaks[-1] + outer_peaks[-back] - length - outer_peaks[begin]) / (outer_peaks[-end] - length_end + smooth_end_peaks[-1] - outer_peaks[begin])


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


def everything():
    height_ratio = [0.5682551056968829, 0.5732993815933066, 0.5725689404934688]
    for n in range(4,10):
        file_path = Path(r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\11 5 26 laser\40%")
        version = f"data 00{str(n)}.csv"

        x, y = get_x_y(file_path / version)
        ratio = find_stuff(x, y, method='min')
        height_ratio.append(ratio)
    for n in range(10,45):
        if n != 45 or 47:
            file_path = Path(r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\11 5 26 laser\40%")
            version = f"data 0{str(n)}.csv"

            x, y = get_x_y(file_path / version)
            ratio = find_stuff(x, y, method='min')
            height_ratio.append(ratio)
    
    return height_ratio


def interface_plot():
    height_ratio_l = everything()
    time_l = (1 / 12) * np.array(list(range(1, 43)))
    
    plt.plot(time_l, height_ratio_l, '-', markersize=3)#, label="10%")
    # plt.axhline(0.7742530431575064, c='green', linestyle='dotted', label='after 5 days')
    plt.title(f"50cst: The interface-height over time")
    plt.xlabel("time (h)")
    plt.ylabel("ratio")
    # plt.ylim(0,1)
    plt.legend(loc = 'lower right')
    plt.savefig(f"50cst. 3 ratios - interface plot.jpg")
    plt.show()


interface_plot()