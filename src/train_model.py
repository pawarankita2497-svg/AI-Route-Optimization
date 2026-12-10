import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Generate 1000 sample delivery records
np.random.seed(42)

data_size = 1000

distance = np.random.randint(1, 101, data_size)
traffic = np.random.randint(1, 5, data_size)
weather = np.random.randint(1, 5, data_size)

# Generate sample delivery outcomes
failure = (
    (distance > 60) |
    ((traffic >= 3) & (weather >= 3))
).astype(int)

df = pd.DataFrame({
    "distance": distance,
    "traffic": traffic,
    "weather": weather,
    "delivery_failed": failure
})

# Select input and output
X = df[["distance", "traffic", "weather"]]
y = df["delivery_failed"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train machine learning model
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# Evaluate model
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

print("Delivery Failure Prediction Model")
print("Total Records:", data_size)
print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))
print("Model Accuracy:", accuracy * 100, "%")
print("\nClassification Report:")
print(classification_report(y_test, predictions))