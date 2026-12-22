"""python-learn: Learn Python for data."""

from pathlib import Path

from learn_engine import run

ROOT = Path(__file__).resolve().parent.parent

app = run(ROOT, name="python-learn")

if __name__ == "__main__":
    app()
