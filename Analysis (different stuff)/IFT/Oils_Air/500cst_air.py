import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.axes_grid1.inset_locator import inset_axes


def get_raw_df(version):
    file_name = f"Silicon Oil_500cst - {version}.xlsx"
    file_path = Path(r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\2026_04_13\Oil_air")\
        / file_name

    df = pd.read_excel(file_path, sheet_name=2, header=2)

    df["Timestamp"] = pd.to_datetime(df["Timestamp"])
    df["seconds"] = (df["Timestamp"] -
                     df["Timestamp"].iloc[0]).dt.total_seconds()

    return df["seconds"], df["SFT [mN/m]"]

t_1, SFT_1 = get_raw_df(1)
t_2, SFT_2 = get_raw_df(2)
t_3, SFT_3 = get_raw_df(3)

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

df = pd.DataFrame({'SFT 1': SFT_1, 'SFT 2': SFT_2, 'SFT 3': SFT_3})
df_t = pd.DataFrame({'longest t': range(highest_t+1)})
longest_t = df_t['longest t']

# Results
plt.errorbar(longest_t, df.mean(axis=1), yerr=df.std(axis=1), \
             fmt='o-', capsize=3, markersize=4, markerfacecolor='r')
plt.ylabel("SFT mN/m")
plt.ylim(0, 50)
plt.xlabel("time (s)")
plt.title("Interfacial tension between Sigma 500cst & Air")
plt.show()

SFT_total = (len(t_1)*SFT_1.mean(axis=0) +
        len(t_2)*SFT_2.mean(axis=0) +
        len(t_3)*SFT_3.mean(axis=0))/(len(t_1)+len(t_2)+len(t_3))

var_total = (len(t_1)*(SFT_1.std(axis=0)**2 + (SFT_1.mean(axis=0) - SFT_total)**2) +
        len(t_2)*(SFT_2.std(axis=0)**2 + (SFT_2.mean(axis=0) - SFT_total)**2) +
        len(t_3)*(SFT_3.std(axis=0)**2 + (SFT_3.mean(axis=0) - SFT_total)**2)) \
        / (len(t_1)+len(t_2)+len(t_3))

std_total = np.sqrt(var_total)

print(f"measurement 1:{SFT_1.mean(axis=0)} +- {SFT_1.std(axis=0)}")
print(f"measurement 2:{SFT_2.mean(axis=0)} +- {SFT_2.std(axis=0)}")
print(f"measurement 3:{SFT_3.mean(axis=0)} +- {SFT_3.std(axis=0)}")
print(f"total: {SFT_total} +- {std_total}")
