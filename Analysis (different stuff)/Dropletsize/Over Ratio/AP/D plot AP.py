import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
from pathlib import Path


D_mean_l = [5.1999, 9.8308, 11.0324]#, 12.9332]
D_std_l = [2.3847, 5.3159, 7.0896]#, 10.9278]
ratios = [30, 40, 50]#, 70]

plt.errorbar(ratios, D_mean_l, yerr=D_std_l, \
            fmt='o-', capsize=3, markersize=4, markerfacecolor='r')
ax = plt.gca()
ax.xaxis.set_major_locator(ticker.MultipleLocator(10))
ax.xaxis.set_minor_locator(ticker.MultipleLocator(5))
plt.title("AP: Mean Diameter Droplets")
plt.xlabel("Percentage Oil (%)")
plt.ylabel("$D_{mean}$ ($\mu$m)")
save_path = Path(r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis\Dropletsize\Random Ratio\AP") / "D plot AP.png"
plt.savefig(save_path)
plt.show()