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

    # Step 1: Calculate A transpose multiplied by A
    B = A.T @ A

    # Step 2: Calculate Jacobi rotation angle
    theta = 0.5 * np.arctan2(
        2 * B[0, 1],
        B[0, 0] - B[1, 1]
    )

    # Step 3: Calculate cosine and sine
    c = np.cos(theta)
    s = np.sin(theta)

    # Step 4: Build rotation matrix V
    V = np.array([
        [c, -s],
        [s,  c]
    ])

    # Step 5: Rotate B
    B_rot = V.T @ B @ V

    # Step 6: Extract eigenvalues
    eigenvalues = np.diag(B_rot)

    # Step 7: Sort eigenvalues in descending order
    order = np.argsort(eigenvalues)[::-1]
    eigenvalues = eigenvalues[order]

    # Keep eigenvectors in matching order
    V = V[:, order]

    # Step 8: Calculate singular values
    S = np.sqrt(np.maximum(eigenvalues, 0))

    # Step 9: Calculate U
    U = (A @ V) / S

    return U, S, V.T

