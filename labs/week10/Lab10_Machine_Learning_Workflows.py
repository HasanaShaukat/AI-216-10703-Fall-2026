import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.dummy import DummyClassifier
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import (
    accuracy_score, confusion_matrix, classification_report,
    precision_score, recall_score, f1_score
)

# IMPORTANT:
# Put the COMPLETE original Lab10_equipment_inspections.csv in this folder.
# The supplied chat paste omitted OBS-0001 to OBS-0034 and truncated OBS-0240.
df = pd.read_csv("Lab10_equipment_inspections.csv")

print("DATASET INSPECTION")
print(df.head())
print("Shape:", df.shape)
df.info()
print("Missing values:\\n", df.isna().sum())
print("Target counts:\\n", df["needs_inspection"].value_counts())

# Task 1: features and target
X = df.drop(columns=["needs_inspection", "record_id"])
y = df["needs_inspection"]
print("Feature shape:", X.shape, "Target shape:", y.shape)

# Task 2: train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)
print("Train:", X_train.shape, "Test:", X_test.shape)
print("Train class proportions:\\n", y_train.value_counts(normalize=True))
print("Test class proportions:\\n", y_test.value_counts(normalize=True))

# Task 3: baseline
baseline = DummyClassifier(strategy="most_frequent")
baseline.fit(X_train, y_train)
baseline_pred = baseline.predict(X_test)
print("Baseline accuracy:", accuracy_score(y_test, baseline_pred))
print("Baseline confusion matrix:\\n", confusion_matrix(y_test, baseline_pred))

# Task 4: numeric-only logistic regression
numeric_features = ["temperature_c", "vibration_mm_s", "runtime_hours", "days_since_service"]
numeric_model = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler()),
    ("model", LogisticRegression(max_iter=1000))
])
numeric_model.fit(X_train[numeric_features], y_train)
numeric_pred = numeric_model.predict(X_test[numeric_features])
print("Numeric logistic accuracy:", accuracy_score(y_test, numeric_pred))
print(confusion_matrix(y_test, numeric_pred))
print(classification_report(y_test, numeric_pred, zero_division=0))

# Task 5: full preprocessing + logistic regression
categorical_features = ["site", "machine_type"]
numeric_preprocessor = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])
categorical_preprocessor = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])
preprocessor = ColumnTransformer([
    ("numeric", numeric_preprocessor, numeric_features),
    ("categorical", categorical_preprocessor, categorical_features)
])
model_pipeline = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression(max_iter=1000))
])
model_pipeline.fit(X_train, y_train)
logistic_pred = model_pipeline.predict(X_test)
print("Full logistic accuracy:", accuracy_score(y_test, logistic_pred))
print(confusion_matrix(y_test, logistic_pred))
print(classification_report(y_test, logistic_pred, zero_division=0))

# Task 6: decision tree
tree_pipeline = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", DecisionTreeClassifier(max_depth=4, random_state=42))
])
tree_pipeline.fit(X_train, y_train)
tree_pred = tree_pipeline.predict(X_test)
print("Decision tree accuracy:", accuracy_score(y_test, tree_pred))
print(confusion_matrix(y_test, tree_pred))
print(classification_report(y_test, tree_pred, zero_division=0))

def get_metrics(name, actual, predicted):
    return {
        "Model": name,
        "Accuracy": accuracy_score(actual, predicted),
        "Precision (class 1)": precision_score(actual, predicted, zero_division=0),
        "Recall (class 1)": recall_score(actual, predicted, zero_division=0),
        "F1-score (class 1)": f1_score(actual, predicted, zero_division=0)
    }

comparison = pd.DataFrame([
    get_metrics("Baseline", y_test, baseline_pred),
    get_metrics("Logistic regression", y_test, logistic_pred),
    get_metrics("Decision tree", y_test, tree_pred)
])
print("MODEL COMPARISON\\n", comparison)
comparison.to_csv("Lab10_model_comparison.csv", index=False)

# Task 7: predictions for unlabelled new records
new_data = pd.read_csv("Lab10_new_equipment_readings.csv")
new_X = new_data.drop(columns=["record_id"])
new_predictions = model_pipeline.predict(new_X)
results = new_data[["record_id"]].copy()
results["predicted_needs_inspection"] = new_predictions
print("NEW RECORD PREDICTIONS\\n", results)
results.to_csv("Lab10_new_predictions.csv", index=False)

# Task 8: save and reload complete pipeline
joblib.dump(model_pipeline, "equipment_inspection_pipeline.joblib")
loaded_pipeline = joblib.load("equipment_inspection_pipeline.joblib")
print("Predictions after reload:", loaded_pipeline.predict(new_X))
print("Saved complete pipeline successfully.")
print("Reminder: synthetic educational data only; not a real maintenance decision.")
