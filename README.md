# Natural Language to SQL Classifier

This project implements a simple multiclass perceptron that maps English course-related questions to one of many predefined SQL queries. It trains on paraphrased question/SQL pairs, evaluates on development and test splits, and reports accuracy and macro-F1.

## What The Project Does

- Reads a JSON dataset of natural-language questions paired with SQL queries.
- Treats each unique SQL query as a class label.
- Uses bag-of-words style `(token, SQL)` features with perceptron updates.
- Evaluates predictions with a confusion matrix, accuracy, and macro-F1.

## Repository Structure

- [`main.py`]: runs training and evaluation.
- [`read_data.py`]: loads the dataset and builds train/dev/test splits.
- [`model.py`]: defines the `CodeModel` and feature scoring logic.
- [`learning.py`]: performs perceptron updates.
- [`inference.py`]: predicts the highest-scoring SQL query.
- [`confusion_matrix.py`]: builds confusion matrices for evaluation.
- [`metrics.py`]: computes accuracy, precision, recall, and macro-F1.
- [`data.json`]: dataset used for training and evaluation.

## Dataset Summary

The included dataset contains:

- `3431` total examples
- `2629` training examples
- `229` development examples
- `573` test examples
- `204` distinct SQL queries / labels

Each record in [`data.json`] has this shape:

```json
{
  "data": "train",
  "question": "Can undergrads take 595 ?",
  "sql": "SELECT DISTINCT ..."
}
```

## How It Works

1. `read_data` groups examples by split and collects all unique SQL labels.
2. `CodeModel` creates token-level features of the form `(word, label)`.
3. `find_best_code` scores every possible SQL label for a question and selects the highest-scoring one.
4. `learn` applies a perceptron update:
   - increase weights for the correct SQL label
   - decrease weights for the incorrect predicted label
5. `main` trains for a fixed number of iterations and evaluates on dev/test sets.

## Setup

This project uses only the Python standard library.

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
python3 main.py
```

## Example Output

Running [`main.py`] in the current repo produced:

```text
dev scores:
[{'accuracy': 0.2751, 'macro-f1': 0.5181}, ..., {'accuracy': 0.9258, 'macro-f1': 0.9374}]

test scores:
{'accuracy': 0.8761, 'macro-f1': 0.8490}
```

These values come from 11 training iterations over the provided dataset.

## Notes And Limitations

- The model is intentionally simple and uses whitespace tokenization only.
- It performs multiclass classification over known SQL templates rather than generating new SQL.
- Runtime grows with the number of labels because every prediction scores all possible SQL queries.
- The current code is coursework-style and prioritizes clarity over production packaging.

