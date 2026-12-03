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
    height_ratio_10 = [0.996462681287584, 0.9868607954545454, 0.9832977967306326, 0.9829120683517266, 0.9835772938236345,\
                        0.978601997146933, 0.9777777777777777, 0.9755922469490309, 0.9734576757532282, 0.9734290843806104,\
                        0.9723717258701112, 0.9734004313443566, 0.9734004313443566, 0.9765342960288809, 0.9754689754689755,\
                        0.975821003247925, 0.9757685352622062, 0.9754068716094032, 0.9757597684515196, 0.9754068716094032,\
                        0.9750090546903296, 0.9725036179450073, 0.9757070340826686, 0.9739224918507787, 0.9725135623869801,\
                        0.9753265602322206, 0.9731494920174165, 0.9735219441421835, 0.9738562091503268, 0.9735123367198839,\
                        0.9748999636231357, 0.9724137931034482, 0.9724037763253449, 0.9738086576937068, 0.9734545454545455,\
                        0.9730713245997089, 0.9737609329446064, 0.9741347905282332, 0.9730615216599927]
    height_ratio_20 = np.array([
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
    height_ratio_30 = np.array([0.9831903945111492, 0.9807890222984562, 0.9824501032346868, 0.9803312629399586, 0.9775319737296924,\
                            0.9753814147018031, 0.9753814147018031, 0.9701596113809854, 0.9687174139728885, 10,\
                            0.9508539560822586, 0.9468531468531468, 0.9411764705882353, 0.9410526315789474, 0.9348820837733193,\
                            0.9249471458773785, 0.9264497878359265, 0.9259915014164306, 0.916222932197373, 0.9060832443970117,\
                            0.9062054208273894, 0.8956024311762603, 0.8944543828264758, 0.8905240488155061, 0.8864534674811355,\
                            0.8786897048236141, 0.8714337305886601, 0.860960635608523, 0.86526620789569, 0.8569876900796525,\
                            0.8529411764705882, 0.8462377317339149, 0.8463219227967953, 0.8478893740902474, 0.8479212253829321,\
                            0.8398978847556529, 0.8434877781831448, 0.8425858290723156, 0.8417975886006577, 0.8358318098720292,\
                            0.8426637394804244, 0.8331503841931943, 0.8319296960820213, 44, 0.8343108504398827,\
                            0.8324145534729879, 0.8312545854732208, 0.8303964757709251, 0.8288652221814176])
    height_ratio_35 = [0.7573756054601497, 0.7674520069808028, 0.7601395551679023, 0.7679269882659713, 0.7625649913344887,\
                    0.7599480968858131, 0.7595698924731182, 0.7572105036590615, 0.7550668391548081, 0.7551457975986278,\
                        0.756266205704408, 0.7532299741602068, 0.7566638005159071, 0.7530068728522337, 0.7534423407917383,\
                            0.7517182130584192, 0.7472103004291846, 0.7574193548387097, 0.7535422928295405, 0.7515047291487532,\
                                0.7504295532646048, 0.7544010304851868, 0.7526835551738944, 0.7505367110347789, 0.7532188841201717,\
                                    0.7472103004291846, 0.7512864493996569, 0.7544086021505376, 0.7541971588463194, 0.750966079862602,\
                                        0.7502145922746781, 0.7506437768240344, 0.7515021459227468, 0.7497850386930353, 0.7534423407917383,\
                                            0.7492486045513096, 0.7509644234890699, 0.7494628276751182, 0.7477399913904433]
    height_ratio_40 = np.array([0.5682551056968829, 0.5732993815933066, 0.5725689404934688, np.float64(0.5745296671490593), np.float64(0.574737604053565),\
                                 np.float64(0.5737527114967462), np.float64(0.5743218806509945), np.float64(0.5683791606367583), np.float64(0.5686416184971098), np.float64(0.5726156069364162),\
                                   np.float64(0.5657989877078814), np.float64(0.5712219812002892), np.float64(0.5681735985533454), np.float64(0.5679190751445087), np.float64(0.5664739884393064),\
                                     np.float64(0.563787495482472), np.float64(0.562296858071506), np.float64(0.5679190751445087), np.float64(0.5665701881331404), np.float64(0.567401517889411),\
                                       np.float64(0.5661605206073753), np.float64(0.5655471289274107), np.float64(0.5703435804701628), np.float64(0.5659559089266354), np.float64(0.5664739884393064),\
                                         np.float64(0.5671965317919075), np.float64(0.5670886075949367), np.float64(0.5644637053087758), np.float64(0.5686416184971098), np.float64(0.5636297903109183),\
                                           np.float64(0.5690028901734104), np.float64(0.5588872832369942), np.float64(0.5661605206073753), np.float64(0.5682310469314079), np.float64(0.5665220535068691),\
                                             np.float64(0.5614605929139552), np.float64(0.5619804842790025), np.float64(0.5655945066859415), np.float64(0.5657989877078814), np.float64(0.5659082701336222),\
                                               np.float64(0.5674502712477396), np.float64(0.5626579992777175), np.float64(0.5639913232104121), np.float64(0.5612576797976148)])

    time_10 = (1 / 12) * np.array(list(range(1, 43)))
    time_20 = (1 / 12) * np.array(list(range(1, 50)))
    time_30 = (1 / 12) * np.array(list(range(1, 50)))
    time_35 = (1 / 12) * np.array(list(range(1, 41)))
    time_40 = (1 / 12) * np.array(list(range(1, 45)))

    time_10 = np.delete(time_10, [7, 8, 9])
    time_30 = np.delete(time_30, [9, 43])
    time_35 = np.delete(time_35, [36])
    height_ratio_30 = np.delete(height_ratio_30, [9, 43])
    
    plt.plot(time_10, height_ratio_10, '-', markersize=3)#, label="10%")
    plt.plot(time_20, height_ratio_20, '-', markersize=3)#, label="20%")
    plt.plot(time_30, height_ratio_30, '-', markersize=3)#, label="30%")
    plt.plot(time_35, height_ratio_35, '-', markersize=3)#, label="35%")
    plt.plot(time_40, height_ratio_40, '-', markersize=3)#, label="40%")

    plt.axhline(0.7742530431575064, c='green', linestyle='dotted', label='after 5 days')
    plt.axhline(0.9143426294820717, c='orange', linestyle='dotted', label='after 5 days')
    plt.axhline(0.48722562072, c='purple', linestyle='dotted', label='after 5 days')
    plt.axhline(0.73670886075, c='red', linestyle='dotted', label='after 5 days')
    plt.title(f"50cst: The interface-height over time")
    plt.xlabel("time (h)")
    plt.ylabel("ratio")
    # plt.ylim(0,1)
    plt.legend(loc = 'lower right')
    plt.savefig(f"50cst. 3 ratios - interface plot.jpg")
    plt.show()


interface_plot()