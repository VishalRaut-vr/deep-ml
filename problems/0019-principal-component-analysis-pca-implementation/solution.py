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
    # Step 1: Calculate mean and standard deviation
    mean = np.mean(data, axis=0)
    std = np.std(data, axis=0)

    # Step 2: Standardize the data
    standardized_data = (data - mean) / std

    # Step 3: Calculate covariance matrix
    cov_matrix = np.cov(standardized_data, rowvar=False)

    # Step 4: Calculate eigenvalues and eigenvectors
    eigenvalues, eigenvectors = np.linalg.eigh(cov_matrix)

    # Step 5: Sort eigenvalues in descending order
    order = np.argsort(eigenvalues)[::-1]
    eigenvectors = eigenvectors[:, order]

    # Step 6: Select the first k eigenvectors
    principal_components = eigenvectors[:, :k].copy()

    # Step 7: Apply sign convention
    for i in range(k):

        nonzero_indices = np.where(
            np.abs(principal_components[:, i]) > 1e-10
        )[0]

        if len(nonzero_indices) > 0:
            first = nonzero_indices[0]

            if principal_components[first, i] < 0:
                principal_components[:, i] *= -1

    # Step 8: Return principal components
    return principal_components
