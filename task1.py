"""
Завдання 1
У конспекті ми розглянули приклад про розбиття суми на монети. Маємо набір монет [50, 25, 10, 5, 2, 1]. Уявіть, що ви розробляєте систему для касового апарату, яка повинна визначити оптимальний спосіб видачі решти покупцеві.
Вам необхідно написати дві функції для касової системи, яка видає решту покупцеві:
1. Функція жадібного алгоритму find_coins_greedy.
2. Функція динамічного програмування find_min_coins.
"""

import timeit


def measure_time(func, amount, coins):
    start_time = timeit.default_timer()
    res = func(amount, coins)
    time = timeit.default_timer() - start_time
    return res, time


def find_coins_greedy(amount, coins):
    change = {}
    sum_result = amount
    # Сортуємо монети по номіналу
    coins_sorted = sorted(coins, reverse=True)

    for i in range(len(coins)):
        if sum_result == 0:
            return change

        n = 0
        while coins_sorted[i] <= sum_result:
            sum_result = sum_result - coins_sorted[i]
            n += 1
            change[coins_sorted[i]] = n
    return change


def find_min_coins(amount, coins):
    # Створюємо таблицю значень від 0 до sum
    k = [float("inf")] * (amount + 1)
    k[0] = 0
    # Масив для відстеження використаних монет
    last_coin = [-1] * (amount + 1)

    for i in range(amount + 1):
        for coin in coins:
            if coin <= i and k[i - coin] + 1 < k[i]:
                k[i] = k[i - coin] + 1
                last_coin[i] = coin

    # Перевіряємо, чи можливо розміняти суму
    if k[amount] == float("inf"):
        print(f"Неможливо видати всю решту")
        return None

    change = {}
    s = amount
    while s > 0:
        coin_used = last_coin[s]
        if coin_used == -1:
            break
        change[coin_used] = change.get(coin_used, 0) + 1
        s -= coin_used

    return change


coins = [5, 2, 1, 50, 25, 10]
amount = int(input("Enter integer number >>> "))

for func in [find_coins_greedy, find_min_coins]:
    print(func.__name__)
    position, time = measure_time(func, amount, coins)
    print(f"Набір монет: {position}, Час - {time}")
