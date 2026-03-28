from collections import Counter
class CodeModel:
    def __init__(self, labels, training_data):
        """
        Keyword arguments:
        labels -- a set of strings, each string is one SQL query
        training_data -- a list, each item is a tuple containing a question and an SQL query
        """
        self.labels = labels
        self.training_data = training_data
        self.labels =set()
        self.weights = {}
        for i,j in training_data:
            self.labels.add(j)
            self.weights[(i,j)] = 0


        
    
    def get_features(self, question, label):
        """Produce a list of features for a specific question and label.
        
        Keyword arguments:
        question -- a string, an English question
        label -- a string, an SQL query
        """
        features = []
        for feat in question.split(" "):
            features.append((feat,label.strip()))
        return features

    def get_score(self, question, label):
        """Calculate the model's score for a question, label pair.
        
        Keyword arguments:
        question -- a string, an English question
        label -- a string, an SQL query
        """
        features = self.get_features(question, label)
        score = 0
        for f,l in features:
            if (f,l) in self.weights:
                score += self.weights.get((f,l))
            else:
                self.weights[(f,l)] = 0 
        return score

    def update(self, question, label, change):
        """Modify the model.
        Changes all weights for features for the (question, SQL query) pair by the amount indicated.

        Keyword arguments:
        question -- a string, an English question
        label -- a string, an SQL query
        change -- an integer, how much to change the weights
        """
        features = self.get_features(question, label)
        for tup in features:
            if tup in self.weights:
                self.weights[tup] += change
        return

