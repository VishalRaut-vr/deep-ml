import math

def softmax(scores: list[float]) -> list[float]:
    # Your code here
    
    max_score = max(scores)

    exp_score = [math.exp(x-max_score) for x in scores]

    total = sum(exp_score)

    return [x / total for x in exp_score]