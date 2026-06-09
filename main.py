import scipy.stats as stats

n = 10
p = 0.5

prob_2 = stats.binom.pmf(2, n, p)
prob_3 = stats.binom.pmf(3, n, p)
prob_4 = stats.binom.pmf(4, n, p)

total_probability = prob_2 + prob_3 + prob_4

print("--- Binomial Distribution: Let's try PMF ---")
print(f"Probability of exactly 2 heads: {prob_2:.4f}")
print(f"Probability of exactly 3 heads: {prob_3:.4f}")
print(f"Probability of exactly 4 heads: {prob_4:.4f}")
print("-" * 43)
print(f"Total Probability of observing between 2 and 4 heads: {total_probability:.4f} ({total_probability * 100:.2f}%)")
