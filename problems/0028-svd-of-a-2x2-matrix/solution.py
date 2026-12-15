import numpy as np

def svd_2x2(A: np.ndarray) -> tuple:
    """
    Compute SVD of a 2x2 matrix.
    
    Args:
        A: 2x2 numpy array
    
    Returns:
        U: 2x2 orthogonal matrix (left singular vectors)
        s: 1D array of singular values
        V: 2x2 matrix (right singular vectors)
    """
    # Your code here
    B = A.T @ A

    theta = 0.5 * np.arctan2(
        2 * B[0,1],
        B[0,0] - B[1,1]
    )

    c = np.cos(theta)
    sn = np.sin(theta)

    V = np.array([
        [c, -sn],
        [sn, c]
    ])

    B_rot = V.T @ B @ V

    eigenvalues = np.diag(B_rot)
    
    order = np.argsort(eigenvalues)[::-1]
    eigenvalues = (eigenvalues[order])

    V = V[:, order]

    s = np.sqrt(np.maximum(eigenvalues, 0))

    U = (A @ V) / s

    return U, s, V.T