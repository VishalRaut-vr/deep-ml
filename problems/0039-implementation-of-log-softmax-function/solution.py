import numpy as np

def log_softmax(scores: np.ndarray) -> np.ndarray:
    # Your code here
 
    #Why do we need A_max? We need it to stabilize the exponential calculation and prevent numerical overflow.

    score_max = np.max(scores)

    new_score = scores - score_max
    
    # calculate new scores 
    exp_score = np.exp(new_score)

    # calculate sum of new_score
    total_score = np.sum(exp_score)

    # log of total_score
    log_score = np.log(total_score)

    # ans is new_score - log_score
    return new_score - log_score


