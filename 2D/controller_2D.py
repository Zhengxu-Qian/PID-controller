import math
import numpy as np
from pid_2D import PID


class Cont:
    def __init__(self, params, gains):
        self.m = params["m"]
        self.g = params["g"]
        self.L = params["L"]
        self.T_max = self.m * self.g # max thrust per motor
        self.tilt_limit = 0.5 #angle in radians

        self.att_pid = PID(*gains["att"])
        self.alt_pid = PID(*gains["alt"])
        self.pos_pid = PID(*gains["pos"])

    def update(self, state, y_sp, z_sp, dt):
        y, z, theta, vy, vz, w = state
        a_y = self.pos_pid.update(y_sp, y, dt) #pid for position
        theta_des = -a_y/self.g
        theta_des = np.clip(theta_des, -self.tilt_limit, self.tilt_limit)
        tau = self.att_pid.update(theta_des, theta, dt) #pid for attitude
        F = (self.m * self.g + self.alt_pid.update(z_sp, z, dt))/math.cos(theta) #pid for altitude

        # --- mixer + clamps ---
        T1 = (F / 2) - (tau / (2 * self.L))
        T2 = (F / 2) + (tau / (2 * self.L))
        T1 = np.clip(T1, 0.0, self.T_max)
        T2 = np.clip(T2, 0.0, self.T_max)

        return T1, T2
