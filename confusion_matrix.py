# This is the function you need to implement
def create_matrix(labels):
    confusion_matrix = {}
    for label in labels:
        for label_2 in labels:
            confusion_matrix[(label,label_2)] = 0
    return confusion_matrix


def get_confusion_matrix(eval_data, model, find_best_code):
    """Creates a confusion matrix by predicting the SQL for a question and recording how the answer compares with the true answer 

    Keyword arguments:
    eval_data -- a list of tuples containing the English question and the true SQL query
    model -- a CodeModel, as defined in the Model question
    find_best_code -- a function, the one defined the Inference question
    """
    confusion_matrix = create_matrix(model.labels)
    for question, label in eval_data:
        predicted_label = find_best_code(question,model)
        try:
            val = confusion_matrix[(label,predicted_label)]
            confusion_matrix[(label,predicted_label)] =val + 1
        except:
            continue

    return confusion_matrix




