import heapq

def min_cost_cables(cables):
    # Перетворюємо список кабелів на мін-купу
    heapq.heapify(cables)
    total_cost = 0

    while len(cables) > 1:
        first = heapq.heappop(cables)
        second = heapq.heappop(cables)

        cost = first + second
        total_cost += cost

        # Додаємо новий кабель назад у купу
        heapq.heappush(cables, cost)

    return total_cost

cables = [1, 23, 11, 37]
print("Мінімальні витрати:", min_cost_cables(cables))