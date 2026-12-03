import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
from pathlib import Path

D_mean_l = [6.7678, 10.6303, 9.2656]#, 26.1767]
D_std_l = [3.4699, 4.2728, 3.5726]#, 19.1938]
ratios = [30, 40, 50]#, 70]

plt.errorbar(ratios, D_mean_l, yerr=D_std_l, \
            fmt='o-', capsize=3, markersize=4, markerfacecolor='r')
ax = plt.gca()
ax.xaxis.set_major_locator(ticker.MultipleLocator(10))
ax.xaxis.set_minor_locator(ticker.MultipleLocator(5))
plt.title("AR: Mean Diameter Droplets")
plt.xlabel("Percentage Oil (%)")
plt.ylabel("$D_{mean}$ ($\mu$m)")
save_path = Path(r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis\Dropletsize\Random Ratio\AR") / "D plot AR.png"
plt.savefig(save_path)
plt.show()