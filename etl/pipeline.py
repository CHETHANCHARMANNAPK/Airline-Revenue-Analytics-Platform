"""
etl/pipeline.py — Master ETL runner: ingest → transform → aggregate
"""

import sys
import logging
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

logging.basicConfig(level=logging.INFO, format="%(asctime)s  %(levelname)s  %(message)s")
log = logging.getLogger(__name__)


def run():
    t0 = time.time()
    log.info("=" * 55)
    log.info("  [FLIGHT] Airline Revenue Analytics - ETL Pipeline")
    log.info("=" * 55)

    # Step 1: Ingest
    log.info("\n[1/3] INGEST")
    from etl.ingest import ingest_all
    ingest_all(truncate=True)

    # Step 2: Transform
    log.info("\n[2/3] TRANSFORM")
    from etl.transform import run as transform_run
    transform_run()

    # Step 3: Aggregate
    log.info("\n[3/3] AGGREGATE")
    from etl.aggregate import run as aggregate_run
    aggregate_run()

    elapsed = time.time() - t0
    log.info(f"\n[OK] Pipeline complete in {elapsed:.1f}s")


if __name__ == "__main__":
    run()
