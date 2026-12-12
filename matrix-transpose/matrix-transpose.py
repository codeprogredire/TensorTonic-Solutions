import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    A = np.array(A)
    N,M = A.shape
    ans = np.zeros((M,N))

    for i in range(N):
        for j in range(M):
            ans[j,i] = A[i,j]

    return ans
