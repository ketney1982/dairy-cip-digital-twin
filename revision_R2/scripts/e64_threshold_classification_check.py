# Author: Ketney Otto
# Affiliation: "Lucian Blaga" University of Sibiu, Department of Agricultural
#              Science and Food Engineering, Dr. I. Ratiu Street, no. 7-9, 550012 Sibiu, Romania
# Contact: otto.ketney@ulbsibiu.ro | orcid.org/0000-0003-1638-1154

"""E64 - Classification of the 5,000 simulator scenarios at the cleaning floor (CS >= 95%):
Simulink output (dairy_cip_synthetic_dataset.csv) against the closed-form solution (src/cip_closed_form.py).
Expected: 3,086 vs 3,078 scenarios at or above the floor; 8 discordant, all within about 0.03 CS points of it."""
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from cip_closed_form import src, simulate_X, VARS  # noqa: E402

OUT = os.path.join(HERE, "..", "outputs")
df = pd.read_csv(src("dairy_cip_synthetic_dataset.csv"))
y = simulate_X(df[VARS].to_numpy())
a = df["cleaning_score"].to_numpy()
b = np.asarray(y["cleaning_score"])
fa, fb = a >= 95.0, b >= 95.0
d = np.where(fa != fb)[0]
pd.DataFrame(dict(row=d, cs_simulink=a[d], cs_closed_form=b[d], distance_to_floor_simulink=a[d] - 95.0)).to_csv(
    os.path.join(OUT, "E64_threshold_discordant_scenarios.csv"), index=False)
print(f"n={len(df)}; at/above floor: Simulink {fa.sum()}, closed form {fb.sum()}; discordant {len(d)}; "
      f"max distance {np.abs(a[d] - 95).max():.3f} / {np.abs(b[d] - 95).max():.3f}")
