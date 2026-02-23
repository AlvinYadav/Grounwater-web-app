# 💧 Groundwater Analysis Suite

An interactive web app for classical groundwater analysis, built with Streamlit.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.0%2B-FF4B4B?logo=streamlit&logoColor=white)
![License](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey)

---

## Tools

### 🔵 Theis Type Curve Fitting
Fit pump-test field data to the Theis (1935) type curve to estimate aquifer transmissivity (T) and storage coefficient (S). Adjust T and S until the field data overlays the type curve on the log-log plot. Upload your own pump-test CSV or use the built-in default dataset.

### 🟢 1-D Ditch Flow (Dupuit–Forchheimer)
Simulate the steady-state water table between two parallel ditches in an unconfined aquifer with optional recharge. Automatically detects and labels the water divide when recharge is present.

---

## CSV Upload Format

For the Type Curve tool, your CSV should have two columns:

| Time (min) | Drawdown (m) |
|------------|--------------|
| 1          | 0.01         |
| 2          | 0.03         |

---

## References

- Theis, C.V. (1935). *The relation between the lowering of the piezometric surface and the rate and duration of discharge of a well.* Trans. AGU, 16, 519–524.
- Fetter, C.W., Boving, T., Kreamer, D. (2017). *Contaminant Hydrogeology*, 3rd Ed. Waveland Press.

---

*Licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original notebooks from the [iGW-I project](https://prabhasyadav.github.io/iGW-I/).*
