import torch
import torch.nn.functional as F

def single_neuron_model(features: list[list[float]], labels: list[int], weights: list[float], bias: float) -> tuple[list[float], float]:
    """
    Simulates a single neuron with sigmoid activation for binary classification.
    
    Args:
        features: List of feature vectors (each a list of floats)
        labels: List of true binary labels
        weights: Neuron weights (one per feature)
        bias: Neuron bias term
    
    Returns:
        Tuple of (predicted probabilities rounded to 4 decimal places, MSE rounded to 4 decimal places)
    """
    # Your code here using PyTorch built-ins:
    # - torch.matmul() for linear combination
    # - torch.sigmoid() for activation
    # - torch.nn.functional.mse_loss() for MSE
    

    # Step 1: Convert inputs into tensors
    X = torch.tensor(features, dtype=torch.float32)
    W = torch.tensor(weights, dtype=torch.float32)
    Y = torch.tensor(labels, dtype=torch.float32)
    b = torch.tensor(bias, dtype=torch.float32)

    # Step 2: Calculate weighted sum
    z = torch.matmul(X, W) + b

    # Step 3: Apply sigmoid activation
    probabilities = torch.sigmoid(z)

    # Step 4: Calculate Mean Squared Error
    mse = F.mse_loss(probabilities, Y)

    # Step 5: Convert tensors to Python lists and round
    probabilities = [round(p, 4) for p in probabilities.tolist()]
    mse = round(mse.item(), 4)

    return probabilities, mse
