#!/usr/bin/env python3
"""
Agent 1: Research & Viral Mining Agent
Scouts trending YouTube podcasts and mystery topics, extracts hook windows,
and outputs ready-to-render manifest.json files.
"""
import json
from pathlib import Path

OPEN_SOURCE_REPOS = [
    "https://github.com/NaufalRizqullah/opensource-clipping",
    "https://github.com/krakonjac300-pixel/podcast-shorts-factory",
    "https://github.com/mehbul/chopify",
    "https://github.com/JeremySNR/cutawan",
]

def status():
    cfg = json.loads(Path("schedule_config.json").read_text(encoding="utf-8"))
    print(f"[ResearchAgent] Active schedules: {len(cfg['schedules'])}")
    for s in cfg["schedules"]:
        print(f"  - {s['slot']} | {s['batch']} ({s['type']})")
    print(f"[ResearchAgent] Scouted repos: {len(OPEN_SOURCE_REPOS)}")

if __name__ == "__main__":
    status()
