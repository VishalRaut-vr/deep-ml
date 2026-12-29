import numpy as np

def to_categorical(x, n_col=None):
    # Your code here

    if n_col is None:
        n_col = np.max(x) + 1

    output = np.zeros((len(x), n_col))

    for i, value in enumerate(x):
        output[i, value] = 1

    return output
    