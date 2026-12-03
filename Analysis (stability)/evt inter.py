import pandas as pd
from pathlib import Path

files = [
    "end values 50 cst.csv", "end values 500 cst.csv",
    "end values 750 cst.csv", "end values 1000 cst.csv", "end values AP.csv",
    "end values AR.csv"
]

rows = []

for file in files:
    df = pd.read_csv(file)

    # kortere naam
    olie_naam = Path(file).stem.replace("end values ", "")

    row = dict(zip(df["percentage"], df["end inter ratio"]))
    row["Olie"] = olie_naam

    rows.append(row)

result = pd.DataFrame(rows).set_index("Olie")
result = result[sorted(result.columns)]

# % achter kolomnamen
result.columns = [f"{col}%" for col in result.columns]

styled = (result.style.format("{:.2f}").background_gradient(cmap="viridis",
                                                            vmin=0,
                                                            vmax=1))

styled.to_excel("evt inter.xlsx", engine="openpyxl")
