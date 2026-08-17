"""Benchmark harness skeleton: submit a ComfyUI workflow, time it, log CSV.

Usage:
    python bench_run.py --provider runpod --runs 3 --host http://<comfyui-host>:8188

Logs one row per run to results/<provider>_<date>.csv:
    provider,run,cold_start_s,wall_clock_s,images,notes
Fill billing figures manually from the provider dashboard after each session.
"""

import argparse
import csv
import json
import time
import urllib.request
from datetime import date
from pathlib import Path

WORKFLOW = Path(__file__).parent.parent / "workflows" / "sdxl_bench_v1.json"
RESULTS = Path(__file__).parent.parent / "results"


def submit_and_wait(host: str, workflow: dict) -> float:
    """Submit the workflow via the ComfyUI API and block until the queue drains.
    Returns wall-clock seconds."""
    start = time.monotonic()
    payload = json.dumps({"prompt": workflow}).encode()
    req = urllib.request.Request(f"{host}/prompt", data=payload,
                                 headers={"Content-Type": "application/json"})
    urllib.request.urlopen(req)

    while True:
        with urllib.request.urlopen(f"{host}/queue") as r:
            q = json.load(r)
        if not q.get("queue_running") and not q.get("queue_pending"):
            break
        time.sleep(2)
    return time.monotonic() - start


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--provider", required=True)
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--host", default="http://127.0.0.1:8188")
    ap.add_argument("--cold-start", type=float, default=0.0,
                    help="Measured seconds from instance start to API reachable (time it manually)")
    args = ap.parse_args()

    workflow = json.loads(WORKFLOW.read_text(encoding="utf-8"))
    RESULTS.mkdir(exist_ok=True)
    out = RESULTS / f"{args.provider}_{date.today():%Y%m%d}.csv"

    with out.open("a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if f.tell() == 0:
            w.writerow(["provider", "run", "cold_start_s", "wall_clock_s", "images", "notes"])
        for i in range(1, args.runs + 1):
            print(f"Run {i}/{args.runs} on {args.provider} ...")
            elapsed = submit_and_wait(args.host, workflow)
            w.writerow([args.provider, i, args.cold_start, round(elapsed, 1), 100, ""])
            print(f"  wall clock: {elapsed:.1f}s")

    print(f"Logged to {out}")


if __name__ == "__main__":
    main()
