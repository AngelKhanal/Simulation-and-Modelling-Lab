import numpy as np
import matplotlib.pyplot as plt

R = 1000.0      # ohm
C = 100e-6      # farad
V0 = 10.0       # volt

tau = R * C

t = np.linspace(0, 1.0, 500)
V = V0 * np.exp(-t / tau)

print(f"Time constant τ = RC: {tau:.4f} s")
print(f"Voltage at t=τ: {V0*np.exp(-1):.4f} V")

plt.figure(figsize=(8,4))
plt.plot(t, V, color='darkorange')
plt.axvline(tau, linestyle='--', color='gray', label='τ = RC')
plt.title('Capacitor Discharging Curve')
plt.xlabel('Time (s)')
plt.ylabel('Voltage (V)')
plt.grid(True)
plt.legend()
plt.show()