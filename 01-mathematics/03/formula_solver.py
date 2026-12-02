def solve_linear(a, b):
    if a == 0:
        if b == 0:
            return "Infinite solutions"
        else:
            return "No solution"
    return -b / a

def calculate_mean(values):
    if not values:
        return None
    return sum(values) / len(values)

def calculate_sum_from_mean(mean, count):
    if mean is None or count <= 0:
        return None
    return mean * count

def calculate_time(requests, throughput):
    if throughput <= 0:
        return None
    return requests / throughput

