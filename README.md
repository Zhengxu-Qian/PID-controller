# Quadcopter PID Control Simulator

A Python simulation of a quadcopter flying to a target position, controlled by cascaded PID loops. I built it in three stages, from a 1D altitude model up to a full 3D model with 6 degrees of freedom.

Flight path from the start to the target at (3, -2, 5) m with baseline PID values
![Flight path from the start to the target at (3, -2, 5) m with baseline PID values](images/flight%20path%20%28small%20distance%2C%20baseline%20PID%20values%29.png)

Flight path from the start to the target at (3, -2, 5) m with tuned PID values
![Flight path from the start to the target at (3, -2, 5) m with tuned PID values](images/flight%20path%20%28small%20distance%2C%20tuned%20PID%20values%29.png)

Flight path from the start to the target at (30, -20, 50) m with baseline PID values
![Flight path from the start to the target at (30, -20, 50) m with baseline PID values](images/flight%20path%20%28large%20distance%2C%20baseline%20PID%20values%29.png)

Flight path from the start to the target at (30, -20, 50) m with tuned PID values
![Flight path from the start to the target at (30, -20, 50) m with tuned PID values](images/flight%20path%20%28large%20distance%2C%20tuned%20PID%20values%29.png)


## How it works

**Dynamics model** (`3D/dynamics_3D.py`)
- 12 state variables: position (x, y, z), orientation (roll, pitch, yaw), linear velocities and angular rates
- Four motor thrusts produce the total lift, the roll and pitch torques (through the arm length) and the yaw torque (through rotor drag)
- The state is advanced with Euler integration at a 0.01 s time step

**Cascaded controller** (`3D/controller_3D.py`)
1. **Position loop:** PID controllers on x and y produce the accelerations needed, which become roll and pitch targets
2. **Attitude loop:** PID controllers on roll, pitch and yaw produce the torques needed to reach those angles
3. **Altitude loop:** a PID controller on z sets the total thrust, corrected for the drone's tilt
4. **Motor mixer:** converts total thrust and the three torques into four individual motor thrusts

**Safety limits:** tilt angle is capped at 0.5 rad, yaw torque is limited, and each motor's thrust is kept between zero and its maximum.

**PID implementation** (`3D/pid_3D.py`): the derivative term uses the rate of change of the measurement instead of the error, which avoids a large spike ("derivative kick") when the target changes. Running the file on its own runs quick checks of the integral and derivative terms.

## Results

Flying from (0, 0, 0) to (3, -2, 5) m with baseline gains:

![position vs time for x, y, and z (small distance, baseline PID values).png](images/position%20vs%20time%20%28small%20distance%2C%20baseline%20PID%20values%29.png)

| Axis | Overshoot | Settling time |
|---|---|---|
| x | 32.65% | ~10 s |
| y | 36.47% | ~10 s |
| z | 10.62% | ~14 s |

Flying from (0, 0, 0) to (3, -2, 5) m with tuned gains:

![position vs time for x, y, and z(small distance, tuned PID values).png](images/position%20vs%20time%20%28small%20distance%2C%20tuned%20PID%20values%29.png)

| Axis | Overshoot | Settling time |
|---|---|---|
| x | 9.06% | ~25 s |
| y | 9.22% | ~20 s |
| z | 9.88% | ~25 s |

Flying from (0, 0, 0) to (30, -20, 50) m with baseline gains:

![position vs time for x, y, and z(large distance, baseline PID values).png](images/position%20vs%20time%20%28large%20distance%2C%20baseline%20PID%20values%29.png)

| Axis | Overshoot | Settling time |
|---|---|---|
| x | 18.00% | ~12 s |
| y | 17.79% | ~12 s |
| z | 50.13% | ~14 s |

Flying from (0, 0, 0) to (30, -20, 50) m with tuned gains:

![position vs time for x, y, z (large distance, tuned PID values).png](images/position%20vs%20time%20%28large%20distance%2C%20tuned%20PID%20values%29.png)


| Axis | Overshoot | Settling time |
|---|---|---|
| x | 6.53% | ~20 s |
| y | 7.52% | ~20 s |
| z | 5.94% | ~20 s |

## Project structure

| Folder | Model |
|---|---|
| `1D/` | Vertical motion only: altitude control with one thrust input |
| `2D/` | Motion in a vertical plane: altitude, sideways position and one tilt angle |
| `3D/` | Full model: 3D position and roll, pitch and yaw with four motors |

Each folder has `main_*.py` to run, plus the dynamics, controller, PID, simulator and plotting modules.

## Running it

Requires Python 3 with NumPy and Matplotlib.

```
pip install -r requirements.txt
cd 3D
python main_3D.py
```

Set the target in `main_3D.py` (`x_sp`, `y_sp`, `z_sp`, `yaw_sp`) and tune the gains in the `gains` dictionary. The script plots position, flight path, attitude angles and motor thrusts.
