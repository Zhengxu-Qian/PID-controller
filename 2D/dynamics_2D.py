import numpy as np
import math

def derivatives(state, inputs, params):
    y, z, theta, vy, vz, w = state
    T1, T2 = inputs
    m, g, L, I = params["m"], params["g"], params["L"], params["I"]
    F = T1 + T2
    tau = (T2 - T1) * L
    dy_dt = vy
    dz_dt = vz
    dtheta_dt = w
    dvy_dt = -F * math.sin(theta)/m
    dvz_dt = F * math.cos(theta)/m - g
    dw_dt = tau / I
    return np.array([dy_dt, dz_dt, dtheta_dt, dvy_dt, dvz_dt, dw_dt])

#
# if __name__ == "__main__":
#     params = {"m": 1.0, "g": -9.81, "L": 0.2, "I": 0.01}
#
#     print(derivatives(np.zeros(6), np.array([4.905, 4.905]), params))
#
#     print(derivatives(np.zeros(6), np.zeros(2), params))
#
#     print(derivatives(np.zeros(6), np.array([4.9, 4.91]), params))
#
#     print(derivatives(np.array([0.0, 0.0, 0.1, 0.0, 0.0, 0.0]), np.array([4.905, 4.905]), params))
#
#     print(derivatives(np.zeros(6), np.array([4.91, 4.9]), params))

