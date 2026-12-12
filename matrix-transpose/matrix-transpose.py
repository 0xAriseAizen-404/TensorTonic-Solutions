import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    new_A = [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]
    return np.asarray(new_A)