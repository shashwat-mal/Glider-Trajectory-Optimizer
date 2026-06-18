# main.py — Run everything

from optimizer import find_best_glide_speed, find_min_sink_speed, optimize_for_max_range
from visualize import plot_glide_ratio, plot_sink_rate, plot_trajectory

# ── Print results to terminal ──────────────────────────────
print("=" * 48)
print("        GLIDER TRAJECTORY OPTIMIZER")
print("=" * 48)

best_v, best_ld = find_best_glide_speed()
print(f"\n  Best glide speed    : {best_v:.2f} m/s")
print(f"  Best L/D ratio      : {best_ld:.2f}")

min_sink_v, min_sink = find_min_sink_speed()
print(f"\n  Min sink speed      : {min_sink_v:.2f} m/s")
print(f"  Min sink rate       : {min_sink:.3f} m/s")

opt_v, max_range, *_ = optimize_for_max_range(start_altitude=1000)
print(f"\n  Optimal airspeed    : {opt_v:.2f} m/s")
print(f"  Max range (1000 m)  : {max_range/1000:.2f} km")
print("\n" + "=" * 48)

# ── Show plots one at a time ───────────────────────────────
print("\nShowing Plots... ")
plot_glide_ratio()
plot_sink_rate()
plot_trajectory()

print("\nDone.")