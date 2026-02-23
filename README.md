# 💧 Groundwater Analysis Suite

An interactive web app for classical groundwater analysis, built with Streamlit. Contains two tools for hydrogeology teaching and field data interpretation.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.0%2B-FF4B4B?logo=streamlit&logoColor=white)
![License](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey)

---

## Tools

### 🔵 Theis Type Curve Fitting
Manually fit pump-test field data to the Theis (1935) type curve to estimate aquifer transmissivity (T) and storage coefficient (S).

$$W(u) = -\text{Ei}(-u), \quad u = \frac{r^2 S}{4Tt}, \quad s = \frac{Q}{4\pi T} W(u)$$

- Enter known parameters: discharge **Q** and observation well distance **r**
- Adjust **T** and **S** until the field data overlays the type curve on the log-log plot
- Upload your own pump-test CSV or use the built-in default dataset
- View the transformed W(u) vs 1/u data table

### 🟢 1-D Ditch Flow (Dupuit–Forchheimer)
Simulate the steady-state water table profile between two parallel ditches in an unconfined aquifer, with optional recharge or evapotranspiration.

$$h(x) = \sqrt{H_o^2 - \frac{H_o^2 - H_u^2}{L} x + \frac{R}{K} x(L-x)}$$

- Set upstream/downstream heads, domain length, hydraulic conductivity, and recharge rate
- Automatically detects and labels the **water divide** location when recharge is present
- Visualises recharge (↓) and ET (↑) arrows on the profile plot
- View the h(x) profile data table

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/your-username/groundwater-analysis-suite.git
cd groundwater-analysis-suite
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the app

```bash
streamlit run groundwater_app.py
```

The app will open in your browser at `http://localhost:8501`.

---

## Requirements

```
streamlit
numpy
pandas
matplotlib
scipy
```

Or install directly:

```bash
pip install streamlit numpy pandas matplotlib scipy
```

---

## Project Structure

```
groundwater-analysis-suite/
│
├── groundwater_app.py      # Main Streamlit application
├── requirements.txt        # Python dependencies
├── README.md               # This file
└── user_data.csv           # (Optional) sample pump-test data for upload
```

---

## CSV Upload Format

For the Type Curve tool, your CSV should have two columns in this exact format:

| Time (min) | Drawdown (m) |
|------------|--------------|
| 1          | 0.01         |
| 2          | 0.03         |
| ...        | ...          |

---

## Theory & References

| Tool | Equation Source |
|------|----------------|
| Type Curve Fitting | Theis, C.V. (1935). *The relation between the lowering of the piezometric surface and the rate and duration of discharge of a well using ground-water storage.* Trans. AGU, 16, 519–524. |
| 1-D Ditch Flow | Fetter, C.W., Boving, T., Kreamer, D. (2017). *Contaminant Hydrogeology*, 3rd Ed. Waveland Press. |

---

## Deployment

To deploy on [Streamlit Community Cloud](https://streamlit.io/cloud):

1. Push this repository to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io) and connect your repo
3. Set the main file path to `groundwater_app.py`
4. Deploy — no additional configuration needed

---

## License

Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — use freely, but please acknowledge the original work.

Original Jupyter notebooks contributed by the [iGW-I project](https://prabhasyadav.github.io/iGW-I/).
