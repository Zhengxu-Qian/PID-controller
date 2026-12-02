class PID:
    def __init__(self, kp, ki, kd, out_min=float("-5"), out_max=float("5")):
    #def __init__(self, kp, ki, kd, out_min=float("-inf"), out_max=float("inf")):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.out_min = out_min #lowest output allowed
        self.out_max = out_max #highest output allowed
        self.accumulated = 0.0
        self.previous = None

    def update(self, setpoint, measurement, dt):
        error = setpoint - measurement
        # D term: slope of the measurement
        if self.previous is None:
            change = 0.0
        else:
            change = (measurement - self.previous) / dt
        self.previous = measurement
        p = self.kp * error
        d = -self.kd * change

        # Try adding this step's error to the integral, but don't save it yet
        new_accumulated = self.accumulated + error * dt
        output = p + self.ki * new_accumulated + d

        # Anti-windup: only keep the new integral if it doesn't make saturation worse
        if output > self.out_max:
            if error < 0: # error is pulling the output back down
                self.accumulated = new_accumulated
            return self.out_max
        elif output < self.out_min:
            if error > 0: # error is pulling the output back up
                self.accumulated = new_accumulated
            return self.out_min
        else:
            self.accumulated = new_accumulated # not saturated: integrate normally
            return output
