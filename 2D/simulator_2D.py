from dynamics_2D import derivatives
from controller_2D import Cont

def simulation(params, gains, state, y_sp, z_sp, dt, steps_0, steps_1, t_log,
               y_log, z_log, theta_log, T1_log, T2_log):
    adj = Cont(params, gains)
    for k in range(steps_0, steps_1):

        adjustment = adj.update(state, y_sp, z_sp, dt)

        T1 = adjustment[0]
        T2 = adjustment[1]
        thrust = [T1, T2]

        state[0] = state[0] + derivatives(state, thrust, params)[0] * dt
        state[1] = state[1] + derivatives(state, thrust, params)[1] * dt
        state[2] = state[2] + derivatives(state, thrust, params)[2] * dt
        state[3] = state[3] + derivatives(state, thrust, params)[3] * dt
        state[4] = state[4] + derivatives(state, thrust, params)[4] * dt
        state[5] = state[5] + derivatives(state, thrust, params)[5] * dt

        t_log.append(k*dt)
        y_log.append(state[0])
        z_log.append(state[1])
        theta_log.append(state[2])
        T1_log.append(adjustment[0])
        T2_log.append(adjustment[1])
    return t_log, y_log, z_log, theta_log, T1_log, T2_log, state[0], state[1], state[2]