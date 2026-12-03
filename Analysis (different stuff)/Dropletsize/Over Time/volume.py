import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

# 30%
y_r = np.array([4.8534, 5.2860, 6.1574, 7.6313, 8.0965, 8.2593, 9.2290, 10.1226, 9.6294])
y_l = np.array([1.8275, 1.8864, 2.2017, 2.4471, 2.3655, 2.1943, 2.5496, 2.7131, 2.5876])
x = np.array([0.5, 0.75, 1, 1.5, 2, 2.5, 3, 4, 5])

V_total = y_r + y_l
V_frac = y_r/V_total

plt.scatter(x, V_frac, c='darkblue', s=16, label='30% AP')
log_x = np.log(x)
log_V_frac = np.log(V_frac)
n, b = np.polyfit(log_x, log_V_frac, 1)
print(n)
plt.plot(x, np.exp(b) * x**n)
plt.title("Volume fraction of the right peak - 30% AP")
plt.xlabel('time (hours)')
plt.ylabel('Volume fraction')
plt.legend()
save_path = Path(r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis\Dropletsize\Fits") / "Volume fraction 30- measurements.png"
plt.savefig(save_path)
plt.show()

# 20%
y_r = np.array([2.7707, 3.1539, 3.1615, 3.3348, 4.9395, 4.9729, 4.9395, 5.6300, 6.7104])
y_l = np.array([0.8356, 0.8314, 0.8259, 0.9827, 1.3740, 1.3647, 1.3152, 1.5402, 1.8373])
x = np.array([0.583333, 0.83333, 1.083333, 1.583333, 2.083333, 2.583333, 3.083333, 4.083333, 5.083333])

V_total = y_r + y_l
V_frac = y_r/V_total

plt.scatter(x, V_frac, c='darkgreen', s=16, label='20% AP')
log_x = np.log(x)
log_V_frac = np.log(V_frac)
n, b = np.polyfit(log_x, log_V_frac, 1)
print(n)
plt.plot(x, np.exp(b) * x**n, c='forestgreen')
plt.title("Volume fraction of the right peak - 20% AP")
plt.xlabel('time (hours)')
plt.ylabel('Volume fraction')
plt.legend()
save_path = Path(r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis\Dropletsize\Fits") / "Volume fraction 20- measurements.png"
plt.savefig(save_path)
plt.show()