import numpy as np
import pickle   # <-- não esqueça disso

def extract_features(touch, accel):
    if len(touch) < 2:
        return np.zeros(15)

    x = np.array([p[0] for p in touch])
    y = np.array([p[1] for p in touch])
    t = np.array([p[2] for p in touch], dtype=float)

    # TOUCHSCREEN
    duration = t[-1] - t[0]
    linear_dist = np.sqrt((x[-1] - x[0])**2 + (y[-1] - y[0])**2)
    path_length = np.sum(np.sqrt(np.diff(x)**2 + np.diff(y)**2))
    angle = np.arctan2((y[-1] - y[0]), (x[-1] - x[0]))
    avg_speed = path_length / duration if duration > 0 else 0
    efficiency = path_length / linear_dist if linear_dist > 0 else 0

    # ACCELERÔMETRO
    if len(accel) > 0:
        ax = np.array([a[0] for a in accel])
        ay = np.array([a[1] for a in accel])
        az = np.array([a[2] for a in accel])

        ax_mean, ay_mean, az_mean = ax.mean(), ay.mean(), az.mean()
        ax_std, ay_std, az_std = ax.std(), ay.std(), az.std()
        ax_rms = np.sqrt(np.mean(ax**2))
        ay_rms = np.sqrt(np.mean(ay**2))
        az_rms = np.sqrt(np.mean(az**2))
    else:
        ax_mean = ay_mean = az_mean = 0
        ax_std = ay_std = az_std = 0
        ax_rms = ay_rms = az_rms = 0

    return np.array([
        duration,
        linear_dist,
        path_length,
        angle,
        avg_speed,
        efficiency,
        ax_mean, ay_mean, az_mean,
        ax_std, ay_std, az_std,
        ax_rms, ay_rms, az_rms
    ])

# -------------------------
# PREDICTOR REAL
# -------------------------

with open("modelo.pkl", "rb") as f:
    modelo_treinado = pickle.load(f)

def predict_from_sensors(touch, accel):
    features = extract_features(touch, accel)
    pred = modelo_treinado.predict([features])[0]
    return "humano" if pred == 0 else "bot"