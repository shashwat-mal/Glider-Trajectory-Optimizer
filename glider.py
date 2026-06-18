# glider.py — Physics model for the glider

# --- Aircraft Parameters ---
rho = 1.225       # Air density (kg/m³) at sea level
mass = 10.0       # Glider mass (kg)
wing_area = 1.2   # Wing area (m²)
cd0 = 0.02        # Zero-lift drag coefficient
K = 0.04          # Induced drag factor
G = 9.81          # Gravity (m/s²)

def drag_polar(cl):
    """Given a lift coefficient, return total drag coefficient."""
    return cd0 + K * cl**2

def lift_coefficient(v):
    """Given airspeed, return the lift coefficient needed to maintain level glide."""
    weight = mass * G
    cl = (2 * weight) / (rho * v**2 * wing_area)
    return cl

def glide_ratio(v):
    """Return L/D ratio at a given airspeed."""
    cl = lift_coefficient(v)
    cd = drag_polar(cl)
    return cl / cd

def sink_rate(v):
    """Return how fast the glider descends (m/s) at a given airspeed."""
    cl = lift_coefficient(v)
    cd = drag_polar(cl)
    return v * (cd / cl)