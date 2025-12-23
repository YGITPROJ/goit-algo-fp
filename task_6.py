def greedy_algorithm(items, budget):
    # словник у список, співвідношення (калорії / вартість)
    item_list = []
    for name, data in items.items():
        ratio = data["calories"] / data["cost"]
        item_list.append({
            "name": name,
            "cost": data["cost"],
            "calories": data["calories"],
            "ratio": ratio
        })

    # сортування за спаданням співвідношення
    item_list.sort(key=lambda x: x["ratio"], reverse=True)

    total_calories = 0
    remaining_budget = budget
    chosen_items = []

    # набір
    for item in item_list:
        if remaining_budget >= item["cost"]:
            remaining_budget -= item["cost"]
            total_calories += item["calories"]
            chosen_items.append(item["name"])

    return chosen_items, total_calories, budget - remaining_budget


def dynamic_programming(items, budget):
    # дані у списки для індексації
    item_names = list(items.keys())
    costs = [items[name]["cost"] for name in item_names]
    calories = [items[name]["calories"] for name in item_names]
    n = len(items)

    # таблиця K[n+1][budget+1]
    K = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(budget + 1):
            cost = costs[i - 1]
            cal = calories[i - 1]

            if cost <= w:
                K[i][w] = max(K[i - 1][w], cal + K[i - 1][w - cost])
            else:
                K[i][w] = K[i - 1][w]
    chosen_items = []
    w = budget
    total_calories = K[n][budget]
    
    for i in range(n, 0, -1):
        if K[i][w] != K[i - 1][w]:
            item_name = item_names[i - 1]
            chosen_items.append(item_name)
            w -= costs[i - 1]

    return chosen_items, total_calories, budget - w


def main():
    items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
    }

    budget = 100

    print(f"Бюджет: {budget}")
    print("-" * 15)

    # жадібний
    greedy_items, greedy_cal, greedy_cost = greedy_algorithm(items, budget)
    print(f"Greedy Algorithm:")
    print(f"Selected: {greedy_items}")
    print(f"Total Calories: {greedy_cal}, Cost: {greedy_cost}")

    print("-" * 15)

    # динамічний
    dp_items, dp_cal, dp_cost = dynamic_programming(items, budget)
    print(f"Dynamic Programming:")
    print(f"Selected: {dp_items}")
    print(f"Total Calories: {dp_cal}, Cost: {dp_cost}")


if __name__ == "__main__":
    main()