import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
import csv

fit = 'log'
axes = 'normal'
viscosity = True
oil_l = ['50 cst', '500 cst', '750 cst', '1000 cst', '1000 AP', '1000 AR']
# oil_l = ['1000 AR']
colors = ['cornflowerblue', 'g', 'orange', 'r', 'm', 'saddlebrown']
ecolors = [
    'lightskyblue', 'lightgreen', 'moccasin', 'lightcoral', 'orchid',
    'sandybrown'
]
fig, ax = plt.subplots()
for i, oil in enumerate(oil_l):
    # fig, ax = plt.subplots()
    with open(
            rf"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis D over time\{oil}.csv",
            "r",
            newline="",
            encoding="utf-8") as file:
        reader = list(csv.reader(file))

    t_l = []
    D_l = []
    err_l = []
    for line in reader[1:]:
        t_l.append(float(line[1]))
        D_l.append(float(line[2]))
        err_l.append(float(line[3]))

    ###
    if oil == '1000 cst':
        t_l = t_l[:9]
        D_l = D_l[:9]
        err_l = err_l[:9]
    else:
        t_l = t_l[:10]
        D_l = D_l[:10]
        err_l = err_l[:10]
    t_l = np.array(t_l)
    D_l = np.array(D_l)
    err_l = np.array(err_l)

    log_t_l = np.log(t_l)
    log_D_l = np.log(D_l)

    print(oil)
    # lin fit
    (p, cov) = np.polyfit(t_l, D_l, 1, w=1 / err_l**2, cov=True)
    a, b = p
    a_err = np.sqrt(cov[0, 0])
    print(f"a = {a:.2f} \u00B1 {a_err:.2f} um")

    # log fit
    (p, cov) = np.polyfit(log_t_l,
                          log_D_l,
                          1,
                          w=1 / (err_l / D_l)**2,
                          cov=True)
    n, c = p
    n_err = np.sqrt(cov[0, 0])
    print(f"n = {n:.2f} \u00B1 {n_err:.2f} um\n")

    if viscosity:
        x = np.arange(len(oil_l))

        # plt.plot(int(oil.split()[0]), a, 'o', markersize=6, c='b')
        plt.errorbar(x[i],
                    n,
                    yerr=n_err,
                    fmt='o',
                    capsize=4,
                    c=colors[i])
        plt.title(f"Droplet size growth: n    -   $D \propto t^n$")
        plt.ylabel("exponent 'n'")
        plt.tight_layout()
        plt.xticks(x, oil_l, rotation=45)

    if axes == 'normal' and viscosity is not True:
        ## normal axis
        ax.errorbar(t_l,
                    D_l,
                    yerr=err_l,
                    marker='o',
                    markersize=4,
                    linestyle='None',
                    c=colors[i],
                    ecolor=ecolors[i],
                    label=f"{oil}")
        ax.scatter(t_l, D_l, marker='o', s=12, c=colors[i])
        plot_t_l = np.linspace(t_l[0], t_l[-1], num=100)
        if fit == 'lin':
            ax.plot(plot_t_l, a * plot_t_l + b, c=colors[i])
        if fit == 'log':
            ax.plot(plot_t_l,
                    np.exp(c) * plot_t_l**n,
                    c=colors[i])

        # ax.loglog()
        ax.set_title(f"Avg droplet diameter - 10% {oil}")
        ax.set_xlabel('time (days)')
        ax.set_ylabel(f"Mean droplet diameter ($\mu m$)")
        ax.legend()
        plt.savefig(
            Path(
                rf"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Presentations\Dropletsize - two\log fits (tot 1 d)\{oil}"
            ))
        # inset_ax = ax.inset_axes([0.65, 0.05, 0.3, 0.2])
        # inset_ax.text(0.5,
        #               0.5,
        #               "$ \mathrm{50 \ cst:} D \propto t^{0.n}$",
        #               ha='center',
        #               va='center',
        #               transform=inset_ax.transAxes)
        # inset_ax.axis('off')

    if axes == 'normalised' and viscosity is not True:
        if fit == 'log':
            tau = (D_l[0] / np.exp(c))**(1 / n)

        if fit == 'lin':
            tau = (D_l[-1] - b) / a
        print(tau)
        t_l = np.array(t_l) / tau
        D_l = np.array(D_l) / D_l[0]

        ax.plot(t_l, D_l, c=colors[i])
        ax.scatter(t_l, D_l, s=14, c=colors[i], label=f"{oil}")
        ax.set_title(f"Avg droplet diameter 'D' - 10% oil")
        ax.set_xlabel(r"$t/\tau_0$")
        ax.set_ylabel(r"$D/D_0$")
        ax.set_xscale('log')
        # ax.loglog()
        ax.legend()

plt.show()
