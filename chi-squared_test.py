import numpy as np
from scipy.stats import chisquare, chi2
import matplotlib.pyplot as plt

observed = np.array([10, 22, 14, 19, 21, 14]) # count for die faces 1...6
total = observed.sum()
expected = np.full(6, total/6)
df = len(observed) - 1

chi2_stat, p_value = chisquare(f_obs=observed, f_exp=expected)
alpha = 0.05
crit_value = chi2.ppf(1 - alpha, df=df)

print(f"Observed counts: {observed.tolist()}")
print(f"Expected counts: {expected.tolist()}")
print(f"Degrees of freedom: {df}")
print(f"Chi-squared statistic: {chi2_stat:.4f}")
print(f"Critical value (alpha={alpha}): {crit_value:.4f}")
print(f"p-value: {p_value:.4f}")

if p_value < alpha:
    print("Decision: Reject H0 (distribution differs significantly).")
else:
    print("Decision: Fail to Reject H0 (distribution is consistent with expectation).")

faces = np.arange(1, 7)
plt.figure(figsize=(8, 5))

# Observed counts
plt.bar(faces - 0.2, observed, width=0.4, label="Observed", color="steelblue", hatch="///")

# Expected counts
plt.bar(faces + 0.2, expected, width=0.4, label="Expected", color="orange",hatch="---")

plt.xlabel("Die Face")
plt.ylabel("Frequency")
plt.title("Observed vs Expected Die Rolls")
plt.xticks(faces)
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.show()