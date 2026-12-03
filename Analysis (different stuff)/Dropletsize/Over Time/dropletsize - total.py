import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

time_l_30 = np.array([0.25, 0.5, 0.75, 1, 1.5, 2, 2.5, 3, 4, 5])
droplets_mean_30 = np.array([4.0297, 4.0948, 4.2682, 4.5805, 5.2957, 5.7735, 5.7227, 6.0534, 7.0946, 6.8391])
time_l_20 = np.array([0.33333, 0.583333, 0.83333, 1.083333, 1.583333, 2.083333, 2.583333, 3.083333, 4.083333, 5.083333])
droplets_error_30 = np.array([2.1397, 2.0217, 2.3059, 2.4547, 3.1101, 3.4307, 3.6150, 3.8506, 4.3311, 4.0499])

droplets_mean_20 = np.array([1.7295, 2.3646, 2.7454, 2.7249, 2.6829, 3.4693, 3.4045, 3.3220, 3.3653, 3.815])
droplets_error_20 = np.array([0.9788, 1.2521, 1.5177, 1.5512, 1.5751, 2.2023, 2.2852, 2.2362, 2.3979, 2.7394])

a, b = np.polyfit(time_l_30, droplets_mean_30, 1, w=1/droplets_error_30)
y_fit_30 = a*time_l_30 + b
c, d = np.polyfit(time_l_20, droplets_mean_20, 1, w=1/droplets_error_20)
y_fit_20 = c*time_l_20 + d

# 30%, 20% together, without errors
plt.scatter(time_l_30, droplets_mean_30, 
            marker='o', s=16, c='darkblue', label= '30% AP')
# plt.plot(time_l_30, y_fit_30)
plt.scatter(time_l_20, droplets_mean_20, 
            marker='o', s=16, c='darkgreen', label= '20% AP')
# plt.plot(time_l_20,y_fit_20, c='forestgreen')
plt.title("Mean Droplet size")
# plt.ylim(0,12)
plt.xlabel('time (hours)')
plt.ylabel(f"Mean droplet size ($\mu m$)")
plt.legend()
save_path = Path(r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis\Dropletsize\Over Time") / "dropletsize 30% & 20%.png"
plt.savefig(save_path)
plt.show()

# 30% with errors
plt.errorbar(time_l_30, droplets_mean_30, yerr=droplets_error_30, 
             fmt='o', capsize=3, markersize=4, markerfacecolor='darkblue',
            markeredgecolor='darkblue', ecolor='lightblue', label= 'data (30% AP)')
# plt.plot(time_l_30, y_fit_30, c='mediumblue')
plt.title("30% AP: Mean Droplet size")
# plt.ylim(0,12)
plt.xlabel('time (hours)')
plt.ylabel(f"Mean droplet size ($\mu m$)")
save_path = Path(r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis\Dropletsize\Over Time") / "dropletsize 30%.png"
plt.savefig(save_path)
plt.show()

# 20% with errors
plt.errorbar(time_l_20, droplets_mean_20, yerr=droplets_error_20, 
             fmt='o', capsize=3, markersize=4, markerfacecolor='darkgreen', 
             markeredgecolor='darkgreen', ecolor='lightgreen', label= 'data (20% AP)')
# plt.plot(time_l_20,y_fit_20, c='forestgreen')
plt.title("20% AP: Mean Droplet size")
# plt.ylim(0,12)
plt.xlabel('time (hours)')
plt.ylabel(f"Mean droplet size ($\mu m$)")
save_path = Path(r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis\Dropletsize\Over Time") / "dropletsize 20%.png"
plt.savefig(save_path)
plt.show()