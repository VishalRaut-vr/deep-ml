import numpy as np

def pca(data: np.ndarray, k: int) -> np.ndarray:
    """
    Perform PCA and return the top k principal components.
    
    Args:
        data: Input array of shape (n_samples, n_features)
        k: Number of principal components to return
    
    Returns:
        Principal components of shape (n_features, k), rounded to 4 decimals.
        Each eigenvector's sign is fixed so its first non-zero element is positive.
    """
    # Your code here
    mean = np.mean(data, axis = 0)
    std = np.std(data, axis = 0)

    std_data = (data-mean)/ std

    cov_matrix = np.cov(std_data, rowvar=False)

    eigenvalues, eigenvectors = np.linalg.eigh(cov_matrix)

    order = np.argsort(eigenvalues)[::-1]
    eigenvectors = eigenvectors[:, order]

    principal_comp = eigenvectors[:, :k].copy()

    for i in range(k):
        non_zero = np.where(
            np.abs(principal_comp[:, i]) > 1e-10
        )[0]

        if len(non_zero) > 0:
            first = non_zero[0]

            if principal_comp[first, i] < 0:
                principal_comp[:, i] *= -1
        
    return principal_comp
