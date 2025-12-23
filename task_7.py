# 
# 
# 
import random
import matplotlib.pyplot as plt
# 
# 
# 

def simulate_dice_rolls(num_simulations=100000):
    # Лічильник для сум (від 2 до 12)
    counts = {i: 0 for i in range(2, 13)}
    
    # Симуляція кидків
    for _ in range(num_simulations):
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        total = die1 + die2
        counts[total] += 1
    
    # Обчислення ймовірностей (у відсотках)
    probabilities = {k: (v / num_simulations) * 100 for k, v in counts.items()}
    return probabilities

# Теоретичні ймовірності
theoretical_probs = {
    2: 2.78,
    3: 5.56,
    4: 8.33,
    5: 11.11,
    6: 13.89,
    7: 16.67,
    8: 13.89,
    9: 11.11,
    10: 8.33,
    11: 5.56,
    12: 2.78
}


def main():

    num_simulations = 1000000  # Мільйон кидків для точності
    monte_carlo_probs = simulate_dice_rolls(num_simulations)

    # Виведення результатів у консоль
    print(f"{'Сума':<5} | {'Монте-Карло (%)':<20} | {'Теорія (%)':<15} | {'Відхилення':<10}")
    print("-" * 60)

    for sum_val in range(2, 13):
        mc_val = monte_carlo_probs[sum_val]
        th_val = theoretical_probs[sum_val]
        diff = abs(mc_val - th_val)
        print(f"{sum_val:<5} | {mc_val:<20.2f} | {th_val:<15.2f} | {diff:<10.2f}")

    sums = list(range(2, 13))
    mc_values = [monte_carlo_probs[s] for s in sums]
    th_values = [theoretical_probs[s] for s in sums]

    plt.figure(figsize=(10, 6))
    plt.plot(sums, mc_values, label='Монте-Карло', marker='o', linestyle='-', color='blue')
    plt.plot(sums, th_values, label='Теорія', marker='x', linestyle='--', color='red')

    plt.title(f"Ймовірності сум двох кубиків (Simulations: {num_simulations})")
    plt.xlabel("Сума")
    plt.ylabel("Ймовірність (%)")
    plt.xticks(sums)
    plt.legend()
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    main()