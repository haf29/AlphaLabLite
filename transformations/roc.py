def rate_of_change(period: int, a: list[float]) -> list[float]:
    result = []
    for t in range(len(a)):
        prev = t - period
        if prev < 0 or a[prev] == 0:
            result.append(float("nan"))
        else:
            result.append((a[t] - a[prev]) / a[prev])
    return result
