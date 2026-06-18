# visualize.py — All plots, each in its own window

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from glider import glide_ratio, sink_rate
from optimizer import (
    find_best_glide_speed,
    find_min_sink_speed,
    simulate_glide,
    optimize_for_max_range
)

SPEEDS = np.linspace(5, 40, 300)

# ─────────────────────────────────────────────
# Plot 1 — Glide Ratio vs Airspeed
# ─────────────────────────────────────────────
def plot_glide_ratio():
    best_v, best_ld = find_best_glide_speed()
    ratios = [glide_ratio(v) for v in SPEEDS]

    fig, ax = plt.subplots(figsize=(8, 5))
    fig.patch.set_facecolor('#0d1117')
    ax.set_facecolor('#0d1117')

    ax.plot(SPEEDS, ratios, color='#58a6ff', linewidth=2, label='L/D Ratio')
    ax.axvline(best_v, color='#f78166', linestyle='--', linewidth=1.5,
               label=f'Best glide speed: {best_v:.1f} m/s  (L/D = {best_ld:.1f})')
    ax.scatter([best_v], [best_ld], color='#f78166', s=60, zorder=5)

    ax.set_title('Glide Ratio vs Airspeed', color='white', fontsize=14, pad=12)
    ax.set_xlabel('Airspeed (m/s)', color='#8b949e')
    ax.set_ylabel('L/D Ratio', color='#8b949e')
    ax.tick_params(colors='#8b949e')
    for spine in ax.spines.values():
        spine.set_edgecolor('#30363d')
    ax.legend(facecolor='#161b22', edgecolor='#30363d', labelcolor='white')
    ax.grid(True, color='#21262d', linestyle='--', linewidth=0.6)
    plt.tight_layout()
    plt.show()

# ─────────────────────────────────────────────
# Plot 2 — Sink Rate vs Airspeed
# ─────────────────────────────────────────────
def plot_sink_rate():
    min_sink_v, min_sink = find_min_sink_speed()
    best_v, _ = find_best_glide_speed()
    sinks = [sink_rate(v) for v in SPEEDS]

    fig, ax = plt.subplots(figsize=(8, 5))
    fig.patch.set_facecolor('#0d1117')
    ax.set_facecolor('#0d1117')

    ax.plot(SPEEDS, sinks, color='#d2a8ff', linewidth=2, label='Sink Rate')
    ax.axvline(min_sink_v, color='#56d364', linestyle='--', linewidth=1.5,
               label=f'Min sink speed: {min_sink_v:.1f} m/s  ({min_sink:.2f} m/s)')
    ax.axvline(best_v, color='#f78166', linestyle=':', linewidth=1.5,
               label=f'Best glide speed: {best_v:.1f} m/s')
    ax.scatter([min_sink_v], [min_sink], color='#56d364', s=60, zorder=5)

    ax.set_title('Sink Rate vs Airspeed', color='white', fontsize=14, pad=12)
    ax.set_xlabel('Airspeed (m/s)', color='#8b949e')
    ax.set_ylabel('Sink Rate (m/s)', color='#8b949e')
    ax.tick_params(colors='#8b949e')
    for spine in ax.spines.values():
        spine.set_edgecolor('#30363d')
    ax.legend(facecolor='#161b22', edgecolor='#30363d', labelcolor='white')
    ax.grid(True, color='#21262d', linestyle='--', linewidth=0.6)
    plt.tight_layout()
    plt.show()

# ─────────────────────────────────────────────
# Plot 3 — Glide Trajectory (with thermals)
# ─────────────────────────────────────────────
def plot_trajectory():
    START_ALT = 1000  # meters

    # Define thermal zones
    thermals = [
        {'x_start': 2000, 'x_end': 2400, 'lift': 2.5},
        {'x_start': 5000, 'x_end': 5600, 'lift': 3.0},
    ]

    best_v, max_range, t_opt, x_opt, h_opt = optimize_for_max_range(START_ALT)
    _, x_thermal, h_thermal = simulate_glide(START_ALT, airspeed=best_v, thermal_zones=thermals)
    _, x_slow, h_slow = simulate_glide(START_ALT, airspeed=8)

    fig, ax = plt.subplots(figsize=(11, 5))
    fig.patch.set_facecolor('#0d1117')
    ax.set_facecolor('#0d1117')

    # Draw thermal zones
    for zone in thermals:
        ax.axvspan(zone['x_start'], zone['x_end'], alpha=0.12,
                   color='#56d364', label='_nolegend_')
        ax.text((zone['x_start'] + zone['x_end']) / 2, START_ALT * 0.92,
                f"↑ {zone['lift']} m/s", color='#56d364', ha='center', fontsize=8)

    # Trajectories
    ax.plot(x_opt / 1000, h_opt, color='#58a6ff', linewidth=2,
            label=f'Best glide ({best_v:.1f} m/s) — {max_range/1000:.1f} km')
    ax.plot(x_thermal / 1000, h_thermal, color='#56d364', linewidth=2,
            linestyle='--', label=f'Best glide + thermals — {x_thermal[-1]/1000:.1f} km')
    ax.plot(x_slow / 1000, h_slow, color='#f78166', linewidth=1.5,
            linestyle=':', label=f'Slow speed (8 m/s) — {x_slow[-1]/1000:.1f} km')

    ax.set_title('Glide Trajectory — Altitude vs Range', color='white', fontsize=14, pad=12)
    ax.set_xlabel('Horizontal Distance (km)', color='#8b949e')
    ax.set_ylabel('Altitude (m)', color='#8b949e')
    ax.tick_params(colors='#8b949e')
    for spine in ax.spines.values():
        spine.set_edgecolor('#30363d')
    ax.legend(facecolor='#161b22', edgecolor='#30363d', labelcolor='white')
    ax.grid(True, color='#21262d', linestyle='--', linewidth=0.6)
    ax.set_ylim(bottom=0)
    plt.tight_layout()
    plt.show()
