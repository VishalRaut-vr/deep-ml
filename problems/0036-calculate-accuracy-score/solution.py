import numpy as np

def accuracy_score(y_true, y_pred):
    # Your code here
    
    correct = (y_true == y_pred)

    correct_count = np.sum(correct)

    accuracy = correct_count / len(y_true)

    return accuracy