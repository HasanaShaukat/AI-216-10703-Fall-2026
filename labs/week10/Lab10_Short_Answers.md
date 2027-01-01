# AI-216 — Lab 10 Short Answers

## Task 1 — Features and target
1. The target is the answer the model must learn to predict, so it must not be included in X.
2. An identifier only names a record; it is not a machine measurement.
3. The model would get the answer as an input. This is data leakage and produces misleading results.

## Task 2 — Training and test sets
1. The training set teaches the model patterns.
2. The test set evaluates the trained model on unseen records.
3. Stratification keeps similar class proportions in training and test sets.
4. Repeated tuning on the test set makes it part of model development, so it is no longer a fair final evaluation.

## Task 3 — Baseline
1. `most_frequent` predicts the most common class in the training data for every record.
2. Accuracy can be misleading when one class is more common than the other.
3. A baseline is a simple reference. It shows whether a trained model improves on a basic strategy.

## Task 4 — Numeric logistic regression
1. Imputation fills missing values so the model can process the data.
2. Scaling puts numeric features on comparable ranges and helps logistic regression.
3. Precision measures how many predicted positives are correct. Recall measures how many actual positives are found.
4. A false negative may be more serious because a record that needs inspection could be missed. This is only a teaching scenario, not a real safety decision.

## Task 5 — Preprocessing
1. `ColumnTransformer` applies different preprocessing steps to different columns.
2. `handle_unknown="ignore"` lets the encoder process new categories not seen during training.
3. A Pipeline keeps preprocessing and the model together, making training and prediction consistent.
4. Fitting preprocessing on all data lets information from the test set influence training. This is data leakage.

## Task 6 — Model comparison
1. Use the printed test-set comparison table to identify the model with the best results.
2. Not necessarily. Accuracy and recall measure different things.
3. The cost of false positives and false negatives can differ, so model selection should consider the task and more than one metric.

## Task 7 — New records
1. There is no accuracy score because the new file has no true `needs_inspection` labels.
2. The same fitted pipeline applies the same imputation, scaling, and encoding rules used during training.
3. Changed columns or meanings can cause errors or unreliable predictions.
4. `handle_unknown="ignore"` allows categories such as `remote` and `chiller` to be processed.

## Task 8 — Saving
1. Saving the complete pipeline preserves preprocessing and the classifier together.
2. Incompatible library versions can cause loading errors or different behaviour.
3. Provide feature names and meanings, target meaning, preprocessing details, package versions, training data description, and limitations.

## Reflection questions
- **Feature:** an input used to make a prediction.
- **Target:** the value the model is trying to predict.
- **Train/test split:** training fits the model; testing checks it on unseen data.
- **Stratified split:** preserves approximate class proportions.
- **Baseline:** a simple reference model used for comparison.
- **Precision:** correctness among predicted positives.
- **Recall:** proportion of actual positives found.
- **Accuracy on imbalanced data:** can hide poor performance on the smaller class.
- **SimpleImputer:** fills missing values using a chosen strategy.
- **Scaling:** makes numeric feature ranges comparable for algorithms that are scale-sensitive.
- **One-hot encoding:** represents categories using separate binary columns.
- **ColumnTransformer:** applies different transformations to selected columns.
- **Pipeline:** connects preprocessing and model steps and helps avoid leakage when fitted after splitting.
- **Repeated test tuning:** makes the test score less independent.
- **Evaluation:** measuring performance using labelled test data. **Inference:** generating predictions for new, unlabelled data.
- **Saved model information:** dependencies, feature definitions, target meaning, preprocessing, and limitations.

## Important note
The supplied historical data in the chat starts at OBS-0035 and ends with a truncated OBS-0240 row. OBS-0001 to OBS-0034 are missing. Therefore, the full 240-row CSV cannot be faithfully reconstructed from this paste. Do not use the partial CSV as if it were the complete dataset. Place the original full `Lab10_equipment_inspections.csv` in the project folder before running the script.
