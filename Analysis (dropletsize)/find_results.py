import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
import csv
from sklearn.mixture import GaussianMixture


def get_D(path):
    D_l = []
    with open(path, 'r') as csvfile:
        reader = list(csv.reader(csvfile))

        for line in reader[1:]:
            D_l.append(2 * np.sqrt(float(line[1])) / np.pi)

    return D_l


def combine_D_l(oil, percentage):
    file_path = Path(
        rf"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\overzicht & dropletsize\Overzicht\{oil}\{percentage}"
    )

    D = []

    for i in range(1, 6):
        file = file_path / f"data {i}.csv"

        if file.exists():
            D += get_D(file)

    return D


def fit(D_l, plot):
    x = np.array(D_l)

    # Sauter mean
    D_20 = np.mean(x**2)
    D_30 = np.mean(x**3)
    D_32 = D_30 / D_20

    log_x = np.log(x).reshape(-1, 1)

    comp = 1
    gmm = GaussianMixture(n_components=comp, covariance_type='full')
    gmm.fit(log_x)

    weights = gmm.weights_
    means = gmm.means_.flatten()
    sigmas = np.sqrt(gmm.covariances_).flatten()

    # in x-space
    mu1 = np.exp(means[0] + 0.5 * sigmas[0]**2)
    sigma1 = np.sqrt(
        np.exp(2 * means[0] + sigmas[0]**2) * (np.exp(sigmas[0]**2) - 1))

    print(f"fit mean = {mu1:.2f} \u00B1 {sigma1:.2f} um")
    if comp == 2:
        mu2 = np.exp(means[1] + 0.5 * sigmas[1]**2)
        sigma2 = np.sqrt(
            np.exp(2 * means[1] + sigmas[1]**2) * (np.exp(sigmas[1]**2) - 1))
        print(f"fit mean = {mu2:.2f} \u00B1 {sigma2:.2f} um")
    print(f"raw mean = {np.mean(x):.2f} \u00B1 {np.std(x):.2f}")
    print(f"Sauter mean = {D_32:.2f} um")
    # if mu1 < mu2:
    #     print(f"fit results:\n{mu1:.2f} \u00B1 {sigma1:.2f} um")
    #     print(f"{mu2:.2f} \u00B1 {sigma2:.2f} um")
    # else:
    #     print(f"fit results:\n{mu2:.2f} \u00B1 {sigma2:.2f} um")
    #     print(f"{mu1:.2f} \u00B1 {sigma1:.2f} um")

    if plot:
        fig, ax = plt.subplots()
        ax.hist(x, bins=150, density=True, alpha=0.75)
        # ax.set_title('Droplet Diameter Distribution - LogNormal fit')
        ax.set_xlabel('Diameter $(\mu m)$')
        ax.set_ylabel('Probability Density')
        x_grid = np.linspace(min(x), max(x), 500)
        log_x_grid = np.log(x_grid)

        pdf = np.zeros_like(x_grid)

        for w, mu, sigma in zip(weights, means, sigmas):
            pdf += w * (1/(x_grid * sigma * np.sqrt(2*np.pi))) * \
                np.exp(-(log_x_grid - mu)**2 / (2*sigma**2))

        # inset_ax = ax.inset_axes([0.6, 0.7, 0.3, 0.2])
        # inset_ax.text(
        #     0.5,
        #     0.5,
        #     f"$D_{{1, mean}} = {min([mu1, mu2]):.2f} \ \mu m$\n$D_{{2, mean}} = {max([mu1, mu2]):.2f} \ \mu m$ ",
        #     ha='center',
        #     va='center',
        #     transform=inset_ax.transAxes)
        # inset_ax.axis('off')

        ax.plot(x_grid, pdf, 'r-')
        # ax.set_xlim(0, 15)
        # ax.set_ylim(0, 1.5)
        # plt.xscale('log')
        plt.show()

    # probs = gmm.predict_proba(log_x)
    # if np.sum(probs[:, 0]) > np.sum(probs[:, 1]):
    #     N_small = np.sum(probs[:, 0])
    #     N_large = np.sum(probs[:, 1])
    # else:
    #     N_small = np.sum(probs[:, 1])
    #     N_large = np.sum(probs[:, 0])

    # f_s = N_small / len(probs)
    # f_b = N_large / len(probs)

    # if np.sum(probs[:, 1] * x**3) / np.sum(x**3) > np.sum(
    #         probs[:, 0] * x**3) / np.sum(x**3):
    #     V_f_b = np.sum(probs[:, 1] * x**3) / np.sum(x**3)
    # else:
    #     V_f_b = np.sum(probs[:, 0] * x**3) / np.sum(x**3)

    # return mu1, mu2, sigma1, sigma2, means[0], means[1], sigmas[0], sigmas[
    #     1], weights[0], weights[1], f_s, f_b, V_f_b

    return mu1, sigma1


oil_l = ['50 cst', '500 cst', '750 cst', '1000 cst', 'AR', 'AP']
for oil in oil_l:
    print(f"\n{oil}")
    file_path = Path(
        rf"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\zzz even tijdelijk\{oil}.csv"
    )

    D = get_D(file_path)
    fit(D, plot=True)
