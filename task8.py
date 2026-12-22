
import sys
import time


def generate_matrix_eager(n):
    result = []

    for i in range(n):
        result.append([i, i * 0.5, i ** 2])

    return result


def stream_matrix_lazy(n):
    for i in range(n):
        yield [i, i * 0.5, i ** 2]


n = 1_000_000

start = time.perf_counter()
eager_result = generate_matrix_eager(n)
eager_time = time.perf_counter() - start

start = time.perf_counter()
lazy_result = stream_matrix_lazy(n)
lazy_time = time.perf_counter() - start

print("Eager list size:", sys.getsizeof(eager_result), "bytes")
print("Generator object size:", sys.getsizeof(lazy_result), "bytes")

print("Eager creation time:", round(eager_time, 4), "seconds")
print("Lazy creation time:", round(lazy_time, 6), "seconds")

start = time.perf_counter()
first_eager = eager_result[0]
eager_first_time = time.perf_counter() - start

start = time.perf_counter()
first_lazy = next(lazy_result)
lazy_first_time = time.perf_counter() - start

print("First eager element:", first_eager)
print("First lazy element:", first_lazy)

print("Eager first-element access:",
      round(eager_first_time, 6), "seconds")
print("Lazy first-element retrieval:",
      round(lazy_first_time, 6), "seconds")
