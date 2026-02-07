import pandas as pd
import joblib

from sklearn.ensemble import IsolationForest
from ml.feature_engineering import clean_event
from ml.encoding import encode_features


# 1. Load training data
df = pd.read_csv("data/UNSW_NB15_training-set.csv")

X = []

# 2. Build feature vectors (OFFLINE)
for _, row in df.iterrows():
    raw_event = row.to_dict()
    cleaned = clean_event(raw_event)
    vector = encode_features(cleaned)
    X.append(vector)

# 3. Train Isolation Forest
model = IsolationForest(
    n_estimators=100,
    contamination=0.05,  # assume ~5% anomalies
    random_state=42
)

model.fit(X)

# 4. Save model to disk
joblib.dump(model, "ml/anomaly_model.joblib")

print("✅ Anomaly model trained and saved.")