# Dataset Notes

The supplied CSV is a synthetic teaching fixture for AI-216 Lab 08. It is not collected from real students, rooms, devices, people, or campus buildings. Values are illustrative.

The dataset describes hypothetical study-space observations: space category, date, hour, occupied seats, capacity, noise, and temperature. Keep `observation_id` as text. Repeated `space_id` values are expected because a space is observed repeatedly.

Approved canonical `space_type` labels are `quiet`, `group`, and `computer`. Missing noise and temperature measurements may remain missing. Occupancy is required. Valid ranges: hour 0–23, positive capacity, occupancy 0–capacity, noise 20–100 when present, temperature 15–40 when present.

Source is preserved unchanged. `N/A` and blank optional measurement cells are treated as missing. Unparseable non-missing numeric values must be flagged.
