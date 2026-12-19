#!/usr/bin/env python3
"""
Agent 3: Audio & SFX Agent
Generates voiceover.mp3 via Deepgram Aura (if DEEPGRAM_API_KEY is set) and lists
matching SFX cues from the vibe-motion/sound open-source workflow.
"""
import json
import os
import urllib.request
from pathlib import Path

def generate_deepgram_tts(text: str, out_mp3: Path, api_key: str, model: str = "aura-asteria-en"):
    url = f"https://api.deepgram.com/v1/speak?model={model}"
    req = urllib.request.Request(
        url,
        data=json.dumps({"text": text}).encode("utf-8"),
        headers={
            "Authorization": f"Token {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        out_mp3.write_bytes(resp.read())

def run(batch_dir: str):
    batch = Path(batch_dir)
    manifest = json.loads((batch / "manifest.json").read_text(encoding="utf-8"))
    script = " ".join(s.get("narration", "") for s in manifest.get("scenes", [])).strip()
    out_mp3 = batch / "voiceover.mp3"
    dg_key = os.getenv("DEEPGRAM_API_KEY", "").strip()
    if dg_key and script:
        generate_deepgram_tts(script, out_mp3, dg_key)
        print(f"[AudioAgent] Generated Deepgram voiceover: {out_mp3}")
    else:
        print(f"[AudioAgent] Ready. Set DEEPGRAM_API_KEY to auto-generate {out_mp3.name}.")
    for s in manifest.get("scenes", []):
        print(f"  SFX [{s['id']}]: {s.get('sfx', 'none')}")

if __name__ == "__main__":
    import sys
    target = sys.argv[1] if len(sys.argv) > 1 else "batches/vedic_ayurveda_hair"
    run(target)
