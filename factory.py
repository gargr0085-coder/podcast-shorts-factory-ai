#!/usr/bin/env python3
"""
Automated Podcast-to-Shorts Factory
Downloads only the exact viral timestamp slices via yt-dlp, crops to 9:16 (1080x1920),
burns dynamic hook banners + SRT captions via FFmpeg, and optionally uploads to YouTube.
"""
import argparse, json, os, subprocess, sys
from pathlib import Path

def sec_to_ts(sec: int) -> str:
    h, rem = divmod(sec, 3600)
    m, s = divmod(rem, 60)
    return f"{h:02d}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"

def run_batch(batch_dir: Path, browser_cookies: str | None = None):
    manifest = json.loads((batch_dir / "manifest.json").read_text(encoding="utf-8"))
    url = manifest["url"]
    raw_dir = batch_dir / "raw"
    out_dir = batch_dir / "rendered_shorts"
    raw_dir.mkdir(parents=True, exist_ok=True)
    out_dir.mkdir(parents=True, exist_ok=True)

    for clip in manifest["clips"]:
        cid = clip["id"]
        start_ts = sec_to_ts(clip["start"])
        end_ts = sec_to_ts(clip["end"])
        raw_mp4 = raw_dir / f"{cid}.mp4"
        final_mp4 = out_dir / f"{cid}.mp4"
        srt_path = batch_dir / "captions" / f"{cid}.srt"

        print(f"\n[1/2] Downloading slice {start_ts}-{end_ts} -> {raw_mp4.name}")
        yt_cmd = [
            "yt-dlp",
            "-f", "bestvideo[height<=1080][ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]",
            "--download-sections", f"*{start_ts}-{end_ts}",
            "--force-keyframes-at-cuts",
            "--merge-output-format", "mp4",
            "-o", str(raw_mp4),
            url,
        ]
        if browser_cookies:
            yt_cmd[1:1] = ["--cookies-from-browser", browser_cookies]
        subprocess.run(yt_cmd, check=True)

        print(f"[2/2] Rendering 9:16 vertical + burned captions -> {final_mp4.name}")
        hook_safe = clip["hook"].replace(":", "\\:").replace("'", "")
        vf = (
            f"crop=ih*9/16:ih,scale=1080:1920,"
            f"drawtext=text='{hook_safe}':fontcolor=yellow:fontsize=54:box=1:boxcolor=black@0.75:boxborderw=18:x=(w-text_w)/2:y=160,"
            f"subtitles={srt_path.as_posix()}:force_style='FontName=Arial,FontSize=18,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=3,Outline=2,Alignment=2,MarginV=140'"
        )
        ff_cmd = [
            "ffmpeg", "-y", "-i", str(raw_mp4),
            "-vf", vf,
            "-c:v", "libx264", "-crf", "20", "-preset", "fast",
            "-c:a", "aac", "-b:a", "192k",
            str(final_mp4),
        ]
        subprocess.run(ff_cmd, check=True)

    print(f"\nDone! Rendered {len(manifest['clips'])} Shorts in {out_dir}")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--batch", default="batches/fo583_sam_altman", help="Path to batch folder")
    p.add_argument("--cookies", default=None, help="Optional browser name for yt-dlp --cookies-from-browser (e.g. chrome)")
    args = p.parse_args()
    run_batch(Path(args.batch), args.cookies)
