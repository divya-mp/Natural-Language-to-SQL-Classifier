def learn(question, answer, model, find_best_code):
    """Updates a model by predicting the SQL for a question and making a Perceptron update 

    Keyword arguments:
    question -- a string, the English question
    answer -- a string, the correct SQL query for this question 
    model -- a CodeModel, as defined in the Model question
    find_best_code -- a function, the one defined the Inference question
    """
    best_label = find_best_code(question, model)
    if best_label == answer:
        return
    else:
        #correct
        model.update(question, answer, 1)
        model.update(question, best_label, -1)
