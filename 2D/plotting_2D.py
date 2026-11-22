import matplotlib.pyplot as plt

def plot_setpoint(time, log, setpoint, name, label):
    plt.plot(time, log, label= name)
    plt.axhline(setpoint, linestyle="--", color="gray", label="setpoint")
    plt.xlabel("time [s]")
    plt.ylabel(label)
    plt.title(f"{name} response")
    plt.legend()
    plt.grid()
    plt.show()

def plot_T(t_log, thrust_log, name):
    plt.plot(t_log, thrust_log, label=name)
    plt.xlabel("time [s]")
    plt.ylabel("thrust [N]")
    plt.title(f"{name} response")
    plt.legend()
    plt.grid()
    plt.show()

def plot_angle(t_log, theta_log):
    plt.plot(t_log, theta_log, label="theta")
    plt.xlabel("time [s]")
    plt.ylabel("Angle [radians]")
    plt.title("Angle response")
    plt.legend()
    plt.grid()
    plt.show()