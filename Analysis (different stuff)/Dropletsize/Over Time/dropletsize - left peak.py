import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

time_l_30 = np.array([0.5, 0.75, 1, 1.5, 2, 2.5, 3, 4, 5])
time_l_20 = np.array([0.583333, 0.83333, 1.083333, 1.583333, 2.083333, 2.583333, 3.083333, 4.083333, 5.083333])

droplets_mean_30 = np.array([1.8275, 1.8864, 2.2017, 2.4471, 2.3655, 2.1943, 2.5496, 2.7131, 2.5876])
droplets_error_30 = np.array([0.4109, 0.4655, 0.6873, 0.9150, 0.8852, 0.7741, 1.1079, 1.2665, 1.1419])

droplets_mean_20 = np.array([0.8356, 0.8314, 0.8259, 0.9827, 1.3740, 1.3647, 1.3152, 1.5402, 1.8373])
droplets_error_20 = np.array([0.1700, 0.1724, 0.1700, 0.2780, 0.5903, 0.5767, 0.5680, 0.7774, 1.0595])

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

ax.loglog()
ax.set_title("Mean Droplet size - left peak")
# plt.ylim(0,12)
ax.set_xlabel('time (hours)')
ax.set_ylabel(f"Mean droplet size ($\mu m$)")
ax.legend()

inset_ax = ax.inset_axes([0.01, 0.80, 0.3, 0.2])
inset_ax.text(0.5, 0.5, "$30\% \ \mathrm{AP:} D \propto t^{0.17}$ \n $20\% \ \mathrm{AP:} D \propto t^{0.28}$",
                ha='center', va='center', transform=inset_ax.transAxes)
inset_ax.axis('off')  

save_path = Path(r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis\Dropletsize\Over Time") / "Left peak.png"
plt.savefig(save_path)
plt.show()


