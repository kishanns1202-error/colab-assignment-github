import numpy as np

def calculate_statistics(numbers):
    arr = np.array(numbers, dtype=float)
    return {
        "count": int(arr.size),
        "mean": float(arr.mean()),
        "median": float(np.median(arr)),
        "std": float(arr.std())
    }
