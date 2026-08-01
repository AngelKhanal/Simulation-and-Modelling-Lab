import numpy as np
import matplotlib.pyplot as plt

np.random.seed(100)
n_steps = 1000
n_trials = 500

# Single trajectory
directions = np.random.randint(0, 4, n_steps)
step_map = np.array([[1,0],[-1,0],[0,1],[0,-1]])
steps = step_map[directions]
path = np.vstack(([0,0], np.cumsum(steps, axis=0)))

# Ensemble statistics
final_distances = []

for _ in range(n_trials):
    d = np.random.randint(0, 4, n_steps)
    s = step_map[d]
    final_pos = np.sum(s, axis=0)
    final_distances.append(np.linalg.norm(final_pos))

print(f"Mean final distance from origin: {np.mean(final_distances):.4f}")
print(f"Std. dev. of final distance: {np.std(final_distances):.4f}")

plt.figure(figsize=(6,6))
plt.plot(path[:,0], path[:,1], color='teal')
plt.scatter([0], [0], c='red', label='Start')
plt.title('Random Walk')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True)
plt.axis('equal')
plt.legend()
plt.show()