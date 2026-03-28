
from read_data import read_data
from model import CodeModel
from learning import learn
from inference import find_best_code
from confusion_matrix import get_confusion_matrix
from metrics import calculate_accuracy, calculate_macro_f1
def main(filename, iterations, read_data, model_maker, learn, find_best_code, get_confusion_matrix, calculate_accuracy, calculate_macro_f1):
    """Trains and evaluates a model on some read_data

    Keyword arguments:
    filename -- a string, the location of a json file containing data
    iterations -- an integer, the number of iterations of training to do
    read_data -- a function, as defined in the Data question
    model_maker -- a class, as defined in the Model question
    learn -- a function, as defined in the Learning question
    find_best_code -- a function, as defined in the Inference question
    get_confusion_matrix -- a function, as defined in the Confusion Matrix question
    calculate_accuracy -- a function, as defined in the Evaluation Metrics question
    calculate_macro_f1 -- a function, as defined in the Evaluation Metrics question
    """
    data, labels = read_data(filename)
    training_data = data["train"]
    dev_data = data["dev"]
    test_data = data["test"]
    my_model = model_maker(labels, training_data)
    dev_scores = []
    for i in range(iterations):
        dev_dict = {}
        for question, label in training_data:
            learn(question, label,my_model,find_best_code)
        dev_confusion_matrix = get_confusion_matrix(dev_data,my_model,find_best_code)
        dev_dict["accuracy"] = calculate_accuracy(dev_confusion_matrix, labels)
        dev_dict["macro-f1"] = calculate_macro_f1(dev_confusion_matrix,labels)
        dev_scores.append(dev_dict)
    test_score = {}
    test_confusion_matrix = get_confusion_matrix(test_data,my_model,find_best_code)
    test_score["accuracy"] = calculate_accuracy(test_confusion_matrix, labels)
    test_score["macro-f1"] = calculate_macro_f1(test_confusion_matrix,labels)
    return dev_scores, test_score

dev_scores, test_score = main("data.json", 11, read_data, CodeModel, learn, find_best_code,get_confusion_matrix, calculate_accuracy, calculate_macro_f1 )

print("dev scores: \n",dev_scores)

print("\n\n test scores: \n",test_score)

