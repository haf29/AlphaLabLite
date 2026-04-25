def exponential_moving_average(alpha: float, a: list[float]) -> list[float]:
    result = []
    for t in range(len(a)):
        if t == 0:
            result.append(a[0])
        else:
            result.append(alpha * a[t] + (1 - alpha) * result[t - 1])
    return result
