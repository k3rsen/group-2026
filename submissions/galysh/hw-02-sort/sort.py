# Сортировка пузырьком. Сложность: средняя O(n^2), худшая O(n^2).

def sort_numbers(values):
    result = values.copy()
    for i in range(len(result)):
        for j in range(len(result) - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
    return result
