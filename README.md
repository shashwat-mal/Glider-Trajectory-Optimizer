# ✈️ Glider UAV Optimizer

A Python-based physics simulation and numerical optimization tool for high-efficiency Unmanned Aerial Vehicle (UAV) gliders. This project models glider aerodynamics and employs numerical optimization algorithms to solve for key flight performance metrics, simulate 2D trajectories, and evaluate the impact of thermal lift zones.

The application features custom, publication-grade dark-themed visualizations tailored to match developer environments.

---

## 🚀 Features

- **Aerodynamic Physics Modeling:** Implements lift coefficient equations, drag polar calculations ($C_D = C_{D0} + K \cdot C_L^2$), glide ratio ($L/D$), and vertical sink rate calculations.
- **Numerical Performance Optimization:** Uses `scipy.optimize` bounded scalar minimization to find:
  - **Best Glide Speed:** Airspeed maximizing the lift-to-drag ($L/D$) ratio for ultimate range.
  - **Minimum Sink Speed:** Airspeed minimizing descent rate, ideal for maintaining altitude or thermalling.
  - **Maximum Range Velocity:** Airspeed optimized dynamically across integrated trajectories.
- **Dynamic Trajectory Simulation:** Solves 2D equations of motion (range vs. altitude) via Runge-Kutta numerical integration (`scipy.integrate.solve_ivp`) with ground-strike event termination.
- **Atmospheric Thermal Lift Zones:** Supports injecting spatial thermal updrafts into the simulation to evaluate how localized lift boosts horizontal cross-country range.
- **Sleek Visualizations:** Built-in dark-themed `matplotlib` plots for glide ratio curves, sink rate polars, and multi-scenario flight paths.

---

## 📂 Project Structure

```bash
├── glider.py        # Aerodynamic constants, drag polar equations, and physics primitives
├── optimizer.py     # SciPy optimization routines and IVP trajectory simulation equations
├── visualize.py     # Matplotlib configuration and plotting logic (custom dark theme)
└── main.py          # Application entry-point executing optimization and invoking plots
```

---

## 🔧 Aircraft & Physics Parameters

The glider behavior is defined by standard aerodynamic constants in `glider.py`:

| Parameter | Symbol | Default Value | Description |
| :--- | :---: | :---: | :--- |
| **Air Density** | $\rho$ | $1.225 \text{ kg/m}^3$ | Sea-level ISA air density |
| **Glider Mass** | $m$ | $10.0 \text{ kg}$ | Total aircraft takeoff weight |
| **Wing Area** | $S$ | $1.2 \text{ m}^2$ | Reference wing surface area |
| **Zero-Lift Drag** | $C_{D0}$ | $0.02$ | Parasitic drag coefficient |
| **Induced Drag Factor** | $K$ | $0.04$ | Wing lift-induced drag coefficient |
| **Gravity** | $G$ | $9.81 \text{ m/s}^2$ | Acceleration due to gravity |

---

## 💻 Installation & Setup

1. **Clone the Repository:**
   ```bash
   git clone https://github.com/your-username/glider-uav-optimizer.git
   cd glider-uav-optimizer
   ```

2. **Install Required Packages:**
   Ensure you have Python 3.8+ installed. Install the necessary numerical and visualization dependencies:
   ```bash
   pip install -r requirements.txt
   ```

---

## 📊 Usage

To run the full suite of optimization routines and see the graphical plots, simply execute the main script:

```bash
python main.py
```

### 🖨️ Sample Terminal Output

When run, the program solves the aerodynamic bounds and logs the operational limits directly to your shell:

```text
================================================
        GLIDER TRAJECTORY OPTIMIZER
================================================

  Best glide speed    : 15.36 m/s
  Best L/D ratio      : 25.00

  Min sink speed      : 11.67 m/s
  Min sink rate       : 0.533 m/s

  Optimal airspeed    : 15.36 m/s
  Max range (1000 m)  : 25.00 km

================================================

Showing Plots...
Done.
```

### 📈 Generated Visualizations

The script sequentially renders three premium dark-themed plots:
1. **Glide Ratio vs Airspeed:** Highlights the maximum aerodynamic efficiency point ($L/D$ peak).
2. **Sink Rate vs Airspeed:** Displays the classic power polar, pinpointing the minimum sink rate speed vs. the best glide speed.
3. **Glide Trajectory (Altitude vs Range):** Overlays three simulation scenarios from a 1,000-meter release:
   - Constant flight at an unoptimized slow airspeed ($8\text{ m/s}$).
   - Constant flight at the optimal airspeed ($15.36\text{ m/s}$).
   - Optimal airspeed routing through localized **thermal lift columns** (e.g., $+2.5\text{ m/s}$ and $+3.0\text{ m/s}$ updrafts), showing dramatic range extension.

---

## 🛡️ License

This project is open-source and available under the [MIT License](LICENSE).
