import matplotlib.pyplot as plt

def plot_altitude(t_log, z_log, setpoint):
    plt.plot(t_log, z_log, label="height")
    plt.axhline(setpoint, linestyle="--", color="gray", label="setpoint")
    plt.xlabel("time [s]")
    plt.ylabel("z [m]")
    plt.title("Altitude response")
    plt.legend()
    plt.grid()
    plt.show()

def plot_thrust(t_log, thrust_log):
    plt.plot(t_log, thrust_log, label="thrust")
    plt.xlabel("time [s]")
    plt.ylabel("thrust [N]")
    plt.title("Thrust response")
    plt.legend()
    plt.grid()
    plt.show()