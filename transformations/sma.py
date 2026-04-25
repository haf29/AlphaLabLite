def simple_moving_average(window: int, a: list[float]) -> list[float]:
    result = []
    for t in range(len(a)):
        if t < window - 1:
            result.append(float("nan"))
        else:
            result.append(sum(a[t - window + 1 : t + 1]) / window)
    return result
