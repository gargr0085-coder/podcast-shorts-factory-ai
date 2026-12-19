#!/usr/bin/env python3
"""
Stitches 7 real-life 9:16 video clips matching batches/vedic_ayurveda_hair/manifest.json
with an optional voiceover MP3 and burned-in SRT subtitles.

Place your 7 clips in batches/vedic_ayurveda_hair/clips/ named:
  01_hook_oil_pour.mp4
  02_three_herb_flatlay.mp4
  03_bhringraj_mortar.mp4
  04_amla_infusion.mp4
  05_shikakai_reetha.mp4
  06_scalp_massage.mp4
  07_outro_dropper.mp4
"""
import json
import subprocess
from pathlib import Path

BATCH = Path(__file__).parent
MANIFEST = json.loads((BATCH / "manifest.json").read_text(encoding="utf-8"))
CLIPS_DIR = BATCH / "clips"
WORK_DIR = BATCH / "normalized"
WORK_DIR.mkdir(parents=True, exist_ok=True)
OUT_MP4 = BATCH / "vedic_ayurveda_hair_short.mp4"
VOICEOVER = BATCH / "voiceover.mp3"
SRT = BATCH / "captions.srt"

concat_lines = []
for scene in MANIFEST["scenes"]:
    src = CLIPS_DIR / f"{scene['id']}.mp4"
    dur = scene["end"] - scene["start"]
    if not src.exists():
        raise FileNotFoundError(f"Missing clip: {src} (search query: {scene['footage_query']})")
    norm = WORK_DIR / f"{scene['id']}.mp4"
    vf = (
        f"scale=1080:1920:force_original_aspect_ratio=increase,"
        f"crop=1080:1920,fps=30,format=yuv420p"
    )
    subprocess.run([
        "ffmpeg", "-y", "-stream_loop", "-1", "-i", str(src),
        "-t", str(dur), "-vf", vf,
        "-an", "-c:v", "libx264", "-crf", "20", "-preset", "fast",
        str(norm),
    ], check=True)
    concat_lines.append(f"file '{norm.resolve().as_posix()}'")

concat_file = WORK_DIR / "concat.txt"
concat_file.write_text("\n".join(concat_lines) + "\n", encoding="utf-8")

merged = WORK_DIR / "merged_video.mp4"
subprocess.run([
    "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_file),
    "-c", "copy", str(merged),
], check=True)

cmd = ["ffmpeg", "-y", "-i", str(merged)]
if VOICEOVER.exists():
    cmd += ["-i", str(VOICEOVER), "-map", "0:v:0", "-map", "1:a:0", "-c:a", "aac", "-b:a", "192k", "-shortest"]
else:
    cmd += ["-c:a", "copy"]

cmd += [
    "-vf",
    f"subtitles={SRT.resolve().as_posix()}:force_style='FontName=Arial,FontSize=18,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=3,Outline=2,Alignment=2,MarginV=140'",
    "-c:v", "libx264", "-crf", "20", "-preset", "fast",
    str(OUT_MP4),
]
subprocess.run(cmd, check=True)
print(f"Done! Output: {OUT_MP4}")
