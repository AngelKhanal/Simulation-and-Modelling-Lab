import numpy as np
import matplotlib.pyplot as plt

# Constants
F = 8          # force, in N
W = 1.0        # angular frequency of oscillation
t0 = 0         # start time, in sec
T = 10         # end time, in sec
dt = 0.01      # interval, in sec

N = int((T - t0) / dt)
t = np.arange(0, N) * dt

# Initial conditions
u = np.zeros((N, 2))
u[0, :] = [2, 0]   # initial displacement = 2 m, initial velocity = 0 m/s

# Derivatives
def du(u, z):
    return np.array([u[1], (W**2) * (F - u[0]) - 2 * z * W * u[1]])

# Simulate
plt.figure(figsize=(8, 5))

damping_ratios = [0, 0.2, 1, 1.5]
line_styles = ['-', '--', ':', '-.']

for k, z in enumerate(damping_ratios):

    # Reset initial conditions for each damping ratio
    u = np.zeros((N, 2))
    u[0, :] = [2, 0]

    for i in range(N - 1):
        m1 = du(u[i, :], z)
        m2 = du(u[i, :] + m1 / 2, z)
        m3 = du(u[i, :] + m2 / 2, z)
        m4 = du(u[i, :] + m3, z)

        u[i + 1, :] = u[i, :] + dt * (m1 + 2*m2 + 2*m3 + m4) / 6

    # Plot displacement
    plt.plot(t, u[:, 0], label=f'z = {z}', linestyle=line_styles[k])

plt.grid(True)
plt.xlabel('time (t), sec')
plt.ylabel('distance x(t), m')
plt.title('Spring-Mass-Damper Response for Different Damping Ratios')
plt.legend()
plt.show()