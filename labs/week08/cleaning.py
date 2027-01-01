import pandas as pd

ALIASES = {
    "quiet": "quiet", "quiet zone": "quiet",
    "group": "group", "group study": "group",
    "computer": "computer", "computer lab": "computer"
}

def normalize_space_type(value):
    if pd.isna(value):
        return pd.NA
    key = " ".join(str(value).strip().lower().split())
    return ALIASES.get(key, pd.NA)

def audit_duplicates(df):
    exact_mask = df.duplicated(keep="first")
    exact_duplicates = df.loc[exact_mask].copy()
    no_exact = df.loc[~exact_mask].copy()
    conflict_ids = []
    for oid, group in no_exact.groupby("observation_id", dropna=False):
        if len(group) > 1:
            # Any differing field across rows with the same logical ID is a key conflict.
            if len(group.drop_duplicates()) > 1:
                conflict_ids.append(oid)
    conflict_rows = no_exact[no_exact["observation_id"].isin(conflict_ids)].copy()
    keep_first = no_exact.drop_duplicates(subset=["observation_id"], keep="first").copy()
    return exact_duplicates, conflict_rows, keep_first

def clean_types(df):
    out = df.copy()
    out["space_type"] = out["space_type"].map(normalize_space_type).astype("string")
    return out
