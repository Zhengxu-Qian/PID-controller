import numpy as np
from pid_1D import PID
from simulator_1D import simulation
from plotting_1D import plot_altitude, plot_thrust

params = {"m": 1.0, "g": -9.81}
dt = 0.01
steps = 1500 #steps * dt is the time in seconds
setpoint = 5.0 #target height

state = np.array([0.0, 0.0])     #[z, vz]
pid = PID(kp=4.0, ki=2, kd=3)

t_log, z_log, thrust_log = [], [], []

simulation = simulation(params, pid, state, setpoint, dt, steps, t_log, z_log, thrust_log)

print(state[0])

plot_altitude(t_log, z_log, setpoint)
plot_thrust(t_log, thrust_log)
