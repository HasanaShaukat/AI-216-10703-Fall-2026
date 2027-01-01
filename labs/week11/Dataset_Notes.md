# Dataset Notes — Equipment Inspections

- Dataset file: `Lab11_equipment_inspections.csv`
- Expected shape: 240 rows × 8 columns
- Target: `needs_inspection`
- Class 0: 159 rows
- Class 1: 81 rows
- Exclude `record_id` from model features.
- Exclude `needs_inspection` from X.
- Numeric features: temperature_c, vibration_mm_s, runtime_hours, days_since_service
- Categorical features: site, machine_type
- Missing values should be imputed inside the pipeline.
- Use stratified splitting for independent observations.
- GroupKFold is appropriate when repeated records belong to known machine groups.
- TimeSeriesSplit is appropriate when a reliable chronological order exists.
- The dataset is synthetic and must not be used for operational or safety decisions.
