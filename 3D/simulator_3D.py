from dynamics_3D import derivatives
from controller_3D import Cont
import numpy as np

def simulation(params, gains, state,
               x_sp, y_sp, z_sp, yaw_sp, dt, steps_0, steps_1,
               t_log, x_log, y_log, z_log,
               roll_log, pitch_log, yaw_log,
               T_front_log, T_left_log, T_back_log, T_right_log):
    adj = Cont(params, gains)
    for k in range(steps_0, steps_1):

        thrust = adj.update(state, x_sp, y_sp, z_sp, yaw_sp, dt)
        slopes = derivatives(state, thrust, params)
        state += slopes * dt

        t_log.append(k*dt)
        x_log.append(state[0])
        y_log.append(state[1])
        z_log.append(state[2])
        roll_log.append(state[3])
        pitch_log.append(state[4])
        yaw_log.append(state[5])
        T_front_log.append(thrust[0])
        T_left_log.append(thrust[1])
        T_back_log.append(thrust[2])
        T_right_log.append(thrust[3])

    return (t_log, x_log, y_log, z_log,
            roll_log, pitch_log, yaw_log,
            T_front_log, T_left_log, T_back_log, T_right_log,
            state[0], state[1], state[2])