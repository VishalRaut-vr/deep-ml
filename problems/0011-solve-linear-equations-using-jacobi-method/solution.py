import numpy as np
def solve_jacobi(A: np.ndarray, b: np.ndarray, n: int) -> list:

    A = np.array(A, dtype = float)
    b = np.array(b, dtype = float)

    size = len(b)
    x = np.zeros(size)

    for _ in range(n):
        new_x = np.zeros(size)

        for i in range(size):
            sum_ = (
                np.dot(A[i, :i], x[:i]) + 
                np.dot(A[i, i+1:], x[i+1:])
            )

            new_x[i] = (b[i] - sum_) / A[i,i]

        x = new_x
    
    return np.round(x, 4)
    