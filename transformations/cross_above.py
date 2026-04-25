def cross_above(a1: list[float], a2: list[float]) -> list[float]:
    import math

    result = []
    for t in range(len(a1)):
        if t == 0:
            result.append(0.0)
        else:
            prev_valid = not (math.isnan(a1[t - 1]) or math.isnan(a2[t - 1]))
            curr_valid = not (math.isnan(a1[t]) or math.isnan(a2[t]))
            if prev_valid and curr_valid and a1[t - 1] < a2[t - 1] and a1[t] > a2[t]:
                result.append(1.0)
            else:
                result.append(0.0)
    return result
