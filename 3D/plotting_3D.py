import matplotlib.pyplot as plt

def plot_position(t_log, x_log, y_log, z_log, x_sp, y_sp, z_sp):
    fig, ax = plt.subplots()
    ax.plot(t_log, x_log, label="x", color="blue")
    ax.plot(t_log, y_log, label="y", color="red")
    ax.plot(t_log, z_log, label="z", color="green")
    plt.axhline(x_sp, linestyle="--", color="gray", label="x_sp")
    plt.axhline(y_sp, linestyle="--", color="gray", label="y_sp")
    plt.axhline(z_sp, linestyle="--", color="gray", label="z_sp")
    plt.xlabel("time [s]")
    plt.ylabel("position [m]")
    plt.title("positon vs time")
    plt.legend()
    plt.grid()
    plt.show()

def plot_three_dimension(x_log, y_log, z_log, x_sp, y_sp, z_sp):
    fig = plt.figure()                        # empty figure, no axes yet
    ax = fig.add_subplot(projection="3d")     # create the 3D axes AND keep it

    ax.plot(x_log, y_log, z_log, label="path")
    ax.scatter(x_log[0], y_log[0], z_log[0], color="green", label="start")
    ax.scatter(x_sp, y_sp, z_sp, color="red", label="target")

    ax.set_xlabel("x [m]")
    ax.set_ylabel("y [m]")
    ax.set_zlabel("z [m]")
    ax.set_title("Flight path")
    ax.legend()
    plt.show()

def plot_angle(t_log, roll_log, pitch_log, yaw_log):
    fig, ax = plt.subplots()
    ax.plot(t_log, roll_log, label="roll", color="blue")
    ax.plot(t_log, pitch_log, label="pitch", color="red")
    ax.plot(t_log, yaw_log, label="yaw", color="green")
    plt.xlabel("time [s]")
    plt.ylabel("rotation [rad]")
    plt.title("rotation vs time")
    plt.legend()
    plt.grid()
    plt.show()

def plot_thrust(t_log, t1, t2, t3, t4):
    fig, ax = plt.subplots()
    plt.plot(t_log, t1, label="T_front", color="blue")
    plt.plot(t_log, t2, label="T_left", color="red")
    plt.plot(t_log, t3, label="T_back", color="green")
    plt.plot(t_log, t4, label="T_right", color="black")
    plt.xlabel("time [s]")
    plt.ylabel("thrust [N]")
    plt.title("Thrust response")
    plt.legend()
    plt.grid()
    plt.show()