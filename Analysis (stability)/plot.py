import csv
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit


def model(t, A, tau):
    return A * (1 - np.exp(-t / tau))


def fit_TSI_tau(t, tsi):
    popt, pcov = curve_fit(model,
                           t,
                           tsi,
                           p0=[max(tsi), 1],
                           bounds=([0, 0], [np.inf, np.inf]))
    A, tau = popt
    return A, tau


def model_beta(t, A, tau, beta):
    return A * (1 - np.exp(-(t / tau)**beta))


def fit_TSI_tau_beta(t, tsi):
    popt, pcov = curve_fit(model_beta,
                           t,
                           tsi,
                           p0=[max(tsi), 1, 1],
                           bounds=([0, 0, 0], [np.inf, np.inf, np.inf]))

    A, tau, beta = popt
    return A, tau, beta


def find_stability_time():
    oil = 'AR'
    # 50 cst - 2, 750 cst - 5, 1000 cst - 4
    begin_n = 3
    beta = False
    tau90_l = []
    perc_l = []
    for percentage in range(10, 41, 10):
        TSI_l = []
        time_l = []
        with open(
                rf"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis Laser\Session 1\{oil}\{percentage}%.csv",
                'r') as csvfile:
            reader = list(csv.reader(csvfile))

            for row in reader[1:]:
                time_l.append(float(row[2]))
                TSI_l.append(float(row[3]))

        # if percentage == 20:
        #     begin_n = 6
        # else:
        #     begin_n = 5

        # if percentage in [50, 60, 70, 80, 90]:
        #     time_l = time_l[:7] + time_l[10:]
        #     TSI_l = TSI_l[:7] + TSI_l[10:]

        print(f"{oil}, {percentage}%")
        if beta:
            A, tau, beta = fit_TSI_tau_beta(time_l[begin_n:], TSI_l[begin_n:])
            x = np.arange(time_l[begin_n], time_l[-1] + 1 / 25, 1 / 24)
            y = A * (1 - np.exp(-(x / tau)**beta))
            tau90 = np.log(10)**(1 / beta) * tau
            print(f"90time = {tau90:.2f} d\n")
            tau50 = np.log(0.5)**(1 / beta) * tau
            print(f"50time = {tau50:.2f} d\n")

        else:
            A, tau = fit_TSI_tau(time_l[begin_n:], TSI_l[begin_n:])
            x = np.arange(time_l[begin_n], time_l[-1] + 1 / 25, 1 / 24)
            y = A * (1 - np.exp(-x / tau))
            tau90 = np.log(10) * tau
            print(f"90time = {tau90:.2f} d\n")

        add_to_csv = False
        if add_to_csv:
            colum = [percentage, tau90]
            with open(
                    rf"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis Laser\tau90s {oil}.csv",
                    "a",
                    newline="",
                    encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(colum)

        tau90_l.append(tau90)
        perc_l.append(percentage)

        plt.plot(time_l, TSI_l, 'o-', label=f"{percentage}%")
        plt.plot(x, y, '-', c='orange', alpha=0.4)
        plt.title(f"{oil} -  TSI (Stability Index)")
        plt.xlabel('time (days)')
        plt.ylabel('TSI')

    plt.legend()
    plt.show()

    plt.plot(perc_l, tau90_l, 'o-', markersize=4)
    plt.title(f"{oil} - tau90")
    plt.xlabel("percentage oil (%)")
    plt.ylabel("days")
    plt.show()


def plot_stab_t():
    oil_l = ['50 cst', '500 cst', '750 cst', '1000 cst', 'AP', 'AR']
    oil_l = ['50 cst', '500 cst', '750 cst', '1000 cst']
    oil_l = ['AP', 'AR']
    color_l = [
        'lightsteelblue', 'cornflowerblue', 'mediumblue', 'indigo', 'purple',
        'orchid'
    ]
    for oil in oil_l:
        perc_l = []
        tau90_l = []
        with open(
                rf"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis Laser\tau90s {oil}.csv",
                "r") as file:
            reader = list(csv.reader(file))

        for row in reader[1:]:
            perc_l.append(float(row[0]))
            tau90_l.append(float(row[1]))

        plt.scatter(perc_l,
                    tau90_l,
                    c=color_l[oil_l.index(oil) + 4],
                    s=15,
                    label=f"{oil}")
        plt.plot(perc_l,
                 tau90_l,
                 linestyle='dotted',
                 c=color_l[oil_l.index(oil) + 4],
                 alpha=0.9)
        # plt.title("tau90")
        plt.xlabel("percentage oil (%)")
        plt.ylabel("days")
    plt.legend()
    plt.show()


# find_stability_time()
plot_stab_t()
