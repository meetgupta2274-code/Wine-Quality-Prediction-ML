import numpy as np
import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score


# Load dataset
data = pd.read_csv("dataset/winequality-red.csv")

# Features and labels
X = data.drop("quality", axis=1)
Y = data["quality"].apply(lambda y: 1 if y >= 7 else 0)

# Train test split
X_train, X_test, Y_train, Y_test = train_test_split(
    X, Y, test_size=0.2, random_state=3
)

# Model
model = RandomForestClassifier()

# Train
model.fit(X_train, Y_train)

# Evaluation
predictions = model.predict(X_test)
accuracy = accuracy_score(Y_test, predictions)

print("Model Accuracy:", accuracy)

# Save model
with open("models/model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model saved successfully!")