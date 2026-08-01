import numpy as np
import matplotlib.pyplot as plt
np.random.seed(42)
N = 100000
x = np.random.rand(N)
y = np.random.rand(N)
inside = (x**2 + y**2) <= 1
pi_est = 4 * np.mean(inside)
abs_error = abs(np.pi - pi_est)
print(f"Estimated pi: {pi_est:.6f}")
print(f"Absolute error: {abs_error:.6f}")
sample = 3000
plt.figure(figsize=(6,6))
plt.scatter(x[:sample][inside[:sample]], y[:sample][inside[:sample]], s=3, c='green', label='Inside')
plt.scatter(x[:sample][~inside[:sample]], y[:sample][~inside[:sample]], s=3, c='crimson', label='Outside')
plt.title('Monte Carlo Estimation of Pi (Sample View)')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.axis('equal')
plt.grid(True)
plt.show()