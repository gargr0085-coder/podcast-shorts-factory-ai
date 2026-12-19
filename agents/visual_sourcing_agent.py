#!/usr/bin/env python3
"""
Agent 2: Visual Sourcing Agent
Pulls strictly real-life video/photo assets from open-source / free providers
(Pexels, Pixabay, Unsplash via CharlesPikachu/imagedl blueprint) for every scene in manifest.json.
"""
import json
import os
import urllib.parse
import urllib.request
from pathlib import Path

def fetch_pexels_video(query: str, out_path: Path, api_key: str) -> bool:
    url = f"https://api.pexels.com/videos/search?query={urllib.parse.quote(query)}&orientation=portrait&per_page=1"
    req = urllib.request.Request(url, headers={"Authorization": api_key, "User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode())
    videos = data.get("videos", [])
    if not videos:
        return False
    files = sorted(videos[0].get("video_files", []), key=lambda x: x.get("height", 0), reverse=True)
    if not files:
        return False
    dl_url = files[0]["link"]
    urllib.request.urlretrieve(dl_url, out_path)
    return True

def run(batch_dir: str):
    batch = Path(batch_dir)
    manifest = json.loads((batch / "manifest.json").read_text(encoding="utf-8"))
    clips_dir = batch / "clips"
    clips_dir.mkdir(parents=True, exist_ok=True)
    api_key = os.getenv("PEXELS_API_KEY", "").strip()
    for scene in manifest.get("scenes", []):
        out = clips_dir / f"{scene['id']}.mp4"
        if out.exists():
            print(f"[VisualAgent] Cached: {out.name}")
            continue
        if not api_key:
            print(f"[VisualAgent] No PEXELS_API_KEY set. Search link for {scene['id']}: "
                  f"https://www.pexels.com/search/videos/{urllib.parse.quote(scene['footage_query'])}/")
            continue
        ok = fetch_pexels_video(scene["footage_query"], out, api_key)
        print(f"[VisualAgent] {'Downloaded' if ok else 'No match'}: {scene['id']} ({scene['footage_query']})")

if __name__ == "__main__":
    import sys
    target = sys.argv[1] if len(sys.argv) > 1 else "batches/vedic_ayurveda_hair"
    run(target)
