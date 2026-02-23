"""
Groundwater Analysis Suite
==========================
Two tools in one Streamlit app:
  1. Theis Type Curve Fitting  (pump-test aquifer characterisation)
  2. 1-D Ditch Flow            (Dupuit-Forchheimer steady-state profile)

Run with:
    streamlit run groundwater_app.py
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.special import expi
import streamlit as st

# ── Page configuration ────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Groundwater Analysis Suite",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Matplotlib dark-theme constants ───────────────────────────────────────────
BG_DARK  = "#0b1928"
AX_DARK  = "#0f2236"
GRID_COL = "#1d3d5c"
TEXT_COL = "#cddde8"
BLUE     = "#5bbef5"
ACCENT   = "#f5a623"
RED_C    = "#e74c3c"
GREEN_C  = "#2ecc71"


def style_ax(fig, ax):
    """Apply consistent dark styling to a matplotlib figure/axis."""
    fig.patch.set_facecolor(BG_DARK)
    ax.set_facecolor(AX_DARK)
    ax.tick_params(colors=TEXT_COL, labelsize=9)
    ax.xaxis.label.set_color(TEXT_COL)
    ax.yaxis.label.set_color(TEXT_COL)
    ax.title.set_color(TEXT_COL)
    for spine in ax.spines.values():
        spine.set_edgecolor(GRID_COL)
    ax.grid(True, which="both", color=GRID_COL, linewidth=0.6, alpha=0.9)


# ══════════════════════════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════════════════════════
with st.sidebar:
    st.title("💧 Groundwater\nAnalysis Suite")
    st.caption("Interactive hydrogeology tools")
    st.markdown("---")
    tool = st.radio(
        "Select tool",
        ["🔵 Type Curve Fitting", "🟢 1-D Ditch Flow"],
        label_visibility="collapsed",
    )
    st.markdown("---")
    st.markdown(
        """
**About**

These tools implement classical groundwater equations:

- **Theis (1935)** — radial flow to a pumping well in a confined aquifer
- **Dupuit–Forchheimer** — steady 1-D unconfined flow between two ditches

*Licensed CC BY 4.0*
        """
    )


# ══════════════════════════════════════════════════════════════════════════════
# TOOL 1 — TYPE CURVE FITTING
# ══════════════════════════════════════════════════════════════════════════════
if tool == "🔵 Type Curve Fitting":

    st.header("Theis Type Curve & Pump-Test Fitting")
    st.markdown(
        "Adjust **Transmissivity T** and **Storage coefficient S** until the "
        "red data points overlay the Theis type curve."
    )
    st.latex(r"W(u) = -\mathrm{Ei}(-u), \qquad u = \frac{r^2 S}{4Tt}, \qquad s = \frac{Q}{4\pi T}\,W(u)")

    col_ctrl, col_plot = st.columns([1, 2.2], gap="large")

    # ── Controls ──────────────────────────────────────────────────────────────
    with col_ctrl:

        st.subheader("Known parameters")
        Q = st.number_input(
            "Discharge Q (m³/s)", value=0.0025, format="%.5f", step=0.0001
        )
        r = st.number_input(
            "Observation well distance r (m)",
            value=9.85, format="%.2f", step=0.5, min_value=0.01,
        )

        st.subheader("Fit parameters")
        T = st.number_input(
            "Transmissivity T (m²/s)",
            value=3.22e-3, format="%.5f", step=1e-4, min_value=1e-8,
            help="Shifting T moves the data cloud horizontally.",
        )
        S = st.number_input(
            "Storage coefficient S (−)",
            value=7.97e-3, format="%.5f", step=1e-4, min_value=1e-8,
            help="Shifting S moves the data cloud vertically.",
        )

        st.subheader("Pumping-test data")
        data_source = st.radio(
            "Data source", ["Default dataset", "Upload CSV"], horizontal=True
        )

        if data_source == "Upload CSV":
            uploaded = st.file_uploader(
                "CSV with columns: `Time (min)`, `Drawdown (m)`", type="csv"
            )
            if uploaded:
                df_raw = pd.read_csv(uploaded)
                t_m = df_raw.iloc[:, 0].to_numpy(dtype=float)
                s_m = df_raw.iloc[:, 1].to_numpy(dtype=float)
                st.success(f"Loaded {len(t_m)} data points.")
            else:
                st.info("Upload a CSV or switch to the default dataset.")
                t_m = np.array(
                    [1, 2, 3, 4, 5, 7, 9, 12, 18, 23, 33, 41, 56, 126, 636, 1896],
                    dtype=float,
                )
                s_m = np.array(
                    [0.01, 0.03, 0.05, 0.06, 0.07, 0.09, 0.12, 0.14,
                     0.16, 0.17, 0.18, 0.19, 0.20, 0.22, 0.30, 0.32]
                )
        else:
            t_m = np.array(
                [1, 2, 3, 4, 5, 7, 9, 12, 18, 23, 33, 41, 56, 126, 636, 1896],
                dtype=float,
            )
            s_m = np.array(
                [0.01, 0.03, 0.05, 0.06, 0.07, 0.09, 0.12, 0.14,
                 0.16, 0.17, 0.18, 0.19, 0.20, 0.22, 0.30, 0.32]
            )

        st.subheader("Fitted aquifer properties")
        m1, m2 = st.columns(2)
        m1.metric("T (m²/s)", f"{T:.3e}")
        m2.metric("S (−)", f"{S:.3e}")

    # ── Computation ───────────────────────────────────────────────────────────
    t_s   = t_m * 60
    inv_u = 4 * T * t_s / (S * r ** 2)
    W_obs = 4 * np.pi * s_m * T / Q

    inv_u_tc = np.logspace(0, 5, 400)
    W_tc = -expi(-1.0 / inv_u_tc)

    # ── Plot ──────────────────────────────────────────────────────────────────
    with col_plot:
        fig, ax = plt.subplots(figsize=(8, 5.5))
        style_ax(fig, ax)

        ax.loglog(inv_u_tc, W_tc, color=BLUE, linewidth=2.5,
                  label="Theis type curve", zorder=3)
        ax.loglog(inv_u, W_obs, "o", color=ACCENT, markersize=8,
                  markeredgewidth=0.8, markeredgecolor="#b07010",
                  label="Field data", zorder=4)

        ax.set_xlim(1, 1e5)
        ax.set_ylim(0.1, 10)
        ax.set_xlabel("1/u", fontsize=11)
        ax.set_ylabel("W(u)", fontsize=11)
        ax.set_title("Theis Type Curve vs. Field Data", fontsize=13, pad=10)
        ax.legend(facecolor=AX_DARK, edgecolor=GRID_COL,
                  labelcolor=TEXT_COL, fontsize=10)
        fig.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

        with st.expander("📋 View transformed data table"):
            df_table = pd.DataFrame({
                "t (min)": t_m,
                "s (m)": s_m,
                "t (s)": t_s,
                "1/u": np.round(inv_u, 2),
                "W(u)": np.round(W_obs, 5),
            })
            st.dataframe(df_table, use_container_width=True, hide_index=True)


# ══════════════════════════════════════════════════════════════════════════════
# TOOL 2 — 1-D DITCH FLOW
# ══════════════════════════════════════════════════════════════════════════════
else:

    st.header("1-D Steady Ditch Flow (Dupuit–Forchheimer)")
    st.markdown(
        "Steady-state water table in an unconfined aquifer between two ditches "
        "with optional recharge $R$:"
    )
    st.latex(r"h(x) = \sqrt{H_o^2 - \frac{H_o^2 - H_u^2}{L}\,x + \frac{R}{K}\,x\,(L-x)}")
    st.latex(r"q' = \frac{K}{2}\,\frac{H_o^2 - H_u^2}{L}")

    col_ctrl, col_plot = st.columns([1, 2.2], gap="large")

    # ── Controls ──────────────────────────────────────────────────────────────
    with col_ctrl:

        st.subheader("Boundary conditions")
        Ho = st.number_input(
            "H₀ — upstream head (m)", value=10.0, step=0.1, min_value=0.01
        )
        Hu = st.number_input(
            "Hᵤ — downstream head (m)", value=7.5, step=0.1, min_value=0.0
        )
        L = st.number_input(
            "L — domain length (m)", value=175.0, step=5.0, min_value=1.0
        )

        st.subheader("Aquifer properties")
        log_K = st.slider(
            "K — hydraulic conductivity (log₁₀ scale)",
            min_value=-6.0, max_value=-2.0, value=-3.7, step=0.05,
            format="%.2f",
            help="Drag to change K on a log scale. −4 = 1×10⁻⁴ m/s",
        )
        K = 10.0 ** log_K
        st.caption(f"K = {K:.2e} m/s")

        R_mmd = st.slider(
            "R — recharge (mm/day)",
            min_value=-500, max_value=2500, value=0, step=10,
        )
        R = R_mmd / 1000.0 / 365.25 / 86400.0  # m/s

        st.subheader("Computed results")
        q_prime = 0.5 * K * (Ho ** 2 - Hu ** 2) / L
        m1, m2 = st.columns(2)
        m1.metric("q' (m²/s)", f"{q_prime:.3e}",
                  help="Positive = flow from left to right")
        m2.metric("K (m/s)", f"{K:.2e}")

        # Water divide
        if R > 0:
            x_div = L / 2 + K * (Ho ** 2 - Hu ** 2) / (2 * R * L)
            if 0 < x_div < L:
                st.info(f"💡 Water divide at **x = {x_div:.1f} m**")

    # ── Computation ───────────────────────────────────────────────────────────
    x = np.linspace(0, L, 1000)
    under_sqrt = (
        Ho ** 2
        - (Ho ** 2 - Hu ** 2) / L * x
        + (R / K) * x * (L - x)
    )
    under_sqrt = np.clip(under_sqrt, 0, None)
    h = np.sqrt(under_sqrt)

    # ── Plot ──────────────────────────────────────────────────────────────────
    with col_plot:
        fig2, ax2 = plt.subplots(figsize=(8, 5.5))
        style_ax(fig2, ax2)

        ax2.fill_between(x, 0, h, color=BLUE, alpha=0.18, label="Saturated zone")
        ax2.plot(x, h, color=BLUE, linewidth=2.8, label="Water table h(x)", zorder=5)
        ax2.plot(0, Ho, "o", color=ACCENT, markersize=11, zorder=6,
                 label=f"H₀ = {Ho:.1f} m")
        ax2.plot(L, Hu, "s", color=RED_C, markersize=11, zorder=6,
                 label=f"Hᵤ = {Hu:.1f} m")

        # Recharge / ET arrows
        if abs(R_mmd) > 50:
            arrow_color = GREEN_C if R_mmd > 0 else RED_C
            for xi in np.linspace(0.07 * L, 0.93 * L, 7):
                hi = float(np.interp(xi, x, h))
                y_start = hi + (1.8 if R_mmd > 0 else -0.2)
                y_end   = hi + (0.3 if R_mmd > 0 else  0.9)
                ax2.annotate(
                    "",
                    xy=(xi, y_end),
                    xytext=(xi, y_start),
                    arrowprops=dict(
                        arrowstyle="-|>", color=arrow_color,
                        lw=1.4, mutation_scale=11,
                    ),
                )

        # Water divide marker
        if R > 0:
            x_div = L / 2 + K * (Ho ** 2 - Hu ** 2) / (2 * R * L)
            if 0 < x_div < L:
                h_div = float(np.interp(x_div, x, h))
                ax2.axvline(x_div, color=ACCENT, linestyle="--",
                            linewidth=1.2, alpha=0.65)
                ax2.annotate(
                    f"divide\nx={x_div:.0f} m",
                    xy=(x_div, h_div * 0.45),
                    color=ACCENT, fontsize=8, ha="center",
                    fontfamily="monospace",
                )

        ax2.set_xlim(0, L)
        ax2.set_ylim(0, 1.5 * Ho)
        ax2.set_xlabel("Distance x (m)", fontsize=11)
        ax2.set_ylabel("Head h (m)", fontsize=11)
        ax2.set_title("Water Table Profile Between Ditches", fontsize=13, pad=10)
        ax2.legend(facecolor=AX_DARK, edgecolor=GRID_COL,
                   labelcolor=TEXT_COL, fontsize=10, loc="upper right")
        fig2.tight_layout()
        st.pyplot(fig2, use_container_width=True)
        plt.close(fig2)

        with st.expander("📋 View profile data table"):
            x_s = np.linspace(0, L, 21)
            under = np.clip(
                Ho ** 2
                - (Ho ** 2 - Hu ** 2) / L * x_s
                + (R / K) * x_s * (L - x_s),
                0,
                None,
            )
            df2 = pd.DataFrame({
                "x (m)": np.round(x_s, 1),
                "h(x) (m)": np.round(np.sqrt(under), 3),
            })
            st.dataframe(df2, use_container_width=True, hide_index=True)
