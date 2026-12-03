import matplotlib.pyplot as plt
import numpy as np
from scipy.signal import find_peaks, peak_widths
from pathlib import Path
import csv
import sys

sys.path.append(
    r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis Laser")
from functions import get_x_y, TSI_value, rewriting_data
"""finding:
- the interface over time
- intensity of emulsion & inverse emulsion layer
- ratio of intensity between emulsion & inverse emulsion layer
- avg slope of emulsion & inverse emulsion layer
- 
"""


def find_TSI(begin_p, end_p):
    time_l = [
        0.75 / 24, 2.25 / 24, 3.75 / 24, 1, 4, 6, 7, 8, 11, 12, 13, 14, 15
    ]
    version_l = [
        '0 h 45 min', '2 h 15 min', '3 h 45 min', '1 d', '4 d', '6 d', '7 d',
        '8 d', '11 d', "12 d", "13 d", "14 d", "15 d"
    ]
    ratio_l = [1, 0.9, 0.8, 0.6, 1, 1, 1, 1, 1]
    for percentage in range(begin_p, end_p + 1, 10):
        for n in range(len(time_l) - 3, len(time_l)):
            file_path = Path(
                rf"C:\Users\martt\Pictures\digiCamControl\Session2 - sigma oils\500 cst\{percentage}%"
            )
            version = f"data {version_l[n]}.csv"

            # start
            x_start, y_start = get_x_y(file_path / f"data {version_l[0]}.csv")
            x, y = get_x_y(file_path / version)

            # find TSI
            TSI = TSI_value(y_start, y, ratio_l[int((percentage - 10) / 10)],
                            ratio_l[int((percentage - 10) / 10)], 'r', 'r')

            # find total mean intensity
            intens = np.mean(y)

            row = [
                f"session2 {version_l[n]}", 'yes dye', time_l[n], TSI, intens
            ]

            if time_l[n] == 15:
                add_to_csv = True
            else:
                add_to_csv = False
            if add_to_csv:
                with open(
                        rf"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis Laser\Session 2\500 cst\{percentage}%.csv",
                        "a",
                        newline="",
                        encoding="utf-8") as file:
                    writer = csv.writer(file)
                    writer.writerow(row)


def find_results(x, y, y_start, plot):
    x = np.array(x)
    y = np.array(y)

    back = 2
    back_sec = 1
    back_sec_par = True
    length = 60
    prom = 2
    outer_peaks, _ = find_peaks(y, prominence=prom)

    zoom_y = y[outer_peaks[-back] - length:outer_peaks[-back] + length]
    zoom_x = x[outer_peaks[-back] - length:outer_peaks[-back] + length]

    ## plot with zoom and begin/end peaks
    if plot:
        plt.plot(x, y, alpha=0.4, c='orange')
        plt.plot(zoom_x, zoom_y, c='blue', label='zoom')
        # plt.scatter(outer_peaks, y[outer_peaks], c='r')
        plt.scatter(x[outer_peaks[-back]], y[outer_peaks[-back]], c='r')
        plt.scatter(x[outer_peaks[-back_sec]],
                    y[outer_peaks[-back_sec]],
                    c='r')
        plt.xlabel("Height (pixel)")
        plt.ylabel("Intensity (pixelvalue)")
        plt.legend()
        plt.show()

    ## finding peaks in smooth data
    window = 30
    smooth = np.convolve(zoom_y, np.ones(window) / window, mode='same')
    smooth_peaks, _ = find_peaks(smooth, prominence=0.5)
    if plot:
        plt.plot(zoom_x, smooth, c='blue')
        plt.title("middle peak")
        plt.scatter(x[outer_peaks[-back]] - length + smooth_peaks,
                    smooth[smooth_peaks],
                    c='r',
                    s=20)
        plt.show()

    ## interface height
    inter_height = (smooth_peaks[-1] + outer_peaks[-back] - length)
    inter_height = 611
    inter_ratio = inter_height / len(y)
    print(f"Interface ratio = {inter_ratio}")

    ## intensities
    # buffer_low_one = 110
    # buffer_low_two = 80
    # buffer_upp_one = 210
    # buffer_upp_two = 70
    # intens_low = np.mean(y[buffer_low_one:inter_height - buffer_low_two])
    # if back_sec_par:
    #     intens_upp = np.mean(
    #         y[inter_height + buffer_upp_one:outer_peaks[-back_sec] -
    #           buffer_upp_two])
    # else:
    #     intens_upp = np.mean(y[inter_height + buffer_upp_one:len(y) -
    #                            buffer_upp_two])
    # intens_ratio = intens_low / intens_upp

    # ## avg slope
    # window = 50
    # y_smooth = np.convolve(y, np.ones(window) / window, mode='same')

    # slopes = np.gradient(y_smooth, x)
    # # slopes = np.gradient(y, x)

    # slope_low = np.mean(slopes[buffer_low_one:inter_height - buffer_low_two])
    # if back_sec_par:
    #     slope_upp = np.mean(
    #         slopes[inter_height + buffer_upp_one:outer_peaks[-back_sec] -
    #                buffer_upp_two])
    # else:
    #     slope_upp = np.mean(slopes[inter_height + buffer_upp_one:len(y) -
    #                                buffer_upp_two])

    # ## FWHM
    # baseline_one = (x[buffer_low_one:inter_height - buffer_low_two] -
    #                 x[inter_height - buffer_low_two]) * slope_low + y_smooth[
    #                     inter_height - buffer_low_two]
    # if back_sec_par:
    #     baseline_two = (
    #         x[inter_height + buffer_upp_one:outer_peaks[-back_sec] -
    #           buffer_upp_two] - x[inter_height + buffer_upp_one]
    #     ) * slope_upp + y_smooth[inter_height + buffer_upp_one]
    # else:
    #     baseline_two = (x[inter_height + buffer_upp_one:len(y) -
    #                       buffer_upp_two] - x[inter_height + buffer_upp_one]
    #                     ) * slope_upp + y_smooth[inter_height + buffer_upp_one]

    # y_peak_one = y_smooth[buffer_low_one:inter_height - buffer_low_two]
    # y_peak_one_cor = y_peak_one - baseline_one

    # ## TSI
    # # TSI = 0
    # TSI = TSI_value(y_start, y, 1.0, inter_ratio, 'r', 'r')
    # print(f"TSI = {TSI}")

    # peak = np.argmax(y_peak_one_cor)
    # widths, *_ = peak_widths(y_peak_one_cor, [peak], rel_height=0.5)
    # fwhm = widths[0]
    # print(f"FWHM = {fwhm}")

    # if plot:
    #     plt.plot(x, y, alpha=0.4, c='orange')
    #     plt.plot(
    #         x,
    #         y_smooth,
    #         '-',
    #         alpha=0.7,
    #     )
    #     plt.plot(x[buffer_low_one:inter_height - buffer_low_two], baseline_one)
    #     if back_sec_par:
    #         plt.plot(
    #             x[inter_height + buffer_upp_one:outer_peaks[-back_sec] -
    #               buffer_upp_two], baseline_two)
    #     else:
    #         plt.plot(x[inter_height + buffer_upp_one:len(y) - buffer_upp_two],
    #                  baseline_two)
    #     plt.xlabel("Height (pixel)")
    #     plt.ylabel("Intensity (pixelvalue)")
    #     plt.show()

    return TSI, inter_ratio, intens_low, intens_upp, intens_ratio, slope_low, slope_upp, fwhm,\
        prom, back, back_sec, buffer_low_one, buffer_low_two, buffer_upp_one, buffer_upp_two


# # getting data
percentage = 80
n = -1
time_l = [0.75 / 24, 2.25 / 24, 3.75 / 24, 1, 4, 6, 7, 8, 11, 15]
version_l = [
    '0 h 45 min', '2 h 15 min', '3 h 45 min', '1 d', '4 d', '6 d', '7 d',
    '8 d', '11 d', '15 d'
]
file_path = Path(
    rf"C:\Users\martt\Pictures\digiCamControl\Session2 - sigma oils\500 cst\{percentage}%"
)
version = f"data {version_l[n]}.csv"

# start
x_start, y_start = get_x_y(file_path / f"data 0 h 45 min.csv")
x, y = get_x_y(file_path / version)

# find results
TSI, inter_height, intens_low, intens_upp, intens_ratio, slope_low,\
slope_upp, fwhm, prom, back, back_sec, buffer_low_one,\
buffer_low_two, buffer_upp_one, buffer_upp_two = find_results(x, y, y_start, plot=True)

# # adding to csv file
# row = [
#     f"session2 {version_l[n]}", 'yes dye', time_l[n], TSI, inter_height, intens_low, intens_upp,
#     intens_ratio, slope_low, slope_upp, fwhm, prom, back, back_sec, buffer_low_one,\
# buffer_low_two, buffer_upp_one, buffer_upp_two
# ]

# TSI = TSI_value(y_start, y, 1.0, 1.0, 'r', 'r')

# row = [
#     f"session2 {version_l[n]}",
#     'yes dye',
#     time_l[n],
#     TSI,
# ]

# add_to_csv = False
# if add_to_csv:
#     with open(
#             rf"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis Laser\Session 2\500 cst\{percentage}%.csv",
#             "a",
#             newline="",
#             encoding="utf-8") as file:
#         writer = csv.writer(file)
#         writer.writerow(row)

# find_TSI(10, 90)
