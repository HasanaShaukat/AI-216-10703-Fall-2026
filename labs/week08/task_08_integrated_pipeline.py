from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.pipeline import run_pipeline
if __name__ == "__main__":
    result = run_pipeline()
    print("Week 08 pipeline completed.")
    for key, value in result.items():
        print(f"{key}: {value}")
