import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# 1. Load the dataset

url = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/pima-indians-diabetes.data.csv"

names = ['preg', 'plas', 'pres', 'skin', 'test', 'mass', 'pedi', 'age', 'class']

df = pd.read_csv(url, names=names)

# 2. Split into Training and Test datasets

X = df.drop('class', axis=1)   # Features
y = df['class']                # Target variable

# Splitting: 80% Training, 20% Testing

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# 3. Train the Model

# GaussianNB assumes features follow normal distribution

model = GaussianNB()

model.fit(X_train, y_train)

# 4. Make Predictions

y_pred = model.predict(X_test)

# --- Model Evaluation ---

print("--- Model Evaluation ---")

print(f"Accuracy Score: {accuracy_score(y_test, y_pred):.2%}")

# --- Classification Report ---

print("\n--- Classification Report ---")

print(classification_report(y_test, y_pred))

# --- Confusion Matrix ---

print("\n--- Confusion Matrix ---")

print(confusion_matrix(y_test, y_pred))

# --- Summarized Training Dataset ---

print("\n--- Summarized Training Dataset (Means by Class) ---")

summary = X_train.groupby(y_train).mean()

print(summary)