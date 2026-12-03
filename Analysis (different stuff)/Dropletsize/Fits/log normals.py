import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
import csv
from sklearn.mixture import GaussianMixture
from scipy.stats import gamma


def get_D(path):
    D_l = []
    with open(path, 'r') as csvfile:
        reader = list(csv.reader(csvfile))

        for line in reader[1:]:
            D_l.append(2 * np.sqrt(float(line[1])) / np.pi)

    return D_l


def kwartier_30():
    file_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\24 4 26 confocal\30% AP over time"
    )
    version_1 = "30% AP 12 min.csv"
    version_2 = "30% AP 15 min.csv"
    version_3 = "30% AP 16 min.csv"
    version_4 = "30% AP 17 min.csv"

    D_1 = get_D(file_path / version_1)
    D_2 = get_D(file_path / version_2)
    D_3 = get_D(file_path / version_3)
    D_4 = get_D(file_path / version_4)
    return D_1 + D_2 + D_3 + D_4
def half_uur_30():
    file_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\24 4 26 confocal\30% AP over time"
    )
    version_1 = "30% AP 30 min.csv"
    version_2 = "30% AP 31 min.csv"
    version_3 = "30% AP 32 min.csv"
    version_4 = "30% AP 33 min.csv"

    D_1 = get_D(file_path / version_1)
    D_2 = get_D(file_path / version_2)
    D_3 = get_D(file_path / version_3)
    D_4 = get_D(file_path / version_4)
    return D_1 + D_2 + D_3 + D_4
def drie_kwartier_30():
    file_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\24 4 26 confocal\30% AP over time"
    )
    version_1 = "30% AP 45 min.csv"
    version_2 = "30% AP 46 min.csv"
    version_3 = "30% AP 46_1 min.csv"
    version_4 = "30% AP 47 min.csv"

    D_1 = get_D(file_path / version_1)
    D_2 = get_D(file_path / version_2)
    D_3 = get_D(file_path / version_3)
    D_4 = get_D(file_path / version_4)
    return D_1 + D_2 + D_3 + D_4
def uur_30():
    file_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\24 4 26 confocal\30% AP over time"
    )
    version_1 = "30% AP 57 min.csv"
    version_2 = "30% AP 58 min.csv"
    version_3 = "30% AP 59 min.csv"
    version_4 = "30% AP 1 h.csv"

    D_1 = get_D(file_path / version_1)
    D_2 = get_D(file_path / version_2)
    D_3 = get_D(file_path / version_3)
    D_4 = get_D(file_path / version_4)
    return D_1 + D_2 + D_3 + D_4
def anderhalf_uur_30():
    file_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\24 4 26 confocal\30% AP over time"
    )
    version_1 = "30% AP 1 h 30 min.csv"
    version_2 = "30% AP 1 h 31 min.csv"
    version_3 = "30% AP 1 h 32 min.csv"
    version_4 = "30% AP 1 h 33 min.csv"

    D_1 = get_D(file_path / version_1)
    D_2 = get_D(file_path / version_2)
    D_3 = get_D(file_path / version_3)
    D_4 = get_D(file_path / version_4)
    return D_1 + D_2 + D_3 + D_4
def twee_uur_30():
    file_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\24 4 26 confocal\30% AP over time"
    )
    version_1 = "30% AP 2 h.csv"
    version_2 = "30% AP 2 h 1 min.csv"
    version_3 = "30% AP 2 h 2 min.csv"
    version_4 = "30% AP 2 h 3 min.csv"

    D_1 = get_D(file_path / version_1)
    D_2 = get_D(file_path / version_2)
    D_3 = get_D(file_path / version_3)
    D_4 = get_D(file_path / version_4)
    return D_1 + D_2 + D_3 + D_4
def tweeenhalf_uur_30():
    file_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\24 4 26 confocal\30% AP over time"
    )
    version_1 = "30% AP 2 h 29 min.csv"
    version_2 = "30% AP 2 h 30 min.csv"
    version_3 = "30% AP 2 h 31 min.csv"
    version_4 = "30% AP 2 h 32 min.csv"

    D_1 = get_D(file_path / version_1)
    D_2 = get_D(file_path / version_2)
    D_3 = get_D(file_path / version_3)
    D_4 = get_D(file_path / version_4)
    return D_1 + D_2 + D_3 + D_4
def drie_uur_30():
    file_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\24 4 26 confocal\30% AP over time"
    )
    version_1 = "30% AP 2 h 59 min.csv"
    version_2 = "30% AP 3 h.csv"
    version_3 = "30% AP 3 h 1 min.csv"
    version_4 = "30% AP 3 h 2 min.csv"

    D_1 = get_D(file_path / version_1)
    D_2 = get_D(file_path / version_2)
    D_3 = get_D(file_path / version_3)
    D_4 = get_D(file_path / version_4)
    return D_1 + D_2 + D_3 + D_4
def vier_uur_30():
    file_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\24 4 26 confocal\30% AP over time"
    )
    version_1 = "30% AP 4 h 1 min.csv"
    version_2 = "30% AP 4 h 2 min.csv"
    version_3 = "30% AP 4 h 3 min.csv"
    version_4 = "30% AP 4 h 4 min.csv"

    D_1 = get_D(file_path / version_1)
    D_2 = get_D(file_path / version_2)
    D_3 = get_D(file_path / version_3)
    D_4 = get_D(file_path / version_4)
    return D_1 + D_2 + D_3 + D_4
def vijf_uur_30():
    file_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\24 4 26 confocal\30% AP over time"
    )
    version_1 = "30% AP 5 h.csv"
    version_2 = "30% AP 5 h 1 min.csv"
    version_3 = "30% AP 5 h 2 min.csv"
    version_4 = "30% AP 5 h 3 min.csv"

    D_1 = get_D(file_path / version_1)
    D_2 = get_D(file_path / version_2)
    D_3 = get_D(file_path / version_3)
    D_4 = get_D(file_path / version_4)
    return D_1 + D_2 + D_3 + D_4
def vier_dagen_30():
    file_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\29 4 26 confocal\30% AP"
    )
    version_1 = "30 AP 4.csv"
    version_2 = "30 AP 5.csv"
    version_3 = "30 AP 6.csv"
    version_4 = "30 AP 7.csv"
    version_5 = "30 AP 8.csv"
    version_6 = "30 AP 9.csv"
    version_7 = "30 AP 10.csv"
    version_8 = "30 AP 11.csv"

    D_1 = get_D(file_path / version_1)
    D_2 = get_D(file_path / version_2)
    D_3 = get_D(file_path / version_3)
    D_4 = get_D(file_path / version_4)
    D_5 = get_D(file_path / version_5)
    D_6 = get_D(file_path / version_6)
    D_7 = get_D(file_path / version_7)
    D_8 = get_D(file_path / version_8)
    return D_1 + D_2 + D_3 + D_4 + D_5 + D_6 + D_7 + D_8
def kwartier_20():
    file_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\24 4 26 confocal\20% AP over time"
    )
    version_1 = "20% AP 20 min.csv"
    version_2 = "20% AP 22 min.csv"
    version_3 = "20% AP 23 min.csv"
    version_4 = "20% AP 24 min.csv"
    version_5 = "20% AP 25 min.csv"

    D_1 = get_D(file_path / version_1)
    D_2 = get_D(file_path / version_2)
    D_3 = get_D(file_path / version_3)
    D_4 = get_D(file_path / version_4)
    D_5 = get_D(file_path / version_5)
    return D_1 + D_2 + D_3 + D_4 + D_5
def half_uur_20():
    file_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\24 4 26 confocal\20% AP over time"
    )
    version_1 = "20% AP 31 min.csv"
    version_2 = "20% AP 36 min.csv"
    version_3 = "20% AP 37 min.csv"
    version_4 = "20% AP 38 min.csv"

    D_1 = get_D(file_path / version_1)
    D_2 = get_D(file_path / version_2)
    D_3 = get_D(file_path / version_3)
    D_4 = get_D(file_path / version_4)
    return D_1 + D_2 + D_3 + D_4
def drie_kwartier_20():
    file_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\24 4 26 confocal\20% AP over time"
    )
    version_1 = "20% AP 49 min.csv"
    version_2 = "20% AP 50 min.csv"
    version_3 = "20% AP 51 min.csv"
    version_4 = "20% AP 52 min.csv"

    D_1 = get_D(file_path / version_1)
    D_2 = get_D(file_path / version_2)
    D_3 = get_D(file_path / version_3)
    D_4 = get_D(file_path / version_4)
    return D_1 + D_2 + D_3 + D_4
def uur_20():
    file_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\24 4 26 confocal\20% AP over time"
    )
    version_1 = "20% AP 1 h 2 min.csv"
    version_2 = "20% AP 1 h 3 min.csv"
    version_3 = "20% AP 1 h 4 min.csv"
    version_4 = "20% AP 1 h 5 min.csv"

    D_1 = get_D(file_path / version_1)
    D_2 = get_D(file_path / version_2)
    D_3 = get_D(file_path / version_3)
    D_4 = get_D(file_path / version_4)
    return D_1 + D_2 + D_3 + D_4
def anderhalf_uur_20():
    file_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\24 4 26 confocal\20% AP over time"
    )
    version_1 = "20% AP 1 h 33 min.csv"
    version_2 = "20% AP 1 h 34 min.csv"
    version_3 = "20% AP 1 h 35 min.csv"
    version_4 = "20% AP 1 h 36 min.csv"

    D_1 = get_D(file_path / version_1)
    D_2 = get_D(file_path / version_2)
    D_3 = get_D(file_path / version_3)
    D_4 = get_D(file_path / version_4)
    return D_1 + D_2 + D_3 + D_4
def twee_uur_20():
    file_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\24 4 26 confocal\20% AP over time"
    )
    version_1 = "20% AP 2 h 3 min.csv"
    version_2 = "20% AP 2 h 4 min.csv"
    version_3 = "20% AP 2 h 5 min.csv"
    version_4 = "20% AP 2 h 6 min.csv"

    D_1 = get_D(file_path / version_1)
    D_2 = get_D(file_path / version_2)
    D_3 = get_D(file_path / version_3)
    D_4 = get_D(file_path / version_4)
    return D_1 + D_2 + D_3 + D_4
def tweeenhalf_uur_20():
    file_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\24 4 26 confocal\20% AP over time"
    )
    version_1 = "20% AP 2 h 33 min.csv"
    version_2 = "20% AP 2 h 34 min.csv"
    version_3 = "20% AP 2 h 35 min.csv"
    version_4 = "20% AP 2 h 36 min.csv"

    D_1 = get_D(file_path / version_1)
    D_2 = get_D(file_path / version_2)
    D_3 = get_D(file_path / version_3)
    D_4 = get_D(file_path / version_4)
    return D_1 + D_2 + D_3 + D_4
def drie_uur_20():
    file_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\24 4 26 confocal\20% AP over time"
    )
    version_1 = "20% AP 3 h 2 min.csv"
    version_2 = "20% AP 3 h 3 min.csv"
    version_3 = "20% AP 3 h 4 min.csv"
    version_4 = "20% AP 3 h 5 min.csv"

    D_1 = get_D(file_path / version_1)
    D_2 = get_D(file_path / version_2)
    D_3 = get_D(file_path / version_3)
    D_4 = get_D(file_path / version_4)
    return D_1 + D_2 + D_3 + D_4
def vier_uur_20():
    file_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\24 4 26 confocal\20% AP over time"
    )
    version_1 = "20% AP 4 h 4 min.csv"
    version_2 = "20% AP 4 h 5 min.csv"
    version_3 = "20% AP 4 h 6 min.csv"
    version_4 = "20% AP 4 h 7 min.csv"

    D_1 = get_D(file_path / version_1)
    D_2 = get_D(file_path / version_2)
    D_3 = get_D(file_path / version_3)
    D_4 = get_D(file_path / version_4)
    return D_1 + D_2 + D_3 + D_4
def vijf_uur_20():
    file_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\24 4 26 confocal\20% AP over time"
    )
    version_1 = "20% AP 5 h 2 min.csv"
    version_2 = "20% AP 5 h 3 min.csv"
    version_3 = "20% AP 5 h 4 min.csv"
    version_4 = "20% AP 5 h 5 min.csv"

    D_1 = get_D(file_path / version_1)
    D_2 = get_D(file_path / version_2)
    D_3 = get_D(file_path / version_3)
    D_4 = get_D(file_path / version_4)
    return D_1 + D_2 + D_3 + D_4
def vier_dagen_20():
    file_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\29 4 26 confocal\20% AP"
    )
    version_1 = "20 AP 1.csv"
    version_2 = "20 AP 2.csv"
    version_3 = "20 AP 3.csv"
    version_4 = "20 AP 4.csv"
    version_5 = "20 AP 5.csv"
    version_6 = "20 AP 6.csv"
    version_7 = "20 AP 10.csv"
    version_8 = "20 AP 11.csv"

    D_1 = get_D(file_path / version_1)
    D_2 = get_D(file_path / version_2)
    D_3 = get_D(file_path / version_3)
    D_4 = get_D(file_path / version_4)
    D_5 = get_D(file_path / version_5)
    D_6 = get_D(file_path / version_6)
    D_7 = get_D(file_path / version_7)
    D_8 = get_D(file_path / version_8)
    return D_1 + D_2 + D_3 + D_4 + D_5 + D_6 + D_7 + D_8



def fit(D_l, plot):
    x = np.array(D_l)
    log_x = np.log(x).reshape(-1, 1)

    gmm = GaussianMixture(n_components=2, covariance_type='full')
    gmm.fit(log_x)

    weights = gmm.weights_
    means = gmm.means_.flatten()
    sigmas = np.sqrt(gmm.covariances_).flatten()

     # in x-space
    mu1 = np.exp(means[0] + 0.5 * sigmas[0]**2)
    mu2 = np.exp(means[1] + 0.5 * sigmas[1]**2)
    sigma1 = np.sqrt(np.exp(2 * means[0] + sigmas[0]**2) * (np.exp(sigmas[0]**2) - 1))
    sigma2 = np.sqrt(np.exp(2 * means[1] + sigmas[1]**2) * (np.exp(sigmas[1]**2) - 1))

    if plot:
        fig, ax = plt.subplots()      
        ax.hist(x, bins=100, density=True, alpha=0.75)
        ax.set_title('Droplet Diameter Distribution - LogNormal fit')
        ax.set_xlabel('Diameter $(\mu m)$')
        ax.set_ylabel('Probability Density')
        x_grid = np.linspace(min(x), max(x), 500)
        log_x_grid = np.log(x_grid)

        pdf = np.zeros_like(x_grid)

        for w, mu, sigma in zip(weights, means, sigmas):
            pdf += w * (1/(x_grid * sigma * np.sqrt(2*np.pi))) * \
                np.exp(-(log_x_grid - mu)**2 / (2*sigma**2))
            
        inset_ax = ax.inset_axes([0.6, 0.7, 0.3, 0.2])
        inset_ax.text(0.5, 0.5, f"$D_{{1, mean}} = {mu1:.1f} \ \mu m$\n$D_{{2, mean}} = {mu2:.1f} \ \mu m$ ",
                    ha='center', va='center', transform=inset_ax.transAxes)
        inset_ax.axis('off')

        ax.plot(x_grid, pdf, 'r-')
        # plt.xscale('log')
        plt.show()

    # print(f"fit results:\n{mu1:.2f} \u00B1 {sigma1:.2f} um\n{mu2:.2f} \u00B1 {sigma2:.2f} um")

    probs = gmm.predict_proba(log_x)
    if np.sum(probs[:, 0]) > np.sum(probs[:, 1]):
        N_small = np.sum(probs[:, 0])
        N_large = np.sum(probs[:, 1])
    else:
        N_small = np.sum(probs[:, 1])
        N_large = np.sum(probs[:, 0])

    f_s = N_small / len(probs)
    f_b = N_large / len(probs)

    if np.sum(probs[:, 1] * x**3) / np.sum(x**3) > np.sum(
            probs[:, 0] * x**3) / np.sum(x**3):
        V_f_b = np.sum(probs[:, 1] * x**3) / np.sum(x**3)
    else:
        V_f_b = np.sum(probs[:, 0] * x**3) / np.sum(x**3)

    return mu1, mu2, sigma1, sigma2, means[0], means[1], sigmas[0], sigmas[
        1], weights[0], weights[1], f_s, f_b, V_f_b



def gamma_fit(D_l, plot):
    x = np.array(D_l).reshape(-1, 1)

    gmm = GaussianMixture(n_components=2, random_state=0)
    labels = gmm.fit_predict(x)

    x1 = x[labels == 0].flatten()
    x2 = x[labels == 1].flatten()

    shape1, loc1, scale1 = gamma.fit(x1, floc=0)
    shape2, loc2, scale2 = gamma.fit(x2, floc=0)
    w1, w2 = gmm.weights_
    means = gmm.means_.flatten()

    if plot:
        plt.hist(x, bins=100, density=True, alpha=0.75)
        plt.title('Droplet Diameter Distribution - Gamma fit')
        plt.xlabel('Diameter $(\mu m)$')
        plt.ylabel('Probability Density')
        x_grid = np.linspace(min(x), max(x), 500)
        plt.plot(x_grid,
                 w1 * gamma.pdf(x_grid, shape1, loc=loc1, scale=scale1) + w2 * gamma.pdf(x_grid, shape2, loc=loc2, scale=scale2),
                 'r-',
                 label='gamma pdf')
        plt.show()



def right_peak():
    # 30%
    y = []
    y_sigma = []
    x = [0.25, 0.5, 0.75, 1, 1.5, 2, 2.5, 3, 4, 5]
    times = [
        kwartier_30, half_uur_30, drie_kwartier_30, uur_30, anderhalf_uur_30,
        twee_uur_30, tweeenhalf_uur_30, drie_uur_30, vier_uur_30, vijf_uur_30
    ]

    for time_func in times:
        mu1, mu2, sigma1, sigma2, m1, m2, s1, s2, w1, w2, f_s, f_b, V_f_b = fit(
            time_func(), False)
        if mu1 > mu2:
            mu_right = mu1
            sigma_right = sigma1
        else:
            mu_right = mu2
            sigma_right = sigma2
        y.append(mu_right)
        y_sigma.append(sigma_right)

    x = np.array(x)
    y = np.array(y)
    y_sigma = np.array(y_sigma)
    log_x = np.log(x)
    log_y = np.log(y)

    n, b = np.polyfit(log_x, log_y, 1, w=1 / y_sigma)
    # print(n)

    fig, ax = plt.subplots()
    ax.errorbar(x,
                y,
                yerr=y_sigma,
                marker='o',
                markersize=4,
                linestyle='None',
                c='darkblue',
                label='30% AP')
    ax.plot(x, np.exp(b) * x**n)

    # 20%
    y = []
    y_sigma = []
    x = [
        0.33333, 0.583333, 0.83333, 1.083333, 1.583333, 2.083333, 2.583333,
        3.083333, 4.083333, 5.083333
    ]
    times = [
        kwartier_20, half_uur_20, drie_kwartier_20, uur_20, anderhalf_uur_20,
        twee_uur_20, tweeenhalf_uur_20, drie_uur_20, vier_uur_20, vijf_uur_20
    ]

    for time_func in times:
        mu1, mu2, sigma1, sigma2, m1, m2, s1, s2, w1, w2, f_s, f_b, V_f_b = fit(
            time_func(), False)
        if mu1 > mu2:
            mu_right = mu1
            sigma_right = sigma1
        else:
            mu_right = mu2
            sigma_right = sigma2
        y.append(mu_right)
        y_sigma.append(sigma_right)

    x = np.array(x)
    y = np.array(y)
    y_sigma = np.array(y_sigma)
    log_x = np.log(x)
    log_y = np.log(y)

    n, b = np.polyfit(log_x, log_y, 1, w=1 / y_sigma)
    # print(n)

    ax.errorbar(x,
                y,
                yerr=y_sigma,
                marker='o',
                markersize=4,
                linestyle='None',
                c='darkgreen',
                label='20% AP')
    ax.plot(x, np.exp(b) * x**n, c='forestgreen')

    # finishing plot
    ax.set_title("Mean Droplet size from LogNormal fit - right peak")
    ax.set_xlabel('time (hours)')
    ax.set_ylabel(f"Mean droplet diameter ($\mu m$)")
    ax.legend()
    # ax.loglog()
    inset_ax = ax.inset_axes([0.0, 0.80, 0.3, 0.2])
    inset_ax.text(
        0.5,
        0.5,
        "$30\% \ \mathrm{AP:} D \propto t^{0.23}$ \n $20\% \ \mathrm{AP:} D \propto t^{0.37}$",
        ha='center',
        va='center',
        transform=inset_ax.transAxes)
    inset_ax.axis('off')
    save_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis\Dropletsize\Fits"
    ) / "Right peak - fits.png"
    plt.savefig(save_path)
    plt.show()



def left_peak():
    # 30%
    y = []
    y_sigma = []
    x = [0.25, 0.5, 0.75, 1, 1.5, 2, 2.5, 3, 4, 5]
    times = [
        kwartier_30, half_uur_30, drie_kwartier_30, uur_30, anderhalf_uur_30,
        twee_uur_30, tweeenhalf_uur_30, drie_uur_30, vier_uur_30, vijf_uur_30
    ]

    for time_func in times:
        mu1, mu2, sigma1, sigma2, m1, m2, s1, s2, w1, w2, f_s, f_b, V_f_b = fit(
            time_func(), False)
        if mu1 < mu2:
            mu_left = mu1
            sigma_left = sigma1
        else:
            mu_left = mu2
            sigma_left = sigma2
        y.append(mu_left)
        y_sigma.append(sigma_left)

    x = np.array(x)
    y = np.array(y)
    y_sigma = np.array(y_sigma)
    log_x = np.log(x)
    log_y = np.log(y)

    n, b = np.polyfit(log_x, log_y, 1, w=1 / y_sigma)
    # print(n)

    fig, ax = plt.subplots()
    ax.errorbar(x,
                y,
                yerr=y_sigma,
                marker='o',
                markersize=4,
                linestyle='None',
                c='darkblue',
                label='30% AP')
    ax.plot(x, np.exp(b) * x**n)

    # 20%
    y = []
    y_sigma = []
    x = [
        0.33333, 0.583333, 0.83333, 1.083333, 1.583333, 2.083333, 2.583333,
        3.083333, 4.083333, 5.083333
    ]
    times = [
        kwartier_20, half_uur_20, drie_kwartier_20, uur_20, anderhalf_uur_20,
        twee_uur_20, tweeenhalf_uur_20, drie_uur_20, vier_uur_20, vijf_uur_20
    ]

    for time_func in times:
        mu1, mu2, sigma1, sigma2, m1, m2, s1, s2, w1, w2, f_s, f_b, V_f_b = fit(
            time_func(), False)
        if mu1 < mu2:
            mu_left = mu1
            sigma_left = sigma1
        else:
            mu_left = mu2
            sigma_left = sigma2
        y.append(mu_left)
        y_sigma.append(sigma_left)

    x = np.array(x)[2:]
    y = np.array(y)[2:]
    y_sigma = np.array(y_sigma)[2:]
    log_x = np.log(x)
    log_y = np.log(y)

    n, b = np.polyfit(log_x, log_y, 1, w=1 / y_sigma)
    # print(n)

    ax.errorbar(x,
                y,
                yerr=y_sigma,
                marker='o',
                markersize=4,
                linestyle='None',
                c='darkgreen',
                label='20% AP')
    ax.plot(x, np.exp(b) * x**n, c='forestgreen')

    # finishing plot
    ax.set_title("Mean Droplet size from LogNormal fit - left peak")
    ax.set_xlabel('time (hours)')
    ax.set_ylabel(f"Mean droplet diameter ($\mu m$)")
    ax.legend()
    # ax.loglog()
    inset_ax = ax.inset_axes([0.0, 0.80, 0.3, 0.2])
    inset_ax.text(
        0.5,
        0.5,
        "$30\% \ \mathrm{AP:} D \propto t^{0.02}$ \n $20\% \ \mathrm{AP:} D \propto t^{0.02}$",
        ha='center',
        va='center',
        transform=inset_ax.transAxes)
    inset_ax.axis('off')
    save_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis\Dropletsize\Fits"
    ) / "Left peak - fits.png"
    plt.savefig(save_path)
    plt.show()



def volumefraction():
    # 30%
    y = []
    x = [0.25, 0.5, 0.75, 1, 1.5, 2, 2.5, 3, 4, 5]
    times = [
        kwartier_30, half_uur_30, drie_kwartier_30, uur_30, anderhalf_uur_30,
        twee_uur_30, tweeenhalf_uur_30, drie_uur_30, vier_uur_30, vijf_uur_30
    ]

    for time_func in times:
        mu1, mu2, sigma1, sigma2, m1, m2, s1, s2, w1, w2, f_s, f_b, V_f_b = fit(
            time_func(), False)
        if m1 > m2:
            m_right = m1
            s_right = s1
            m_left = m2
            s_left = s2
            w_right = w1
            w_left = w2
        else:
            m_right = m2
            s_right = s2
            m_left = m1
            s_left = s1
            w_right = w2
            w_left = w1

        V_left = w_left * np.exp(3 * m_left + 0.5 * 3**2 * s_left**2)
        V_right = w_right * np.exp(3 * m_right + 0.5 * 3**2 * s_right**2)
        V_frac = V_right / (V_left + V_right)
        y.append(V_frac)
        y.append

    plt.scatter(x, y, c='darkblue', s=16, label='30% AP')
    x = np.array(x)
    y = np.array(y)
    log_x = np.log(x)
    log_y = np.log(y)
    n, b = np.polyfit(log_x, log_y, 1)
    print(n)
    plt.plot(x, np.exp(b) * x**n)
    plt.title("Volume fraction of the right peak - 30% AP")
    plt.xlabel('time (hours)')
    plt.ylabel('Volume fraction')
    plt.legend()
    save_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis\Dropletsize\Fits"
    ) / "Volume fraction 30- fits.png"
    plt.savefig(save_path)
    plt.show()

    # 20%
    y = []
    x = [
        0.33333, 0.583333, 0.83333, 1.083333, 1.583333, 2.083333, 2.583333,
        3.083333, 4.083333, 5.083333
    ]
    times = [
        kwartier_20, half_uur_20, drie_kwartier_20, uur_20, anderhalf_uur_20,
        twee_uur_20, tweeenhalf_uur_20, drie_uur_20, vier_uur_20, vijf_uur_20
    ]

    for time_func in times:
        mu1, mu2, sigma1, sigma2, m1, m2, s1, s2, w1, w2, f_s, f_b, V_f_b = fit(
            time_func(), False)
        if m1 > m2:
            m_right = m1
            s_right = s1
            m_left = m2
            s_left = s2
            w_right = w1
            w_left = w2
        else:
            m_right = m2
            s_right = s2
            m_left = m1
            s_left = m1
            w_right = w2
            w_left = w1

        V_left = w_left * np.exp(3 * m_left + 0.5 * 3**2 * s_left**2)
        V_right = w_right * np.exp(3 * m_right + 0.5 * 3**2 * s_right**2)
        V_frac = V_right / (V_left + V_right)
        y.append(V_frac)

    plt.scatter(x, y, c='darkgreen', s=16, label='20% AP')
    x = np.array(x)
    y = np.array(y)
    log_x = np.log(x)
    log_y = np.log(y)
    n, b = np.polyfit(log_x, log_y, 1)
    print(n)
    plt.plot(x, np.exp(b) * x**n, c='forestgreen')
    plt.title("Volume fraction of the right peak - 20% AP")
    plt.xlabel('time (hours)')
    plt.ylabel('Volume fraction')
    plt.legend()
    save_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis\Dropletsize\Fits"
    ) / "Volume fraction 20- fits.png"
    plt.savefig(save_path)
    plt.show()



def volumefraction_emp():
    # 30%
    y = []
    x = [0.25, 0.5, 0.75, 1, 1.5, 2, 2.5, 3, 4, 5]
    times = [
        kwartier_30, half_uur_30, drie_kwartier_30, uur_30, anderhalf_uur_30,
        twee_uur_30, tweeenhalf_uur_30, drie_uur_30, vier_uur_30, vijf_uur_30
    ]

    for time_func in times:
        mu1, mu2, sigma1, sigma2, m1, m2, s1, s2, w1, w2, f_s, f_b, V_f_b = fit(
            time_func(), False)
        y.append(V_f_b)

    plt.scatter(x, y, c='darkblue', s=16, label='30% AP')
    x = np.array(x)
    y = np.array(y)
    log_x = np.log(x)
    log_y = np.log(y)
    n, b = np.polyfit(log_x, log_y, 1)
    print(n)
    plt.plot(x, np.exp(b) * x**n)
    plt.title("Volume fraction of the right peak emp.- 30% AP")
    plt.xlabel('time (hours)')
    plt.ylabel('Volume fraction')
    plt.legend()
    save_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis\Dropletsize\Fits"
    ) / "Volume fraction 30 emp.- fits.png"
    plt.savefig(save_path)
    plt.show()

    # 20%
    y = []
    x = [
        0.33333, 0.583333, 0.83333, 1.083333, 1.583333, 2.083333, 2.583333,
        3.083333, 4.083333, 5.083333
    ]
    times = [
        kwartier_20, half_uur_20, drie_kwartier_20, uur_20, anderhalf_uur_20,
        twee_uur_20, tweeenhalf_uur_20, drie_uur_20, vier_uur_20, vijf_uur_20
    ]

    for time_func in times:
        mu1, mu2, sigma1, sigma2, m1, m2, s1, s2, w1, w2, f_s, f_b, V_f_b = fit(
            time_func(), False)
        y.append(V_f_b)

    plt.scatter(x, y, c='darkgreen', s=16, label='30% AP')
    x = np.array(x)
    y = np.array(y)
    log_x = np.log(x)
    log_y = np.log(y)
    n, b = np.polyfit(log_x, log_y, 1)
    print(n)
    plt.plot(x, np.exp(b) * x**n, c='forestgreen')
    plt.title("Volume fraction of the right peak emp.- 20% AP")
    plt.xlabel('time (hours)')
    plt.ylabel('Volume fraction')
    plt.legend()
    save_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis\Dropletsize\Fits"
    ) / "Volume fraction 20 emp.- fits.png"
    plt.savefig(save_path)
    plt.show()



def numberfraction():
    # 30%
    y = []
    x = [0.25, 0.5, 0.75, 1, 1.5, 2, 2.5, 3, 4, 5]
    times = [
        kwartier_30, half_uur_30, drie_kwartier_30, uur_30, anderhalf_uur_30,
        twee_uur_30, tweeenhalf_uur_30, drie_uur_30, vier_uur_30, vijf_uur_30
    ]

    for time_func in times:
        mu1, mu2, sigma1, sigma2, m1, m2, s1, s2, w1, w2, f_s, f_b, V_f_b = fit(
            time_func(), False)
        y.append(f_b)

    plt.scatter(x, y, c='darkblue', s=16, label='30% AP')
    x = np.array(x)
    y = np.array(y)
    log_x = np.log(x)
    log_y = np.log(y)
    n, b = np.polyfit(log_x, log_y, 1)
    print(n)
    plt.plot(x, np.exp(b) * x**n)
    plt.xlabel('time (hours)')
    plt.ylabel('Numberfraction')
    plt.title("Numberfraction of right peak emp. - 30% AP")
    plt.legend()
    save_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis\Dropletsize\Fits"
    ) / "Number fraction 30 emp.- fits.png"
    plt.savefig(save_path)
    plt.show()

    # 20%
    y = []
    x = [
        0.33333, 0.583333, 0.83333, 1.083333, 1.583333, 2.083333, 2.583333,
        3.083333, 4.083333, 5.083333
    ]
    times = [
        kwartier_20, half_uur_20, drie_kwartier_20, uur_20, anderhalf_uur_20,
        twee_uur_20, tweeenhalf_uur_20, drie_uur_20, vier_uur_20, vijf_uur_20
    ]

    for time_func in times:
        mu1, mu2, sigma1, sigma2, m1, m2, s1, s2, w1, w2, f_s, f_b, V_f_b = fit(
            time_func(), False)
        y.append(f_b)

    plt.scatter(x, y, c='darkgreen', s=16, label='20% AP')
    x = np.array(x)
    y = np.array(y)
    log_x = np.log(x)
    log_y = np.log(y)
    n, b = np.polyfit(log_x, log_y, 1)
    print(n)
    plt.plot(x, np.exp(b) * x**n, c='forestgreen')
    plt.xlabel('time (hours)')
    plt.ylabel('Numberfraction')
    plt.title("Numberfraction of right peak emp. - 20% AP")
    plt.legend()
    save_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis\Dropletsize\Fits"
    ) / "Number fraction 20 emp.- fits.png"
    plt.savefig(save_path)
    plt.show()



def killer():
    # 30%
    y = []
    x = []
    times = [
        kwartier_30, half_uur_30, drie_kwartier_30, uur_30, anderhalf_uur_30,
        twee_uur_30, tweeenhalf_uur_30, drie_uur_30, vier_uur_30, vijf_uur_30
    ]

    for time_func in times:
        mu1, mu2, sigma1, sigma2, m1, m2, s1, s2, w1, w2, f_s, f_b, V_f_b = fit(
            time_func(), False)
        x.append(V_f_b)
        y.append(f_b)

    plt.scatter(x, y, c='darkblue', s=16, label='30% AP')
    plt.xlabel('Volumefraction')
    plt.ylabel('Numberfraction')
    plt.title("fractions of the right peak - 30% AP")
    plt.legend()
    save_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis\Dropletsize\Fits"
    ) / "Killer 30 - fits.png"
    plt.savefig(save_path)
    plt.show()

    # 20%
    y = []
    x = []
    times = [
        kwartier_20, half_uur_20, drie_kwartier_20, uur_20, anderhalf_uur_20,
        twee_uur_20, tweeenhalf_uur_20, drie_uur_20, vier_uur_20, vijf_uur_20
    ]

    for time_func in times:
        mu1, mu2, sigma1, sigma2, m1, m2, s1, s2, w1, w2, f_s, f_b, V_f_b = fit(
            time_func(), False)
        x.append(V_f_b)
        y.append(f_b)

    plt.scatter(x, y, c='darkgreen', s=16, label='30% AP')
    plt.xlabel('Volumefraction')
    plt.ylabel('Numberfraction')
    plt.title("fractions of the right peak - 20% AP")
    plt.legend()
    save_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis\Dropletsize\Fits"
    ) / "Killer 20 - fits.png"
    plt.savefig(save_path)
    plt.show()



def massatransfer():
    # 30%
    y = []
    x = [0.25, 0.5, 0.75, 1, 1.5, 2, 2.5, 3, 4, 5]
    times = [
        kwartier_30, half_uur_30, drie_kwartier_30, uur_30, anderhalf_uur_30,
        twee_uur_30, tweeenhalf_uur_30, drie_uur_30, vier_uur_30, vijf_uur_30
    ]

    for time_func in times:
        mu1, mu2, sigma1, sigma2, m1, m2, s1, s2, w1, w2, f_s, f_b, V_f_b = fit(
            time_func(), False)
        y.append((V_f_b) / f_b)

    plt.scatter(x, y, c='darkblue', s=16, label='30% AP')
    plt.xlabel('time (hours)')
    plt.ylabel('Volume per droplet')
    plt.title("volume per droplet right peak - 30% AP")
    plt.legend()
    save_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis\Dropletsize\Fits"
    ) / "Mass 30 emp.- fits.png"
    plt.savefig(save_path)
    plt.show()

    # 20%
    y = []
    x = [
        0.33333, 0.583333, 0.83333, 1.083333, 1.583333, 2.083333, 2.583333,
        3.083333, 4.083333, 5.083333
    ]
    times = [
        kwartier_20, half_uur_20, drie_kwartier_20, uur_20, anderhalf_uur_20,
        twee_uur_20, tweeenhalf_uur_20, drie_uur_20, vier_uur_20, vijf_uur_20
    ]

    for time_func in times:
        mu1, mu2, sigma1, sigma2, m1, m2, s1, s2, w1, w2, f_s, f_b, V_f_b = fit(
            time_func(), False)
        y.append((V_f_b) / f_b)

    plt.scatter(x, y, c='darkgreen', s=16, label='20% AP')
    x = np.array(x)
    y = np.array(y)
    log_x = np.log(x)
    log_y = np.log(y)
    n, b = np.polyfit(log_x, log_y, 1)
    print(n)
    plt.plot(x, np.exp(b) * x**n, c='forestgreen')
    plt.xlabel('time (hours)')
    plt.ylabel('Typical volume per droplet')
    plt.title("Typical volume per droplet right peak - 20% AP")
    plt.legend()
    save_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis\Dropletsize\Fits"
    ) / "Mass 20 emp.- fits.png"
    plt.savefig(save_path)
    plt.show()



def driedubbel():
    # 30%
    d = []
    phi = []
    f = []
    x = [0.25, 0.5, 0.75, 1, 1.5, 2, 2.5, 3, 4, 5]
    times = [
        kwartier_30, half_uur_30, drie_kwartier_30, uur_30, anderhalf_uur_30,
        twee_uur_30, tweeenhalf_uur_30, drie_uur_30, vier_uur_30, vijf_uur_30
    ]

    for time_func in times:
        mu1, mu2, sigma1, sigma2, m1, m2, s1, s2, w1, w2, f_s, f_b, phi_l = fit(
            time_func(), False)
        d.append(mu2)
        phi.append(phi_l)
        f.append(f_b)

    d = np.array(d)
    d = d / d[0]
    phi = np.array(phi) / phi[0]
    phi = phi / phi[0]
    f = np.array(f) / f[0]
    f = f / f[0]

    # plt.scatter(x, d, s=16, c='darkblue', label='Mean diameter')
    plt.scatter(x, f, s=16, c='darkgreen', label='Numberfraction')
    plt.scatter(x, phi, s=16, c='r', label='Volume fraction')
    # plt.ylim(0.95,1.5)
    plt.xlabel('time (hours)')
    plt.ylabel('Growth')
    plt.title("growth difference right peak- 30% AP")
    plt.legend()
    save_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis\Dropletsize\Fits"
    ) / "driedubbel 30 - fits.png"
    plt.savefig(save_path)
    plt.show()

    # 20%
    d = []
    phi = []
    f = []
    x = [
        0.33333, 0.583333, 0.83333, 1.083333, 1.583333, 2.083333, 2.583333,
        3.083333, 4.083333, 5.083333
    ]
    times = [
        kwartier_20, half_uur_20, drie_kwartier_20, uur_20, anderhalf_uur_20,
        twee_uur_20, tweeenhalf_uur_20, drie_uur_20, vier_uur_20, vijf_uur_20
    ]

    for time_func in times:
        mu1, mu2, sigma1, sigma2, m1, m2, s1, s2, w1, w2, f_s, f_b, phi_l = fit(
            time_func(), False)
        d.append(mu2)
        phi.append(phi_l)
        f.append(f_b)

    d = np.array(d)
    d = d / d[0]
    phi = np.array(phi) / phi[0]
    phi = phi / phi[0]
    f = np.array(f) / f[0]
    f = f / f[0]

    # plt.scatter(x, d, s=16, c='darkblue', label='Mean diameter')
    plt.scatter(x, f, s=16, c='darkgreen', label='Numberfraction')
    log_x = np.log(x)
    log_f = np.log(f)
    n, b = np.polyfit(log_x, log_f, 1)
    print(n)
    plt.plot(x, np.exp(b) * x**n, c='forestgreen')

    plt.scatter(x, phi, s=16, c='r', label='Volume fraction')
    log_x = np.log(x)
    log_phi = np.log(phi)
    n, b = np.polyfit(log_x, log_phi, 1)
    print(n)
    plt.plot(x, np.exp(b) * x**n, c='salmon')

    plt.xlabel('time (hours)')
    plt.ylabel('Growth')
    plt.title("Growth differences right peak - 20% AP")
    plt.legend()
    save_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis\Dropletsize\Fits"
    ) / "driedubbel 20 - fits.png"
    plt.savefig(save_path)
    plt.show()



massatransfer()