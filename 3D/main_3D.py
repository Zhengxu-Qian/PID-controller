import numpy as np
from simulator_3D import simulation
from plotting_3D import plot_position, plot_three_dimension, plot_thrust, plot_angle

params = {"m": 1.0, "g": 9.81, "L": 0.2, "Ix": 0.01, "Iy": 0.01, "Iz": 0.02, "c": 0.02}
state = np.array([0.0, 0.0, 0.0, 0.0, 0.0, 0.0, #[x, y, z, roll, pitch, yaw]
                  0.0, 0.0, 0.0, 0.0, 0.0, 0.0]) #[vx, vy, vz, p, q, r]
gains = {"pitch": [2.0, 0.1, 0.2],
         "roll": [2.0, 0.1, 0.2],
         "yaw": [0.1, 0.01, 0.06],
         "alt": [4.0, 0.5, 3.0],
         "pos": [2.0, 0.5, 2.5]}

t_log, x_log, y_log, z_log, roll_log, pitch_log, yaw_log, T_front_log, T_left_log, T_back_log, T_right_log = (
    [], [], [], [], [], [], [], [], [], [], [])

dt = 0.01

steps = np.array([0, 1500])
x_sp = 0
y_sp = 0
z_sp = 0
yaw_sp = 0
results_1 = simulation(params, gains, state,
               x_sp, y_sp, z_sp, yaw_sp, dt, steps[0], steps[1],
               t_log, x_log, y_log, z_log,
               roll_log, pitch_log, yaw_log,
               T_front_log, T_left_log, T_back_log, T_right_log)

# steps += 1000 #changes time interval to set new setpoint
# x_sp = 0
# y_sp = 0
# z_sp = 0
# yaw_sp = 0
# results_2 = simulation(params, gains, state,
#                x_sp, y_sp, z_sp, yaw_sp, dt, steps[0], steps[1],
#                t_log, x_log, y_log, z_log,
#                roll_log, pitch_log, yaw_log,
#                T_front_log, T_left_log, T_back_log, T_right_log)

print(state[0], state[1], state[2], state[3], state[4], state[5],
      state[6], state[7], state[8], state[9], state[10], state[11])

plot_position(t_log, x_log, y_log, z_log, x_sp, y_sp, z_sp)
plot_three_dimension(x_log, y_log, z_log, x_sp, y_sp, z_sp)
plot_angle(t_log, roll_log, pitch_log, yaw_log)
plot_thrust(t_log, T_front_log, T_left_log, T_back_log, T_right_log)