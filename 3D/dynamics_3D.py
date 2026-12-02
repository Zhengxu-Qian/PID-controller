import numpy as np
import math

def derivatives(state, inputs, params):
    x, y, z, roll, pitch, yaw, vx, vy, vz, p, q, r = state
    T_front, T_left, T_back, T_right = inputs
    m, g, L, Ix, Iy, Iz, c = (params["m"], params["g"], params["L"], params["Ix"],
                              params["Iy"], params["Iz"], params["c"])
    F = T_front + T_left + T_back + T_right
    tau_x = L * (T_left - T_right) #roll torque
    tau_y = L * (T_back - T_front) #pitch torque
    tau_z = c * (T_left + T_right - T_front - T_back) #yaw torque
    dx_dt = vx
    dy_dt = vy
    dz_dt = vz
    droll_dt = p
    dpitch_dt = q
    dyaw_dt = r
    dvx_dt = F / m * (math.cos(yaw) * math.sin(pitch) * math.cos(roll) + math.sin(yaw) * math.sin(roll))
    dvy_dt = F / m * (math.sin(yaw) * math.sin(pitch) * math.cos(roll) - math.cos(yaw) * math.sin(roll))
    dvz_dt = F / m * math.cos(roll) * math.cos(pitch) - g
    dp_dt = tau_x / Ix
    dq_dt = tau_y / Iy
    dr_dt = tau_z / Iz

    # --- additional forces in the environment ---
    # dvx_dt += 1
    # dvy_dt += -1
    # dvz_dt += 1
    # dp_dt += 1
    # dq_dt += 1
    # dr_dt += 1


    return np.array([dx_dt, dy_dt, dz_dt,
                     droll_dt, dpitch_dt, dyaw_dt,
                     dvx_dt, dvy_dt, dvz_dt,
                     dp_dt, dq_dt, dr_dt])

# if __name__ == "__main__":
#     params = {"m": 1.0, "g": 9.81, "L": 0.2, "Ix": 0.01, "Iy": 0.01, "Iz": 0.02, "c": 0.02}
#     state = np.array([0.0, 0.0, 0.0, 0.0, 0.0, 0.0,
#                       0.0, 0.0, 0.0, 0.0, 0.0, 0.0])
#
#     print(derivatives(state, ([2.4525, 2.4525, 2.4525, 2.4525]), params))
#
#     print(derivatives(state, ([0, 0, 0, 0]), params))
#
#     print(derivatives(state, ([2.4525, 2.4625, 2.4525, 2.4425]), params))
#
#     print(derivatives(state, ([2.4425, 2.4625, 2.4625, 2.4425]), params))
#
#     print(derivatives(state, ([2.4425, 2.4625, 2.4425, 2.4625]), params))
#
#     print(derivatives(([0.0, 0.0, 0.0, 0.0, 0.1, 0.0,
#                         0.0, 0.0, 0.0, 0.0, 0.0, 0.0]), ([2.4525, 2.4525, 2.4525, 2.4525]), params))
#
#     print(derivatives(([0.0, 0.0, 0.0, 0.1, 0.0, 0.0,
#                         0.0, 0.0, 0.0, 0.0, 0.0, 0.0]), ([2.4525, 2.4525, 2.4525, 2.4525]), params))
#
#     print(derivatives(([0.0, 0.0, 0.0, 0.0, 0.0, 0.1,
#                         0.0, 0.0, 0.0, 0.0, 0.0, 0.0]), ([2.4525, 2.4525, 2.4525, 2.4525]), params))
