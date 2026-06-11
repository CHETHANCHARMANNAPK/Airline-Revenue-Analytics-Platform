"""
run.py — One-command launcher: runs ETL pipeline then starts Streamlit dashboard
"""

import subprocess
import sys
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def banner(text: str):
    width = 60
    print("\n" + "=" * width)
    print(f"  [FLIGHT] {text}")
    print("=" * width)


def run_step(label: str, module: str):
    banner(label)
    result = subprocess.run(
        [sys.executable, "-m", module],
        cwd=str(BASE_DIR),
        capture_output=False,
    )
    if result.returncode != 0:
        print(f"\n[ERROR] Step failed: {label}")
        sys.exit(result.returncode)
    print(f"[OK] {label} - done")


def is_db_populated() -> bool:
    """Return True if revenue_summary already has data (ETL was already run)."""
    try:
        sys.path.insert(0, str(BASE_DIR))
        from database.db_connect import execute_query
        count = execute_query("SELECT COUNT(*) AS n FROM revenue_summary").iloc[0]["n"]
        return int(count) > 0
    except Exception:
        return False


def kill_existing_streamlit():
    """Kill any python process running streamlit to avoid DB lock conflicts."""
    try:
        if os.name == "nt":
            result = subprocess.run(
                ["powershell", "-Command",
                 "Get-CimInstance Win32_Process -Filter \"name = 'python.exe'\" | "
                 "Where-Object { $_.CommandLine -like '*streamlit*' } | "
                 "Select-Object -ExpandProperty ProcessId"],
                capture_output=True, text=True
            )
            for pid_str in result.stdout.strip().splitlines():
                pid_str = pid_str.strip()
                if pid_str.isdigit():
                    subprocess.run(["taskkill", "/F", "/PID", pid_str],
                                   capture_output=True)
                    print(f"[INFO] Stopped existing Streamlit process (PID {pid_str})")
    except Exception as e:
        print(f"[WARN] Could not stop existing Streamlit: {e}")


def main():
    banner("Airline Revenue Analytics Platform")
    print("  Starting full pipeline + dashboard...\n")

    # 1. Generate sample data if raw CSVs don't exist
    flights_csv = BASE_DIR / "data" / "raw" / "flights.csv"
    if not flights_csv.exists():
        banner("Generating synthetic sample data")
        result = subprocess.run(
            [sys.executable, str(BASE_DIR / "data" / "sample" / "generate_sample_data.py")],
            cwd=str(BASE_DIR),
        )
        if result.returncode != 0:
            print("[ERROR] Data generation failed")
            sys.exit(1)
        print("[OK] Sample data generated")
    else:
        print("[INFO] Raw CSVs already exist - skipping data generation")

    # 2. Run ETL pipeline only if DB is empty
    if is_db_populated():
        print("[INFO] Database already populated — skipping ETL pipeline")
        print("[INFO] To force re-run: delete database/airline_revenue.db and re-run")
    else:
        run_step("Running ETL Pipeline", "etl.pipeline")

    # 3. Kill any existing Streamlit instance to avoid DB lock conflicts
    kill_existing_streamlit()

    # 4. Launch Streamlit
    banner("Launching Streamlit Dashboard")
    print("  Opening at http://localhost:8501\n")
    args = [
        sys.executable, "-m", "streamlit", "run",
        str(BASE_DIR / "dashboard" / "app.py"),
        "--server.headless", "false",
        "--browser.gatherUsageStats", "false"
    ]
    if os.name == "nt":
        # On Windows, os.execvp does not always replace the process smoothly or keep it active.
        # Use subprocess.run to guarantee execution.
        try:
            subprocess.run(args)
        except KeyboardInterrupt:
            print("\n[INFO] Dashboard stopped by user.")
    else:
        os.execvp(sys.executable, args)


if __name__ == "__main__":
    main()
