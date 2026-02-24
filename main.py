# ============================================================
#  main.py — EDA Pipeline Entry Point
#  Task 2: Exploratory Data Analysis
# ============================================================

import os
import sys
import logging
import pandas as pd
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.questions  import DataQuestions
from src.structure  import DataStructure
from src.trends     import TrendsAnalyzer
from src.hypotheses import HypothesisTester
from src.issues     import DataIssueDetector
from src.visualizer import EDAVisualizer
from src.reporter   import EDAReporter

DATA_PATH = os.path.join(os.path.dirname(__file__), "data", "books_cleaned.csv")
LOG_PATH  = os.path.join(os.path.dirname(__file__), "output", "eda.log")


def setup_logging():
    os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s — %(message)s",
        handlers=[
            logging.FileHandler(LOG_PATH),
            logging.StreamHandler(sys.stdout),
        ],
    )


def run_eda():
    setup_logging()
    logger = logging.getLogger("main")
    start  = datetime.now()

    print("\n" + "=" * 60)
    print("  TASK 2: EXPLORATORY DATA ANALYSIS (EDA)")
    print("=" * 60)

    # ── Load data ─────────────────────────────────────────────
    logger.info(f"Loading dataset: {DATA_PATH}")
    df = pd.read_csv(DATA_PATH)
    logger.info(f"Loaded {len(df)} rows × {len(df.columns)} columns")

    # ── STEP 1: Meaningful questions ─────────────────────────
    DataQuestions().display()

    # ── STEP 2: Explore structure ────────────────────────────
    structure = DataStructure(df).explore()

    # ── STEP 3: Trends, patterns & anomalies ─────────────────
    trends = TrendsAnalyzer(df).analyze()

    # ── STEP 4: Hypothesis testing ───────────────────────────
    hypotheses = HypothesisTester(df).test_all()

    # ── STEP 5: Detect data issues ───────────────────────────
    issues = DataIssueDetector(df).detect_all()

    # ── STEP 6: Visualisations ───────────────────────────────
    print("\n  📊 Generating charts...")
    charts = EDAVisualizer(df).plot_all()

    # ── STEP 7: Report ────────────────────────────────────────
    report = EDAReporter().generate(structure, trends, hypotheses, issues)

    # ── Done ──────────────────────────────────────────────────
    elapsed = (datetime.now() - start).seconds
    print("\n" + "=" * 60)
    print("  EDA COMPLETE ✅")
    print(f"  Time taken : {elapsed}s")
    print(f"\n  📁 Output files:")
    for c in charts:
        print(f"     {os.path.relpath(c)}")
    print(f"     {os.path.relpath(report)}")
    print(f"     output/eda.log")
    print("=" * 60)


if __name__ == "__main__":
    run_eda()
