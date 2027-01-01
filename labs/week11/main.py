"""
AI-216 Lab 11 — Model Evaluation & Validation
Dataset: data/Lab11_equipment_inspections.csv

Run from this folder:
    python main.py
"""

from pathlib import Path

import numpy as np
import pandas as pd

from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    balanced_accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    make_scorer,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import StratifiedKFold, cross_validate, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier


RANDOM_STATE = 42
TARGET = "needs_inspection"
ID_COLUMN = "record_id"
DATA_PATH = Path(__file__).parent / "data" / "Lab11_equipment_inspections.csv"


class FeatureEngineer(BaseEstimator, TransformerMixin):
    """Add simple numeric features without changing the original columns."""

    def fit(self, X, y=None):
        return self

    def transform(self, X):
        X_new = X.copy()
        X_new["temperature_vibration"] = (
            X_new["temperature_c"] * X_new["vibration_mm_s"]
        )
        X_new["runtime_per_service_day"] = (
            X_new["runtime_hours"] / (X_new["days_since_service"] + 1)
        )
        return X_new


def load_and_audit_data():
    """Load the CSV, display an audit, and separate features from target."""
    df = pd.read_csv(DATA_PATH)

    print("\n========== TASK 1: DATA AUDIT ==========")
    print("Dataset shape:", df.shape)
    print("\nFirst five rows:\n", df.head())
    print("\nData types:\n", df.dtypes)
    print("\nMissing values:\n", df.isnull().sum())
    print("\nTarget counts:\n", df[TARGET].value_counts().sort_index())

    X = df.drop(columns=[TARGET, ID_COLUMN])
    y = df[TARGET]

    return X, y


def build_preprocessor(X_train):
    """Create numeric and categorical preprocessing pipelines."""
    numeric_features = X_train.select_dtypes(include=["number"]).columns.tolist()
    categorical_features = X_train.select_dtypes(
        include=["object", "category", "bool"]
    ).columns.tolist()

    numeric_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )

    categorical_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore")),
        ]
    )

    preprocessor = ColumnTransformer(
        transformers=[
            ("numeric", numeric_pipeline, numeric_features),
            ("categorical", categorical_pipeline, categorical_features),
        ]
    )
    return preprocessor


def build_candidate_models(preprocessor):
    """Build baseline and candidate workflows."""
    models = {
        "Dummy Classifier": Pipeline(
            [
                ("preprocessor", preprocessor),
                ("classifier", DummyClassifier(strategy="most_frequent")),
            ]
        ),
        "Logistic Regression": Pipeline(
            [
                ("preprocessor", preprocessor),
                ("classifier", LogisticRegression(max_iter=1000)),
            ]
        ),
        "Decision Tree": Pipeline(
            [
                ("preprocessor", preprocessor),
                (
                    "classifier",
                    DecisionTreeClassifier(max_depth=3, random_state=RANDOM_STATE),
                ),
            ]
        ),
        "Random Forest": Pipeline(
            [
                ("preprocessor", preprocessor),
                (
                    "classifier",
                    RandomForestClassifier(
                        n_estimators=200,
                        random_state=RANDOM_STATE,
                        n_jobs=-1,
                    ),
                ),
            ]
        ),
    }
    return models


def compare_with_cross_validation(candidate_models, X_train, y_train):
    """Evaluate all workflows on identical stratified CV folds."""
    cv = StratifiedKFold(
        n_splits=5, shuffle=True, random_state=RANDOM_STATE
    )

    scoring = {
        "recall": make_scorer(recall_score, zero_division=0),
        "precision": make_scorer(precision_score, zero_division=0),
        "f1": make_scorer(f1_score, zero_division=0),
        "balanced_accuracy": "balanced_accuracy",
        "roc_auc": "roc_auc",
    }

    results = {}
    rows = []

    print("\n========== CROSS-VALIDATION RESULTS ==========")
    for name, model in candidate_models.items():
        scores = cross_validate(
            model,
            X_train,
            y_train,
            cv=cv,
            scoring=scoring,
            return_train_score=True,
            n_jobs=-1,
        )
        results[name] = scores

        row = {"Model": name}
        for metric in scoring:
            values = scores[f"test_{metric}"]
            row[f"{metric}_mean"] = values.mean()
            row[f"{metric}_std"] = values.std()
        rows.append(row)

    summary = pd.DataFrame(rows).set_index("Model")
    print(summary.round(4))
    return summary


def main():
    # Task 1 — Load and audit data.
    X, y = load_and_audit_data()

    # Task 4 — Split once. Test data remains untouched until final evaluation.
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=RANDOM_STATE,
        stratify=y,
    )

    print("\nTraining rows:", len(X_train))
    print("Testing rows:", len(X_test))

    # Tasks 3 and 5 — Build and compare initial candidate models.
    preprocessor = build_preprocessor(X_train)
    candidate_models = build_candidate_models(preprocessor)
    cv_summary = compare_with_cross_validation(
        candidate_models, X_train, y_train
    )

    # Task 6 — Feature engineering. The transformer is inside the pipeline,
    # so it is fitted/applied separately within each CV training fold.
    engineered_preprocessor = build_preprocessor(
        FeatureEngineer().fit_transform(X_train)
    )
    engineered_model = Pipeline(
        [
            ("feature_engineering", FeatureEngineer()),
            ("preprocessor", engineered_preprocessor),
            (
                "classifier",
                RandomForestClassifier(
                    n_estimators=200,
                    random_state=RANDOM_STATE,
                    n_jobs=-1,
                ),
            ),
        ]
    )

    # Task 7 — Feature selection is also inside the pipeline to avoid leakage.
    selected_model = Pipeline(
        [
            ("preprocessor", preprocessor),
            ("feature_selection", SelectKBest(score_func=f_classif, k=5)),
            (
                "classifier",
                LogisticRegression(max_iter=1000),
            ),
        ]
    )

    extra_models = {
        "Engineered Random Forest": engineered_model,
        "Selected Features Logistic Regression": selected_model,
    }
    extra_summary = compare_with_cross_validation(
        extra_models, X_train, y_train
    )

    # Task 8 — Combine CV evidence and choose the highest mean F1 workflow.
    all_models = {**candidate_models, **extra_models}
    all_summary = pd.concat([cv_summary, extra_summary])
    best_name = all_summary["f1_mean"].idxmax()
    best_model = all_models[best_name]

    print("\n========== MODEL SELECTION ==========")
    print("Selected model:", best_name)
    print("Reason: highest mean F1-score in 5-fold cross-validation.")

    # Task 9 — Fit the selected workflow using training data only.
    best_model.fit(X_train, y_train)

    # Task 10 — Use the independent test set once for final evaluation.
    y_pred = best_model.predict(X_test)
    y_prob = best_model.predict_proba(X_test)[:, 1]

    print("\n========== FINAL TEST RESULTS ==========")
    print("Precision:", round(precision_score(y_test, y_pred, zero_division=0), 4))
    print("Recall:", round(recall_score(y_test, y_pred, zero_division=0), 4))
    print("F1-score:", round(f1_score(y_test, y_pred, zero_division=0), 4))
    print(
        "Balanced Accuracy:",
        round(balanced_accuracy_score(y_test, y_pred), 4),
    )
    print("ROC-AUC:", round(roc_auc_score(y_test, y_prob), 4))

    print("\nConfusion Matrix:\n", confusion_matrix(y_test, y_pred))
    print("\nClassification Report:\n", classification_report(
        y_test, y_pred, zero_division=0
    ))

    print("\n========== VALIDATION DISCUSSION ==========")
    print(
        "StratifiedKFold preserves class proportions in each fold. "
        "GroupKFold is more suitable when several records belong to the "
        "same machine/group, because records from one group should not be "
        "split between training and validation. TimeSeriesSplit is more "
        "suitable when observations have a reliable time order and the goal "
        "is to predict future observations from past observations."
    )
    print(
        "\nNote: This is synthetic educational data. Results must not be "
        "used for real equipment-maintenance or safety decisions."
    )


if __name__ == "__main__":
    main()
