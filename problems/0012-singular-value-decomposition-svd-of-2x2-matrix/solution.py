import numpy as np

def svd_2x2_singular_values(A: np.ndarray) -> tuple:
    """
    Compute SVD of a 2x2 matrix using one Jacobi rotation.
    
    Args:
        A: A 2x2 numpy array
    
    Returns:
        Tuple (U, S, Vt) where A ≈ U @ diag(S) @ Vt
        - U: 2x2 orthogonal matrix
        - S: length-2 array of singular values
        - Vt: 2x2 orthogonal matrix (transpose of V)
    """
    # Your code here

    B = A.T @ A

    theta = 0.5 * np.arctan2(
        2 * B[0,1],
        B[0,0] - B[1,1]
    )

    cs = np.cos(theta)
    sin = np.sin(theta)

    V = np.array([
        [cs, -sin],
        [sin, cs]
    ])

    B_rot = V.T @ B @ V

    eigenvalues = np.diag(B_rot)

    order = np.argsort(eigenvalues)[::-1]

    eigenvalues = eigenvalues[order]

    V = V[:, order]

    s = np.sqrt(np.maximum(eigenvalues, 0))

    U = (A @ V) / s

    return U, s, V.T
    