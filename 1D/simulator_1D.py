import numpy as np
from dynamics_1D import derivatives

def simulation(params, pid, state,
               setpoint, dt, steps,
               t_log, z_log, thrust_log):
    for k in range(steps):
        adjustment = pid.update(setpoint, state[0], dt)
        thrust = (params["m"] * params["g"]) + adjustment

        state[0] = state[0] + (derivatives(state, np.array([thrust]), params)[0] * dt)
        state[1] = state[1] + (derivatives(state, np.array([thrust]), params)[1] * dt)

        t_log.append(k*dt)
        z_log.append(state[0])
        thrust_log.append(adjustment)
    return t_log, z_log, thrust_log, state[0]