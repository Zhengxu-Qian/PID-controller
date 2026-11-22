import math
import numpy as np
from pid_3D import PID


class Cont:
    def __init__(self, params, gains):
        self.m = params["m"]
        self.g = params["g"]
        self.L = params["L"]
        self.Ix = params["Ix"]
        self.Iy = params["Iy"]
        self.Iz = params["Iz"]
        self.c = params["c"]
        self.T_max = self.m * self.g / 2 # max thrust per motor
        self.tilt_limit = 0.5 # angle in radians

        self.pitch_pid = PID(*gains["pitch"])
        self.roll_pid = PID(*gains["roll"])
        self.yaw_pid = PID(*gains["yaw"])
        self.alt_pid = PID(*gains["alt"])
        self.pos_x_pid = PID(*gains["pos"])
        self.pos_y_pid = PID(*gains["pos"])

    def update(self, state, x_sp, y_sp, z_sp, yaw_sp, dt):
        x, y, z, roll, pitch, yaw, vx, vy, vz, p, q, r = state
        # --- x, y position loop ---
        a_x = self.pos_x_pid.update(x_sp, x, dt)
        a_y = self.pos_y_pid.update(y_sp, y, dt)
        roll_des = (a_x * math.sin(yaw) - a_y * math.cos(yaw)) / self.g
        pitch_des = (a_x * math.cos(yaw) + a_y * math.sin(yaw)) / self.g
        roll_des = np.clip(roll_des, -self.tilt_limit, self.tilt_limit)
        pitch_des = np.clip(pitch_des, -self.tilt_limit, self.tilt_limit)

        # --- roll, pitch, yaw loop ---
        tau_x = self.roll_pid.update(roll_des, roll, dt)
        tau_y = self.pitch_pid.update(pitch_des, pitch, dt)
        tau_z = self.yaw_pid.update(yaw_sp, yaw, dt)
        tau_z = np.clip(tau_z, -0.05, 0.05)

        # --- altitude loop ---
        F = (self.m * self.g + self.alt_pid.update(z_sp, z, dt)) / (math.cos(pitch) * math.cos(roll))

        # --- mixer + clamps ---
        T_front = F / 4 - tau_y / (2 * self.L) - tau_z / (4 * self.c)
        T_left = F / 4 + tau_x / (2 * self.L) + tau_z / (4 * self.c)
        T_back = F / 4 + tau_y / (2 * self.L) - tau_z / (4 * self.c)
        T_right = F / 4 - tau_x / (2 * self.L) + tau_z / (4 * self.c)

        T_front = np.clip(T_front, 0.0, self.T_max)
        T_left = np.clip(T_left, 0.0, self.T_max)
        T_back = np.clip(T_back, 0.0, self.T_max)
        T_right = np.clip(T_right, 0.0, self.T_max)

        return T_front, T_left, T_back, T_right
