from timeit import timeit


COINS = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount):
    result = {}

    for coin in COINS:
        count = amount // coin
        if count:
            result[coin] = count
            amount -= coin * count

    return result


def find_min_coins(amount):
    min_coins = [0] + [float("inf")] * amount
    used_coin = [0] * (amount + 1)

    for current_amount in range(1, amount + 1):
        for coin in COINS:
            if coin <= current_amount:
                previous = current_amount - coin
                if min_coins[previous] + 1 < min_coins[current_amount]:
                    min_coins[current_amount] = min_coins[previous] + 1
                    used_coin[current_amount] = coin

    result = {}
    current_amount = amount

    while current_amount > 0:
        coin = used_coin[current_amount]
        result[coin] = result.get(coin, 0) + 1
        current_amount -= coin

    return dict(sorted(result.items(), reverse=True))


if __name__ == "__main__":
    amount = 113
    big_amount = 10000

    print(f"Сума: {amount}")
    print("Жадібний алгоритм:", find_coins_greedy(amount))
    print("Динамічне програмування:", find_min_coins(amount))

    greedy_time = timeit(lambda: find_coins_greedy(big_amount), number=1000)
    dynamic_time = timeit(lambda: find_min_coins(big_amount), number=100)

    print()
    print(f"Перевірка на сумі {big_amount}:")
    print(f"Жадібний алгоритм, 1000 запусків: {greedy_time:.6f} сек")
    print(f"Динамічне програмування, 100 запусків: {dynamic_time:.6f} сек")

