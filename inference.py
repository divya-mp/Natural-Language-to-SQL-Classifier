def find_best_code(question, model):
    """Predicts the SQL for a question by using a model to try all possible labels.

    Keyword arguments:
    question -- a string, the English question
    model -- a CodeModel, as defined in the Model question
    """
    score = float('-inf')
    label = []
    for cur_label in model.labels:
        cur_score = model.get_score(question,cur_label)
        if score < cur_score:
            score = cur_score
            label = [cur_label]
        elif score == cur_score:
            label.append(cur_label)
    label.sort()
    return label[0]
