dense_vector = [0.0, 0.85, -0.002, 1.45, 0.0, -0.62, 0.009]

def compress_sparse_vector(dense_vector, threshold=0.01):
    return [
        (index, dense_vector[index]) 
        for index in range(len(dense_vector)) 
        if abs(dense_vector[index]) > threshold
    ]

result = compress_sparse_vector(dense_vector)
print(result)
