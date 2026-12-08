import math

def single_neuron_model(features: list[list[float]], labels: list[int], weights: list[float], bias: float) -> (list[float], float):
    # Your code here
    # step 1: initialize empty list
    probabilities = []

    # Step 2: Loop through each feature vector
    for feature_vector in features:
        # Step 3: Calculate weighted sum
        z = sum(x * w for x, w in zip(feature_vector, weights))+ bias

        # Step 4: Apply sigmoid
        probability = 1 / (1+ math.exp(-z))

        # Step 5: Store probability
        probabilities.append(probability)

    # Step 6: Calculate MSE
    mse = sum(
        (y-p) ** 2 for y, p in zip(labels, probabilities)
    ) / len(labels)

    probabilities = [round(p, 4) for p in probabilities]

    mse = round(mse, 4)


    return probabilities, mse