INF = float('inf')


# Задача о рюкзаке

def knapsack(capacity, weights, costs):
    """
    Возвращает максимальную суммарную стоимость предметов,
    которые помещаются в рюкзак вместимости capacity.

    weights — список весов предметов,
    costs   — список стоимостей предметов.
    """
    n = len(weights)
    # dp[i][w] — лучшая стоимость при использовании первых i предметов
    # и вместимости w
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(capacity + 1):
            # вариант 1: не берём i-й предмет
            dp[i][w] = dp[i - 1][w]
            # вариант 2: берём i-й предмет, если он влезает
            if weights[i - 1] <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - weights[i - 1]] + costs[i - 1])

    return dp[n][capacity]


# Наибольшая общая подпоследовательность (LCS)

def lcs_length(s1, s2):
    """
    Возвращает длину наибольшей общей подпоследовательности строк s1 и s2.
    Подпоследовательность — символы идут в том же порядке, но с пропусками.
    """
    n, m = len(s1), len(s2)
    dp = [[0] * (m + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    return dp[n][m]


# Количество способов разбить число n на сумму чисел

def count_partitions(n):
    """
    Возвращает количество способов разбить число n на сумму натуральных
    чисел с учётом порядка (1+2 и 2+1 — разные способы).

    dp[k] — количество способов набрать сумму k.
    """
    dp = [0] * (n + 1)
    dp[0] = 1  # единственный способ набрать 0 — ничего не брать

    for i in range(1, n + 1):          # слагаемое
        for k in range(i, n + 1):      # сумма
            dp[k] += dp[k - i]

    return dp[n]


def count_partitions_unordered(n):
    """
    Вариант без учёта порядка: 1+2 и 2+1 считаются одним разбиением.
    """
    dp = [0] * (n + 1)
    dp[0] = 1

    for i in range(1, n + 1):
        for k in range(i, n + 1):
            dp[k] += dp[k - i]

    return dp[n]


# Алгоритм Флойда-Уоршелла

def floyd_warshall(graph):
    """
    Кратчайшие пути между всеми парами вершин.

    graph — квадратная матрица смежности:
      graph[i][j] = вес ребра i -> j (0 на диагонали);
      graph[i][j] = INF, если ребра нет.

    Возвращает матрицу кратчайших расстояний (исходный граф не меняется).
    """
    n = len(graph)
    dist = [row[:] for row in graph]

    for k in range(n):        # промежуточная вершина
        for i in range(n):    # откуда
            for j in range(n):    # куда
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

    return dist


# Проверка

if __name__ == "__main__":
    # рюкзак
    print(knapsack(10, [1, 3, 4, 5], [1, 4, 5, 7]))

    # LCS
    print(lcs_length("ABCBDAB", "BDCAB"))

    # разбиения
    print(count_partitions_unordered(3))
    print(count_partitions_unordered(4))
    print(count_partitions(3))

    # Флойд-Уоршелл
    graph = [
        [0,   3,  INF, 7],
        [8,   0,   2, INF],
        [5,  INF,  0,   1],
        [2,  INF, INF,  0],
    ]
    for row in floyd_warshall(graph):
        print(row)
