# Podcast-to-Shorts Factory AI

Automated pipeline that turns long-form YouTube podcasts (Raj Shamani, Nikhil Kamath, BeerBiceps, Lex Fridman) into **9:16 vertical, hook-titled, captioned YouTube Shorts** ready for upload.

## Quickstart (One Command)

```bash
pip install -r requirements.txt
# Ensure ffmpeg is installed (brew install ffmpeg / apt install ffmpeg / winget install ffmpeg)

# Render Batch 1: Sam Altman x Raj Shamani (6 Shorts)
python factory.py --batch batches/fo583_sam_altman

# Render Batch 2: AMD India Head x Raj Shamani (8 Shorts)
python factory.py --batch batches/fo601_amd_vinay_sinha
```

Rendered 1080x1920 MP4 files appear in `<batch>/rendered_shorts/`.

## Included Ready-to-Render Batches
1. `batches/fo583_sam_altman` — 6 viral clips + synced `.srt` captions
2. `batches/fo601_amd_vinay_sinha` — 8 viral clips + synced `.srt` captions
