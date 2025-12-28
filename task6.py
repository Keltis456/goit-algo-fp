items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}


def greedy_algorithm(items, budget):
    items_with_ratio = []
    for name, props in items.items():
        ratio = props["calories"] / props["cost"]
        items_with_ratio.append((name, props["cost"], props["calories"], ratio))

    items_with_ratio.sort(key=lambda x: x[3], reverse=True)

    selected = []
    total_cost = 0
    total_calories = 0

    for name, cost, calories, ratio in items_with_ratio:
        if total_cost + cost <= budget:
            selected.append(name)
            total_cost += cost
            total_calories += calories

    return selected, total_cost, total_calories


def dynamic_programming(items, budget):
    item_list = [(name, props["cost"], props["calories"]) for name, props in items.items()]
    n = len(item_list)

    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        name, cost, calories = item_list[i - 1]
        for w in range(budget + 1):
            if cost <= w:
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - cost] + calories)
            else:
                dp[i][w] = dp[i - 1][w]

    selected = []
    w = budget
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            name, cost, calories = item_list[i - 1]
            selected.append(name)
            w -= cost

    selected.reverse()
    total_calories = dp[n][budget]
    total_cost = sum(items[name]["cost"] for name in selected)

    return selected, total_cost, total_calories


def print_results(title, selected, total_cost, total_calories, budget):
    print(f"\n{title}")
    print("-" * 40)
    print(f"Budget: {budget}")
    print(f"Selected items: {', '.join(selected)}")
    print(f"Total cost: {total_cost}")
    print(f"Total calories: {total_calories}")


if __name__ == "__main__":
    print("=== Task 6: Greedy Algorithm vs Dynamic Programming ===\n")

    print("Available items:")
    print(f"{'Item':<12} {'Cost':<8} {'Calories':<10} {'Cal/Cost':<10}")
    print("-" * 40)
    for name, props in items.items():
        ratio = props["calories"] / props["cost"]
        print(f"{name:<12} {props['cost']:<8} {props['calories']:<10} {ratio:.2f}")

    test_budgets = [50, 100, 150]

    for budget in test_budgets:
        print(f"\n{'='*50}")
        print(f"Testing with budget: {budget}")

        greedy_selected, greedy_cost, greedy_cal = greedy_algorithm(items, budget)
        print_results("Greedy Algorithm:", greedy_selected, greedy_cost, greedy_cal, budget)

        dp_selected, dp_cost, dp_cal = dynamic_programming(items, budget)
        print_results("Dynamic Programming:", dp_selected, dp_cost, dp_cal, budget)

        if greedy_cal == dp_cal:
            print("\n=> Both algorithms found the same optimal solution!")
        else:
            print(f"\n=> DP found a better solution (+{dp_cal - greedy_cal} calories)")

