# Dataset Notes — Lab 10

## Purpose
Synthetic equipment inspection records for practising a supervised binary classification workflow.

## Historical dataset
Expected complete file: `Lab10_equipment_inspections.csv`  
Expected shape: 240 rows × 8 columns.  
Target: `needs_inspection` (0 = not labelled as needing inspection, 1 = labelled as needing inspection).  
Expected class counts: 159 records of class 0 and 81 records of class 1.

## Columns
- `record_id`: identifier; exclude from model features.
- `site`: categorical feature.
- `machine_type`: categorical feature.
- `temperature_c`: numeric feature.
- `vibration_mm_s`: numeric feature.
- `runtime_hours`: numeric feature.
- `days_since_service`: numeric feature.
- `needs_inspection`: binary target.

## Missing values
Expected missing counts: site 4; machine_type 5; temperature_c 12; vibration_mm_s 10; days_since_service 8. Use median imputation for numeric features and most-frequent imputation for categorical features, fitted only on training data.

## New records
`Lab10_new_equipment_readings.csv` has six unlabelled records. It includes previously unseen categories `remote` and `chiller`, and some missing values. Use `OneHotEncoder(handle_unknown="ignore")`. Do not invent target labels or calculate accuracy for these unlabelled records.

## Important data integrity note
The historical table pasted into this chat contains OBS-0035 through OBS-0239, but omits OBS-0001 through OBS-0034 and truncates OBS-0240. A partial CSV is included for reference only; obtain the original full CSV to run the lab correctly.

## Responsible interpretation
This is synthetic teaching data, not evidence for real maintenance or safety decisions.
