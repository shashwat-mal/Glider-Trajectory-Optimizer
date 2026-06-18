# optimizer.py — Find the best glide strategy using scipy

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.integrate import solve_ivp
from glider import glide_ratio, sink_rate, lift_coefficient, drag_polar, rho, mass, wing_area, G

# --- 1. Find the best glide speed (maximizes L/D) ---
def find_best_glide_speed(v_min=5, v_max=40):
    """Returns the airspeed that maximizes the glide ratio (L/D)."""
    result = minimize_scalar(
        lambda v: -glide_ratio(v),   # negative because we minimize
        bounds=(v_min, v_max),
        method='bounded'
    )
    return result.x, glide_ratio(result.x)

# --- 2. Find the minimum sink speed (minimizes sink rate) ---
def find_min_sink_speed(v_min=5, v_max=40):
    """Returns the airspeed that minimizes the sink rate (best for thermalling)."""
    result = minimize_scalar(
        lambda v: sink_rate(v),
        bounds=(v_min, v_max),
        method='bounded'
    )
    return result.x, sink_rate(result.x)

# --- 3. Simulate glide trajectory from a starting altitude ---
def simulate_glide(start_altitude=1000, airspeed=None, thermal_zones=None):
    """
    Simulate the glider's 2D trajectory (range vs altitude).

    Parameters:
        start_altitude : float  — starting height in meters
        airspeed       : float  — constant airspeed (uses best glide if None)
        thermal_zones  : list of dicts with keys 'x_start', 'x_end', 'lift'
                         e.g. [{'x_start': 500, 'x_end': 800, 'lift': 1.5}]

    Returns:
        t, x, h — time array, horizontal distance array, altitude array
    """
    if airspeed is None:
        airspeed, _ = find_best_glide_speed()

    def equations(t, state):
        x, h = state
        if h <= 0:
            return [0, 0]

        vx = airspeed
        vs = sink_rate(airspeed)  # base sink rate

        # Apply thermal lift if inside a thermal zone
        net_vertical = -vs
        if thermal_zones:
            for zone in thermal_zones:
                if zone['x_start'] <= x <= zone['x_end']:
                    net_vertical += zone['lift']  # thermal adds upward velocity
                    break

        return [vx, net_vertical]

    def hit_ground(t, state):
        return state[1]  # altitude = 0 triggers stop
    hit_ground.terminal = True
    hit_ground.direction = -1

    sol = solve_ivp(
        equations,
        t_span=(0, 10000),
        y0=[0.0, float(start_altitude)],
        events=hit_ground,
        max_step=1.0,
        dense_output=True
    )

    return sol.t, sol.y[0], sol.y[1]

# --- 4. Optimize: which airspeed gives maximum range? ---
def optimize_for_max_range(start_altitude=1000, v_min=5, v_max=40):
    """Find the airspeed that gives the greatest horizontal range."""
    def neg_range(v):
        t, x, h = simulate_glide(start_altitude=start_altitude, airspeed=v)
        return -x[-1]  # negative because we minimize

    result = minimize_scalar(neg_range, bounds=(v_min, v_max), method='bounded')
    best_v = result.x
    t, x, h = simulate_glide(start_altitude=start_altitude, airspeed=best_v)
    return best_v, x[-1], t, x, h