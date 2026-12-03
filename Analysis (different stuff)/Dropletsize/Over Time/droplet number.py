import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

t_30 = np.array([0.25, 0.5, 0.75, 1, 1.5, 2, 2.5, 3, 4, 5])
N_30 = np.array([
    8755836.623391459, 3755146.703831496, 2717888.774646247, 1475913.356459936,
    708404.2911909539, 641926.637091944, 591595.6615650873, 382358.7021038045,
    326650.9845819807, 387411.6524175306
])

t_20 = np.array([
    0.33333, 0.583333, 0.83333, 1.083333, 1.583333, 2.083333, 2.583333,
    3.083333, 4.083333, 5.083333
])
N_20 = (0.2 / 0.3) * np.array([
    110749986.34095606, 21283243.99415367, 15051640.140330352,
    14743634.660174357, 11166653.856586765, 2793709.9813961904,
    2633701.014607275, 2632321.8971076445, 1432734.5534943813,
    775981.6003873105
])

# 30%, 20% together
plt.plot(t_30, N_30, marker='o', ms=4, c='darkblue', label='30% AP')
plt.plot(t_20, N_20, marker='o', ms=4, c='darkgreen', label='20% AP')
plt.title("Number of Droplets per $\mu l$")
plt.xlabel('time (hours)')
plt.ylabel(f"Number of droplets (#)")
plt.legend()
save_path = Path(
    r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis\Dropletsize\Over Time"
) / "dropletnumber.png"
plt.savefig(save_path)
plt.show()


t_30 = t_30[1:]
t_20 = t_20[1:]

N_p_30 = [3755146.703831496, 2717888.774646247, 1475913.356459936, 708404.2911909539, 641926.637091944,
        591595.6615650873, 382358.7021038045, 326650.9845819807, 387411.6524175306]
N_p_20 = [14188829.32943578, 10034426.760220235, 9829089.773449572, 7444435.904391177, 1862473.3209307934, 1755800.67640485,
        1754881.2647384298, 955156.3689962543, 517321.0669248738]

N_l_30 = [23534524.220296815, 25553099.912679993, 21401153.571865197, 17614508.80970434, 17546505.466313574,
        22680403.1757207, 16435990.861196764, 11724469.894202584, 13104638.267976822]
N_l_20 = [137400169.98529768, 116878133.55828331, 126729314.05666864, 111559073.78257588, 60718519.440955944, 65332237.5625385,
        74939893.42317165, 57896735.38182983, 36381953.42191158]

# 30% splitted
plt.plot(t_30, N_l_30, marker='o', ms=4, c='royalblue', label='small droplets')
plt.plot(t_30, N_p_30, marker='o', ms=4, c='darkblue', label='bigger droplets')
plt.title("30% AP: Number of Droplets per $\mu l$ - splitted")
plt.xlabel('time (hours)')
plt.ylabel(f"Number of droplets (#)")
plt.legend()
save_path = Path(
    r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis\Dropletsize\Over Time"
) / "dropletnumber splitted - 30%.png"
plt.savefig(save_path)
plt.show()

# 20% splitted
plt.plot(t_20, N_l_20, marker='o', ms=4, c='forestgreen', label='small droplets')
plt.plot(t_20, N_p_20, marker='o', ms=4, c='darkgreen', label='bigger droplets')
plt.title("20% AP: Number of Droplets per $\mu l$ - splitted")
plt.xlabel('time (hours)')
plt.ylabel(f"Number of droplets (#)")
plt.legend()
save_path = Path(
    r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis\Dropletsize\Over Time"
) / "dropletnumber splitted - 20%.png"
plt.savefig(save_path)
plt.show()