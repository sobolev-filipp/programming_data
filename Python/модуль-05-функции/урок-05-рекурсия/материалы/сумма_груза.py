"""Рекурсивный обход списка с возвратом результата."""


def cargo_total(weights, index=0):
    if index >= len(weights):
        return 0
    return weights[index] + cargo_total(weights, index + 1)


print(f"Масса груза: {cargo_total([4, 7, 2])} кг")
print(f"Пустой отсек: {cargo_total([])} кг")
