import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

time_l_30 = np.array([0.25, 0.5, 0.75, 1, 1.5, 2, 2.5, 3, 4, 5])
time_l_20 = np.array([0.33333, 0.583333, 0.83333, 1.083333, 1.583333, 2.083333, 2.583333, 3.083333, 4.083333, 5.083333])

droplets_mean_30 = np.array([4.0297, 4.0948, 4.2682, 4.5805, 5.2957, 5.7735, 5.7227, 6.0534, 7.0946, 6.8391])
droplets_error_30 = np.array([2.1397, 2.0217, 2.3059, 2.4547, 3.1101, 3.4307, 3.6150, 3.8506, 4.3311, 4.0499])

droplets_mean_20 = np.array([1.7295, 2.3646, 2.7454, 2.7249, 2.6829, 3.4693, 3.4045, 3.3220, 3.3653, 3.815])
droplets_error_20 = np.array([0.9788, 1.2521, 1.5177, 1.5512, 1.5751, 2.2023, 2.2852, 2.2362, 2.3979, 2.7394])

log_t_30 = np.log(time_l_30)
log_t_20 = np.log(time_l_20)
log_D_30 = np.log(droplets_mean_30)
log_D_20 = np.log(droplets_mean_20)

n_30, b_30 = np.polyfit(log_t_30, log_D_30, 1)
n_20, b_20 = np.polyfit(log_t_20, log_D_20, 1)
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
ax.set_title("Mean Droplet size - total")
# plt.ylim(0,12)
ax.set_xlabel('time (hours)')
ax.set_ylabel(f"Mean droplet size ($\mu m$)")
ax.legend()

inset_ax = ax.inset_axes([0.01, 0.80, 0.3, 0.2])
inset_ax.text(0.5, 0.5, "$30\% \ \mathrm{AP:} D \propto t^{0.2}$ \n $20\% \ \mathrm{AP:} D \propto t^{0.25}$",
                ha='center', va='center', transform=inset_ax.transAxes)
inset_ax.axis('off')  

save_path = Path(r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis\Dropletsize\Over Time") / "Total.png"
plt.savefig(save_path)
plt.show()