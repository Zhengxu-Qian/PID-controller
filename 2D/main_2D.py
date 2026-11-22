import numpy as np
from simulator_2D import simulation
from plotting_2D import plot_setpoint, plot_T, plot_angle

params = {"m": 1.0, "g": 9.81, "L": 0.2, "I": 0.01}
state = np.array([0.0, 0.0, 0.0, 0.0, 0.0, 0.0]) # [y, z, theta, vy, vz, w]
gains = {"att": [2.0, 0.0, 0.2],
         "alt": [4.0, 1.0, 3.0],
         "pos": [2.0, 0.5, 2.5]}

t_log, y_log, z_log, theta_log, T1_log, T2_log, = [], [], [], [], [], []

dt = 0.01

#_sp variables short for setpoint.

steps = np.array([0, 1000])
y_sp = 0
z_sp = 0
results_1 = simulation(params, gains, state, y_sp, z_sp, dt, steps[0], steps[1],
                       t_log, y_log, z_log, theta_log, T1_log, T2_log)

# steps += 1000 #changes time interval to set new setpoint
# y_sp = -2
# z_sp = 3
# results_2 = simulation(params, gains, state, y_sp, z_sp, dt, steps[0], steps[1],
#                        t_log, y_log, z_log, theta_log, T1_log, T2_log)

print(state[0], state[1], state[2])

plot_setpoint(t_log,y_log, y_sp, "y position", "y [m]")
plot_setpoint(t_log,z_log, z_sp, "altitude", "z [m]")
plot_T(t_log, T1_log, "T1")
plot_T(t_log, T2_log, "T2")
plot_angle(t_log, theta_log)
