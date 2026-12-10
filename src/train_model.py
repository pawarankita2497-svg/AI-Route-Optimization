import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# 1. Synthetic Dataset
np.random.seed(42)
n = 1000

data = {
    'distance_km': np.random.uniform(1, 50, n),
    'traffic_level': np.random.choice([1, 2, 3], n),
    'weather': np.random.choice([0, 1], n),
    'package_weight_kg': np.random.uniform(0.5, 20, n),
    'delivery_hour': np.random.randint(8, 22, n),
    'num_stops': np.random.randint(1, 10, n)
}
df = pd.DataFrame(data)

failure_prob = (
    (df['distance_km'] / 50 * 0.3) +
    (df['traffic_level'] / 3 * 0.3) +
    (df['weather'] * 0.25) +
    (df['package_weight_kg'] / 20 * 0.15)
)
df['delivery_failed'] = (np.random.rand(n) < failure_prob).astype(int)

print("Dataset ban gaya!")
print(df.head())
print(f"Total: {len(df)}, Failed: {df['delivery_failed'].sum()}")
df.to_csv("synthetic_delivery_data.csv", index=False)

# 2. Train Model
X = df.drop('delivery_failed', axis=1)
y = df['delivery_failed']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 3. Evaluate
y_pred = model.predict(X_test)
print(f"\nAccuracy: {accuracy_score(y_test, y_pred):.2f}")
print(classification_report(y_test, y_pred))
print(confusion_matrix(y_test, y_pred))