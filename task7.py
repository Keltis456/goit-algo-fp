import random
import matplotlib.pyplot as plt


ANALYTICAL_PROBABILITIES = {
    2: 1/36,
    3: 2/36,
    4: 3/36,
    5: 4/36,
    6: 5/36,
    7: 6/36,
    8: 5/36,
    9: 4/36,
    10: 3/36,
    11: 2/36,
    12: 1/36
}


def monte_carlo_simulation(num_rolls):
    counts = {i: 0 for i in range(2, 13)}

    for _ in range(num_rolls):
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        total = die1 + die2
        counts[total] += 1

    probabilities = {s: count / num_rolls for s, count in counts.items()}
    return counts, probabilities


def print_comparison_table(mc_probs, num_rolls):
    print(f"\nMonte Carlo Simulation Results ({num_rolls:,} rolls)")
    print("=" * 65)
    print(f"{'Sum':<8} {'MC Probability':<18} {'Analytical':<18} {'Difference':<12}")
    print("-" * 65)

    total_diff = 0
    for s in range(2, 13):
        mc = mc_probs[s]
        analytical = ANALYTICAL_PROBABILITIES[s]
        diff = abs(mc - analytical)
        total_diff += diff

        mc_pct = mc * 100
        analytical_pct = analytical * 100
        diff_pct = diff * 100

        print(f"{s:<8} {mc_pct:>6.2f}% ({mc:.4f})   {analytical_pct:>6.2f}% ({analytical:.4f})   {diff_pct:>+.4f}%")

    print("-" * 65)
    print(f"Total absolute difference: {total_diff * 100:.4f}%")


def plot_comparison(mc_probs):
    sums = list(range(2, 13))
    mc_values = [mc_probs[s] * 100 for s in sums]
    analytical_values = [ANALYTICAL_PROBABILITIES[s] * 100 for s in sums]

    x = range(len(sums))
    width = 0.35

    fig, ax = plt.subplots(figsize=(12, 6))
    bars1 = ax.bar([i - width/2 for i in x], mc_values, width, label='Monte Carlo', color='steelblue')
    bars2 = ax.bar([i + width/2 for i in x], analytical_values, width, label='Analytical', color='coral')

    ax.set_xlabel('Sum of Two Dice')
    ax.set_ylabel('Probability (%)')
    ax.set_title('Monte Carlo vs Analytical Probabilities for Two Dice')
    ax.set_xticks(x)
    ax.set_xticklabels(sums)
    ax.legend()
    ax.grid(axis='y', alpha=0.3)

    for bar in bars1:
        height = bar.get_height()
        ax.annotate(f'{height:.1f}%',
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 3),
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=8)

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    print("=== Task 7: Monte Carlo Dice Simulation ===\n")

    print("Analytical probabilities for two dice:")
    print("Sum 2: 1/36 = 2.78%   (1 way: 1+1)")
    print("Sum 3: 2/36 = 5.56%   (2 ways: 1+2, 2+1)")
    print("Sum 4: 3/36 = 8.33%   (3 ways: 1+3, 2+2, 3+1)")
    print("Sum 5: 4/36 = 11.11%  (4 ways)")
    print("Sum 6: 5/36 = 13.89%  (5 ways)")
    print("Sum 7: 6/36 = 16.67%  (6 ways: 1+6, 2+5, 3+4, 4+3, 5+2, 6+1)")
    print("Sum 8: 5/36 = 13.89%  (5 ways)")
    print("Sum 9: 4/36 = 11.11%  (4 ways)")
    print("Sum 10: 3/36 = 8.33%  (3 ways)")
    print("Sum 11: 2/36 = 5.56%  (2 ways)")
    print("Sum 12: 1/36 = 2.78%  (1 way: 6+6)")

    num_rolls = 1_000_000
    print(f"\nRunning Monte Carlo simulation with {num_rolls:,} dice rolls...")

    counts, mc_probs = monte_carlo_simulation(num_rolls)

    print_comparison_table(mc_probs, num_rolls)

    print("\nGenerating comparison chart...")
    plot_comparison(mc_probs)

    print("\n" + "=" * 65)
    print("CONCLUSION:")
    print("=" * 65)
    print("""
The Monte Carlo simulation results closely match the analytical probabilities.
With 1,000,000 simulations, the difference between Monte Carlo and analytical
probabilities is typically less than 0.1% for each sum value.

Key observations:
1. Sum 7 has the highest probability (~16.67%) as expected - it has the most
   combinations (6 ways to roll a 7).
2. Sums 2 and 12 have the lowest probability (~2.78%) - only one combination each.
3. The distribution is symmetric around sum 7.
4. As the number of simulations increases, Monte Carlo results converge to
   the analytical values (Law of Large Numbers).

This confirms that the Monte Carlo method is a reliable way to estimate
probabilities when analytical solutions are difficult to compute.
""")

