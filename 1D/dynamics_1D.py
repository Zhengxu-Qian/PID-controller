import numpy as np

def derivatives(state, inputs, params):
    z, vz = state
    T = inputs[0]
    m, g = params["m"], params["g"]
    dz_dt = vz
    dvz_dt = (T/m) + g
    return np.array([dz_dt, dvz_dt])

# if __name__ == "__main__": #code for testing the physics
#     params = {"m": 1.0, "g": -9.81}
#
#     print("Free fall: ", derivatives(np.array([0.0, 0.0]), np.array([0.0]), params))
#     # expected: [0.  -9.81]
#
#     print("Hover:     ", derivatives(np.array([5.0, 0.0]), np.array([9.81]), params))
#     # expected: [0.  0.]
#
#     print("Rising:    ", derivatives(np.array([5.0, 2.0]), np.array([19.62]), params))
#     # expected: [2.  9.81]

