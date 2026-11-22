#This remains the same for 1D, 2D, and 3D

class PID:
    def __init__(self, kp, ki, kd):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.accumulated = 0.0
        self.previous = None

    def update(self, setpoint, measurement, time):
        error = setpoint - measurement
        self.accumulated += error * time
        p = self.kp * error #p term
        i = self.ki * self.accumulated # i term
        if self.previous is None:
            change = 0.0
        else:
            change = (measurement - self.previous) / time
        d = -self.kd * change # d term
        self.previous = measurement
        return p + i + d

# if __name__ == "__main__":
#     # I test: error of 1 for 1 second → ≈ 1.0
#     pid = PID(kp=0.0, ki=1.0, kd=0.0)
#     for _ in range(100):
#         out = pid.update(1.0, 0.0, 0.01)
#     print("I test:", out)  # expected ≈ 1.0
#
#     # D test: measurement rises 0 → 0.1 in 0.01 s → slope 10 → output -10
#     pid = PID(kp=0.0, ki=0.0, kd=1.0)
#     pid.update(0.0, 0.0, 0.01)
#     print("D test:", pid.update(0.0, 0.1, 0.01))  # expected -10.0