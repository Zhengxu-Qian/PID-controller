import numpy as np
from simulator_3D import simulation
from plotting_3D import plot_position, plot_three_dimension, plot_thrust, plot_angle

params = {"m": 1.0, "g": 9.81, "L": 0.2, "Ix": 0.01, "Iy": 0.01, "Iz": 0.02, "c": 0.02}
state = np.array([0.0, 0.0, 0.0, 0.0, 0.0, 0.0, #[x, y, z, roll, pitch, yaw]
                  0.0, 0.0, 0.0, 0.0, 0.0, 0.0]) #[vx, vy, vz, p, q, r]

# gains = {"pitch": [2.0, 0.1, 0.2], #baseline
#          "roll": [2.0, 0.1, 0.2],
#          "yaw": [0.1, 0.03, 0.06],
#          "alt": [4.0, 1.0, 3.0],
#          "pos": [2.0, 1.0, 2.5]}

gains = {"pitch": [2.0, 0.2, 0.2], #gains after tuning
         "roll": [2.0, 0.2, 0.2],
         "yaw": [0.1, 0.03, 0.06],
         "alt": [4.0, 0.5, 6.0],
         "pos": [5.0, 0.5, 8.0]} #higher D value to adjust for wind

t_log, x_log, y_log, z_log, roll_log, pitch_log, yaw_log, T_front_log, T_left_log, T_back_log, T_right_log = (
    [], [], [], [], [], [], [], [], [], [], [])

dt = 0.01

# steps = np.array([0, 2500]) #small distances
# x_sp = 3
# y_sp = -2
# z_sp = 5
# initial overshoot: x - 32.65%, y - 36.47%, z - 10.62%
# current overshoot: x - 9.06%, y - 9.22%, z - 9.88%

steps = np.array([0, 2500]) #large distances
x_sp = 30
y_sp = -20
z_sp = 50
# initial overshoot: x - 18.00%, y - 17.79%, z - 50.13%
# current overshoot: x - 6.53%, y - 7.52%, z - 5.94%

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

if x_sp >= 0:
    x_overshoot = (max(x_log) - x_sp) / x_sp * 100
else:
    x_overshoot = (min(x_log) - x_sp) / x_sp * 100

if y_sp >= 0:
    y_overshoot = (max(y_log) - y_sp) / y_sp * 100
else:
    y_overshoot = (min(y_log) - y_sp) / y_sp * 100

if z_sp >= 0:
    z_overshoot = (max(z_log) - z_sp) / z_sp * 100
else:
    z_overshoot = (min(z_log) - z_sp) / z_sp * 100


print(x_overshoot, y_overshoot, z_overshoot)

plot_position(t_log, x_log, y_log, z_log, x_sp, y_sp, z_sp)
# plot_three_dimension(x_log, y_log, z_log, x_sp, y_sp, z_sp)
plot_angle(t_log, roll_log, pitch_log, yaw_log)
# plot_thrust(t_log, T_front_log, T_left_log, T_back_log, T_right_log)
