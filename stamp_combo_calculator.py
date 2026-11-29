from collections import deque

def find_coin_combinations(target_dollars):
    # Work in cents to avoid floating-point math bugs (e.g., 0.1 + 0.2 != 0.3)
    target = round(target_dollars * 100)
    
    coins = [
        ("international rate", 365),
        ("oversized rate", 261),
        ("u.s. rate", 175),
        ("single-stamp domestic rate",144),
        ("permanent domestic", 124)
    ]
    
    valid_combinations = []
    
    # Queue stores: (current_total, list_of_coins_used, starting_coin_index)
    queue = deque([(0, [], 0)])
    
    while queue:
        current_total, path, start_idx = queue.popleft()
        
        # Stopping condition: met or exceeded target, so stop going down this branch
        if current_total >= target:
            valid_combinations.append((current_total, path))
            continue
            
        # Branch out for each remaining coin type
        for i in range(start_idx, len(coins)):
            name, value = coins[i]
            queue.append((current_total + value, path + [name], i))
            
    # Find the combination closest to the target (lowest total >= target)
    # Tie-breaker: fewest coins used (len(x[1]))
    closest_total, closest_combo = min(
        valid_combinations,
        key=lambda x: (x[0] - target, len(x[1]))
    )
    
    simplified_combo = {"international rate":0,
                        "oversized rate":0,
                        "u.s. rate":0,
                        "single-stamp domestic rate":0,
                        "permanent domestic":0}
                        
    for stamp in closest_combo:
        simplified_combo[stamp] += 1
    
    return valid_combinations, closest_total / 100, simplified_combo

# Example: Target is $0.27
target = float(input("Target value is: $"))
all_combos, best_total, best_combo = find_coin_combinations(target)

print(f"\nTotal valid combinations found: {len(all_combos)}")
print(f"\nClosest total: ${best_total:.2f}")

print("\nBest combination is made up of: ")
for key, value in best_combo.items():
    if value != 0:
        print(f"{value} {key}")
