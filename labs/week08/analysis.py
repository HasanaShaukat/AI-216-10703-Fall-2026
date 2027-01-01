import pandas as pd

def build_summary(valid):
    by_type = valid.groupby("space_type").agg(
        observations=("observation_id","count"),
        mean_occupied_seats=("occupied_seats","mean"),
        mean_occupancy_rate=("occupancy_rate","mean")
    ).reset_index()
    by_hour = valid.groupby("hour").agg(
        observations=("observation_id","count"),
        mean_occupied_seats=("occupied_seats","mean")
    ).reset_index()
    return by_type, by_hour
