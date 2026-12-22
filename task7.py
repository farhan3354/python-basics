
def memoize_predictions(func):
    cache = {}

    def wrapper(*args, **kwargs):
        # Convert list arguments into hashable tuples.
        def make_hashable(value):
            if isinstance(value, list):
                return tuple(make_hashable(item) for item in value)
            if isinstance(value, dict):
                return tuple(sorted(
                    (key, make_hashable(val))
                    for key, val in value.items()
                ))
            if isinstance(value, tuple):
                return tuple(make_hashable(item) for item in value)
            return value

        key = (
            make_hashable(args),
            make_hashable(kwargs)
        )

        if key in cache:
            print("[CACHE HIT] Returning cached inference result")
            return cache[key]

        result = func(*args, **kwargs)
        cache[key] = result
        print("[COMPUTE] Calculating fresh result")
        return result

    return wrapper


@memoize_predictions
def compute_feature_distance(vector_a, vector_b):
    return sum(
        (x - y) ** 2
        for x, y in zip(vector_a, vector_b)
    ) ** 0.5


print(compute_feature_distance([1, 2, 3], [4, 5, 6]))
print(compute_feature_distance([1, 2, 3], [4, 5, 6]))
