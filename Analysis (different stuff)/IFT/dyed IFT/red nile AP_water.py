import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.axes_grid1.inset_locator import inset_axes


def get_raw_df(version):
    file_name = f"Silicon Fluid Wacker_AP1000 - rednile oil_water - {version}.xlsx"
    file_path = Path(r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\dyed IFT")\
        / file_name

    df = pd.read_excel(file_path, sheet_name=2, header=2)

    df["Timestamp"] = pd.to_datetime(df["Timestamp"])
    df["seconds"] = (df["Timestamp"] -
                     df["Timestamp"].iloc[0]).dt.total_seconds()

    return df["seconds"], df["SFT [mN/m]"]

t_2, SFT_2 = get_raw_df(2)
t_4, SFT_4 = get_raw_df(4)
t_5, SFT_5 = get_raw_df(5)


s_2 = list(SFT_2)
s_4 = list(SFT_4)
s_5 = list(SFT_5)
all_l = s_2 + s_4 + s_5
mean_sft = np.mean(np.array(all_l))
std_sft = np.std(np.array(all_l))
print('red nile AP:')
print(mean_sft)
print(std_sft)


# Making a suitable df for plotting
t_2 = t_2.round().astype(int)
t_4 = t_4.round().astype(int)
t_5 = t_5.round().astype(int)

highest_t = np.max(pd.concat([t_2, t_4, t_5]))

df_2 = pd.DataFrame({'t 2': t_2, 'SFT 2': SFT_2})
df_2 = df_2.set_index('t 2')
df_2 = df_2.reindex(range(highest_t+1))
SFT_2 = df_2['SFT 2']

df_4 = pd.DataFrame({'t 4': t_4, 'SFT 4': SFT_4})
df_4 = df_4.set_index('t 4')
df_4 = df_4.reindex(range(highest_t+1))
SFT_4 = df_4['SFT 4']

df_5 = pd.DataFrame({'t 5': t_5, 'SFT 5': SFT_5})
df_5 = df_5.set_index('t 5')
df_5 = df_5.reindex(range(highest_t+1))
SFT_5 = df_5['SFT 5']

df = pd.DataFrame({'SFT 2': SFT_2, 'SFT 4': SFT_4, 'SFT 5': SFT_5}).iloc[:54]
df_t = pd.DataFrame({'longest t': range(54)})
longest_t = df_t['longest t']

# plt.scatter(df_5.index, SFT_5, s=4)
# plt.ylabel("SFT mN/m")
# plt.ylim(0, 50)
# plt.xlabel("time (s)")
# plt.title("Interfacial tension between Water & AP1000 (dyed with red nile)")
# plt.show()

# Results
# plt.errorbar(longest_t, df.mean(axis=1), yerr=df.std(axis=1), \
#              fmt='o-', capsize=3, markersize=4, markerfacecolor='r')
# plt.ylabel("IFT mN/m")
# plt.ylim(0, 50)
# plt.xlabel("time (s)")
# plt.title("Interfacial tension between Water & AP1000 (dyed with red nile)")
# plt.show()

fig, ax = plt.subplots()

ax.errorbar(longest_t, df.mean(axis=1), yerr=df.std(axis=1), \
            fmt='o-', capsize=3, markersize=4, markerfacecolor='r')
ax.set_ylabel("SFT mN/m")
ax.set_ylim(0, 50)
ax.set_xlabel("time (s)")
ax.set_title("Interfacial tension between Water & AP1000")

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


