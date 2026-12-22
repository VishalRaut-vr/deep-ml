import numpy as np
from typing import List, Tuple

def k_fold_cross_validation(n_samples: int, k: int = 5, shuffle: bool = True) -> List[Tuple[List[int], List[int]]]:
    """
    Generate train/test index splits for k-fold cross-validation.
    
    Args:
        n_samples: Total number of samples in the dataset
        k: Number of folds (default 5)
        shuffle: Whether to shuffle indices before splitting (default True)
    
    Returns:
        List of (train_indices, test_indices) tuples
    """
    # Your code here
    # Step 1: Create indices for all samples
    indices = np.arange(n_samples)

    # Step 2: Shuffle indices if requested
    if shuffle:
        np.random.shuffle(indices)

    # Step 3: Calculate the size of each fold
    fold_sizes = np.full(k, n_samples // k)

    # Distribute remaining samples among the first folds
    fold_sizes[:n_samples % k] += 1

    # Step 4: Create the actual folds
    folds = []
    current = 0

    for fold_size in fold_sizes:
        fold = indices[current:current + fold_size]
        folds.append(fold)
        current += fold_size

    # Step 5: Create training and testing combinations
    splits = []

    for i in range(k):

        # Select one fold for testing
        test_indices = folds[i].tolist()

        # Combine all remaining folds for training
        train_indices = [
            int(index)
            for j, fold in enumerate(folds)
            if j != i
            for index in fold
        ]

        # Store this training-testing combination
        splits.append((train_indices, test_indices))

    return splits