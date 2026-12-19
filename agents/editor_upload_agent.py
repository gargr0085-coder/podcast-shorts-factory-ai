#!/usr/bin/env python3
"""
Agent 4: Editor & Upload Scheduler Agent
Runs the FFmpeg 9:16 vertical renderer for a batch and enforces YouTube's
staggered 4-hour publishAt safety window.
"""
import subprocess
import sys
from pathlib import Path

def run(batch_dir: str):
    batch = Path(batch_dir)
    builder = batch / "build_short.py"
    if builder.exists():
        print(f"[EditorAgent] Running {builder}...")
        subprocess.run([sys.executable, str(builder)], check=True)
    else:
        print(f"[EditorAgent] Running factory.py for {batch_dir}...")
        subprocess.run([sys.executable, "factory.py", "--batch", batch_dir], check=True)

if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "batches/vedic_ayurveda_hair"
    run(target)
