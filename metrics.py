# These are the functions you need to implement
# import ast

def calculate_accuracy(confusion_matrix, labels):
    """Returns the accuracy based on the contents of a confusion matrix

    Keyword arguments:
    confusion_matrix -- a dictionary, as defined in the Confusion Matrix question
    labels -- a set of strings, all the possible labels
    """
    tp = 0
    total = 0
    for ans, guess in confusion_matrix:
        if ans == guess:
            tp+=confusion_matrix.get((ans,guess),0)
        total+=confusion_matrix.get((ans,guess),0)
    try:
        accuracy = tp/total
    except ZeroDivisionError:
        accuracy = 1.0

    return accuracy

def calculate_precision(confusion_matrix, labels):
    """Returns a dict containing the precision for each label based on the contents of a confusion matrix

    Keyword arguments:
    confusion_matrix -- a dictionary, as defined in the Confusion Matrix question
    labels -- a set of strings, all the possible labels
    """
    precision_dictionary ={}
    for l in labels:
        fp = 0
        tp = 0
        for ans, guess in confusion_matrix:
            if guess == l and ans != guess:
                fp += confusion_matrix.get((ans,guess),0)
            elif guess == l:
                tp+=confusion_matrix.get((ans,guess),0)
        try:
            precision_dictionary[l] = tp/(tp+fp)
        except ZeroDivisionError:
            precision_dictionary[l] = 1.0

    
    return precision_dictionary

def calculate_recall(confusion_matrix, labels):
    """Returns a dict containing the recall for each label based on the contents of a confusion matrix

    Keyword arguments:
    confusion_matrix -- a dictionary, as defined in the Confusion Matrix question
    labels -- a set of strings, all the possible labels
    """
    recall_dictionary ={}
    for l in labels:
        fn = 0
        tp = 0
        for ans, guess in confusion_matrix:
            if ans == l and ans != guess:
                fn += confusion_matrix.get((ans,guess),0)
            elif ans == l:
                tp+=confusion_matrix.get((ans,guess),0)
        try:
            recall_dictionary[l] = tp/(tp+fn)
        except ZeroDivisionError:
            recall_dictionary[l] = 1.0

    return recall_dictionary

def calculate_macro_f1(confusion_matrix, labels):
    """Returns the Macro F-Score based on the contents of a confusion matrix

    Keyword arguments:
    confusion_matrix -- a dictionary, as defined in the Confusion Matrix question
    labels -- a set of strings, all the possible labels
    """
    recall_dictionary = calculate_recall(confusion_matrix, labels)
    precision_dictionary = calculate_precision(confusion_matrix, labels)
    macro_f1 = 0
    for l in labels:
        try:
            macro_f1 += (2*precision_dictionary[l]*recall_dictionary[l])/(precision_dictionary[l] + recall_dictionary[l])
        except ZeroDivisionError:
            macro_f1+=1.0
    return macro_f1/len(labels)



