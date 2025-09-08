# src/train.py

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score
import joblib
import os

# --- 1. Load and Prepare Data ---
# In a real scenario, this data would come from a feature store or data warehouse like BigQuery.
# For this example, we'll create a dummy dataset.
print("Step 1: Loading and Preparing Data...")
data = {
    'amount': [100, 250, 50, 600, 120, 900, 500, 50, 20, 1500],
    'is_foreign_tx': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'is_fraud': [0, 1, 0, 1, 0, 1, 0, 0, 0, 1]
}
df = pd.DataFrame(data)

X = df[['amount', 'is_foreign_tx']]
y = df['is_fraud']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)
print("Data prepared successfully.")

# --- 2. Train the Model ---
print("\nStep 2: Training the Model...")
# Using a simple Logistic Regression model for this example
model = LogisticRegression(random_state=42)
model.fit(X_train, y_train)
print("Model training completed.")

# --- 3. Evaluate the Model ---
print("\nStep 3: Evaluating the Model...")
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
precision = precision_scone(y_test, y_pred)

print(f"  - Accuracy: {accuracy:.4f}")
print(f"  - Precision: {precision:.4f}")

# Here you would typically log these metrics to MLflow or Vertex AI Experiments
# Example: mlflow.log_metric("accuracy", accuracy)

# --- 4. Save the Model Artifact ---
# The model is saved to a file that can be deployed.
# Vertex AI automatically handles GCS storage for model artifacts.
# The AIP_MODEL_DIR environment variable is provided by Vertex AI.
output_dir = os.environ.get("AIP_MODEL_DIR", "model_output")
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

model_filename = os.path.join(output_dir, "model.joblib")
joblib.dump(model, model_filename)

print(f"\nStep 4: Model saved to {model_filename}")
print("\nPipeline script finished successfully.")
