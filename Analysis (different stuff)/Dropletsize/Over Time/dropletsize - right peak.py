import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

time_l_30 = np.array([0.25, 0.5, 0.75, 1, 1.5, 2, 2.5, 3, 4, 5])
time_l_20 = np.array([0.33333, 0.583333, 0.83333, 1.083333, 1.583333, 2.083333, 2.583333, 3.083333, 4.083333, 5.083333])

droplets_mean_30 = np.array([4.0297, 4.8534, 5.2860, 6.1574, 7.6313, 8.0965, 8.2593, 9.2290, 10.1226, 9.6294])
droplets_error_30 = np.array([2.1397, 1.7614, 2.0091, 1.8626, 2.1930, 2.4383, 2.5784, 2.4376, 2.8596, 2.5811])

droplets_mean_20 = np.array([1.7295, 2.7707, 3.1539, 3.1615, 3.3348, 4.9395, 4.9729, 4.9395, 5.6300, 6.7104])
droplets_error_20 = np.array([0.9788, 1.0911, 1.3564, 1.3903, 1.3672, 1.6635, 1.8227, 1.7055, 1.6947, 1.6397])

log_t_30 = np.log(time_l_30)
log_t_20 = np.log(time_l_20)
log_D_30 = np.log(droplets_mean_30)
log_D_20 = np.log(droplets_mean_20)

n_30, b_30 = np.polyfit(log_t_30, log_D_30, 1, w=1/droplets_error_30)
n_20, b_20 = np.polyfit(log_t_20, log_D_20, 1, w=1/droplets_error_20)
print(n_30, n_20)

# 30%, 20% together, without errors
fig, ax = plt.subplots()
ax.errorbar(time_l_30, droplets_mean_30, yerr=droplets_error_30,
            marker='o', markersize=4, linestyle='None', c='darkblue', label= '30% AP')
ax.plot(time_l_30, np.exp(b_30) * time_l_30**n_30)


ax.errorbar(time_l_20, droplets_mean_20, yerr=droplets_error_20,
            marker='o', markersize=4, linestyle='None', c='darkgreen', label= '20% AP')
ax.plot(time_l_20, np.exp(b_20) * time_l_20**n_20, c='forestgreen')
# ax.loglog()
ax.set_title("Mean Droplet size - right peak")
# plt.ylim(0,12)
ax.set_xlabel('time (hours)')
ax.set_ylabel(f"Mean droplet size ($\mu m$)")
ax.legend()

inset_ax = ax.inset_axes([0.65, 0.05, 0.3, 0.2])
inset_ax.text(0.5, 0.5, "$30\% \ \mathrm{AP:} D \propto t^{0.33}$ \n $20\% \ \mathrm{AP:} D \propto t^{0.46}$",
                ha='center', va='center', transform=inset_ax.transAxes)
inset_ax.axis('off')  

save_path = Path(r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis\Dropletsize\Over Time") / "Right peak.png"
plt.savefig(save_path)
plt.show()