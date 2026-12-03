import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.axes_grid1.inset_locator import inset_axes


def get_raw_df(version):
    file_name = f"Silicon Fluid Wacker_AR1000 - rednile oil_water - {version}.xlsx"
    file_path = Path(r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\dyed IFT")\
        / file_name

    df = pd.read_excel(file_path, sheet_name=2, header=2)

    df["Timestamp"] = pd.to_datetime(df["Timestamp"])
    df["seconds"] = (df["Timestamp"] -
                     df["Timestamp"].iloc[0]).dt.total_seconds()

    return df["seconds"], df["SFT [mN/m]"]

t_1, SFT_1 = get_raw_df(1)
t_2, SFT_2 = get_raw_df(2)
t_3, SFT_3 = get_raw_df(3)

s_1 = list(SFT_1)
s_2 = list(SFT_2)
s_3 = list(SFT_3)
all_l = s_1 + s_2 + s_3
mean_sft = np.mean(np.array(all_l))
std_sft = np.std(np.array(all_l))
print('red nile AR:')
print(mean_sft)
print(std_sft)


# Making a suitable df for plotting
t_1 = t_1.round().astype(int)
t_2 = t_2.round().astype(int)
t_3 = t_3.round().astype(int)

highest_t = np.max(pd.concat([t_1, t_2, t_3]))

df_1 = pd.DataFrame({'t 1': t_1, 'SFT 1': SFT_1})
df_1 = df_1.set_index('t 1')
df_1 = df_1.reindex(range(highest_t+1))
SFT_1 = df_1['SFT 1']

df_2 = pd.DataFrame({'t 2': t_2, 'SFT 2': SFT_2})
df_2 = df_2.set_index('t 2')
df_2 = df_2.reindex(range(highest_t+1))
SFT_2 = df_2['SFT 2']

df_3 = pd.DataFrame({'t 3': t_3, 'SFT 3': SFT_3})
df_3 = df_3.set_index('t 3')
df_3 = df_3.reindex(range(highest_t+1))
SFT_3 = df_3['SFT 3']

df = pd.DataFrame({'SFT 1': SFT_1, 'SFT 2': SFT_2, 'SFT 3': SFT_3}).iloc[:54]
df_t = pd.DataFrame({'longest t': range(54)})
longest_t = df_t['longest t']

# plt.scatter(df_3.index, SFT_2, s=4)
# plt.ylabel("SFT mN/m")
# plt.ylim(0, 50)
# plt.xlabel("time (s)")
# plt.title("Interfacial tension between Water & AR1000 (dyed with red nile)")
# plt.show()

# Results
# plt.errorbar(longest_t, df.mean(axis=1), yerr=df.std(axis=1), \
#              fmt='o-', capsize=3, markersize=4, markerfacecolor='r')
# plt.ylabel("IFT mN/m")
# plt.ylim(0, 50)
# plt.xlabel("time (s)")
# plt.title("Interfacial tension between Water & AR1000 (dyed with red nile)")
# plt.show()

fig, ax = plt.subplots()

ax.errorbar(longest_t, df.mean(axis=1), yerr=df.std(axis=1), \
            fmt='o-', capsize=3, markersize=4, markerfacecolor='r')
ax.set_ylabel("SFT mN/m")
ax.set_ylim(0, 50)
ax.set_xlabel("time (s)")
ax.set_title("Interfacial tension between Water & AR1000")

ax_inset = inset_axes(ax,
                      width="45%",
                      height="35%",
                      bbox_to_anchor=(-0.03, 0.1, 1, 1),
                      bbox_transform=ax.transAxes,
                      loc='lower right')
ax_inset.errorbar(longest_t,
                  df.mean(axis=1),
                  yerr=df.std(axis=1),
                  fmt='o-',
                  capsize=3,
                  markersize=3.5,
                  markerfacecolor='r',
                  elinewidth=1)
ax_inset.tick_params(labelsize=8)
plt.show()

def results():
    SFT_total = (len(t_4)*SFT_4.mean(axis=0) +
            len(t_5)*SFT_5.mean(axis=0) +
            len(t_8)*SFT_8.mean(axis=0) +\
            len(t_9)*SFT_9.mean(axis=0) +
            len(t_10)*SFT_10.mean(axis=0))/(len(t_4)+len(t_5)+len(t_8)+len(t_9)+len(t_10))

    var_total = (len(t_4)*(SFT_4.std(axis=0)**2 + (SFT_4.mean(axis=0) - SFT_total)**2) +
            len(t_5)*(SFT_5.std(axis=0)**2 + (SFT_5.mean(axis=0) - SFT_total)**2) +
            len(t_8)*(SFT_8.std(axis=0)**2 + (SFT_8.mean(axis=0) - SFT_total)**2) +
            len(t_9)*(SFT_8.std(axis=0)**2 + (SFT_9.mean(axis=0) - SFT_total)**2) +
            len(t_10)*(SFT_10.std(axis=0)**2 + (SFT_10.mean(axis=0) - SFT_total)**2))\
            / (len(t_4)+len(t_5)+len(t_8)+len(t_9)+len(t_10))

    std_total = np.sqrt(var_total)

    print(f"measurement 4:{SFT_4.mean(axis=0)} +- {SFT_4.std(axis=0)}")
    print(f"measurement 5:{SFT_5.mean(axis=0)} +- {SFT_5.std(axis=0)}")
    print(f"measurement 8:{SFT_8.mean(axis=0)} +- {SFT_8.std(axis=0)}")
    print(f"measurement 9:{SFT_9.mean(axis=0)} +- {SFT_9.std(axis=0)}")
    print(f"measurement 10:{SFT_10.mean(axis=0)} +- {SFT_10.std(axis=0)}")
    print(f"total: {SFT_total} +- {std_total}")


