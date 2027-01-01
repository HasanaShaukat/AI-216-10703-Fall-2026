from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.pipeline import run_pipeline
print("Pipeline run completed. Three plots are saved in outputs/.")
print(run_pipeline())
