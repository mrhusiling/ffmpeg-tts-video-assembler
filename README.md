[English](README.md) | [简体中文](README.zh-CN.md) | [العربية](README.ar.md)

# Modular 3-Stage FFmpeg + TTS Narrated Video Assembler

[![CI](https://github.com/mrhusiling/ffmpeg-tts-video-assembler/actions/workflows/ci.yml/badge.svg)](https://github.com/mrhusiling/ffmpeg-tts-video-assembler/actions/workflows/ci.yml)
[![Live Portfolio](https://img.shields.io/badge/Interactive_Portfolio-mrhusiling.github.io-059669?style=flat-square)](https://mrhusiling.github.io)
[![NDA Privacy](https://img.shields.io/badge/Privacy-NDA_Masked_(**)-0B132B?style=flat-square)](https://github.com/mrhusiling)

> **Automated 3-stage Python video production pipeline: Stage 1 builds exact timeline manifests and `.srt` captions from pluggable TTS audio, Stage 2 renders chapter cards & smooth Ken Burns `zoompan` clips, and Stage 3 mixes 3 audio layers (voice + ducked BGM + timed SFX) into `+faststart` MP4s with QC frames & Excel manifests.**

---

## Live Execution & Deliverable Preview

![Live Execution Demo](assets/demo.gif)

### Before → After Verified Deliverable

![Before and After Preview](assets/preview.png)

> **NDA Privacy Notice:** All sample client names, reference numbers, domains, and emails use `**` masking to protect client confidentiality. No source credentials or private endpoints are included.

---

## Who Needs This & Client Pain Points

| Typical Client | Manual Bottleneck | Automated Outcome |
| :--- | :--- | :--- |
| **Explainer & Training Creators** | Manually syncing chapter cards, voiceovers, BGM levels, and captions in GUI editors takes hours | Computes exact cumulative audio timestamps (`timeline.json`) and generates frame-accurate `.srt` files |
| **Media Automation Teams** | Re-rendering an entire project just for one tweaked scene burns time and breaks audio sync | Separates modular Stage 1/2/3 artifacts with FFmpeg `-movflags +faststart` and lossless copy muxing |
| **Quality Assurance Leads** | Silent encoding glitches go unnoticed until uploaded | Automatically extracts `qc_frame_01.jpg` and exports a chapter duration Excel sheet |

---

## Features & Pipeline Architecture

```mermaid
flowchart LR
    A["Chapter Script + Pluggable TTS"] --> B["Stage 1: Exact timeline.json + subtitles.srt"]
    B --> C["Stage 2: Chapter Cards + Ken Burns zoompan MP4"]
    C --> D["Stage 3: 3-Layer Audio amix (Voice + BGM + SFX)"]
    D --> E["+faststart MP4 + QC Frame + .xlsx Timeline"]
```

- **Zero System Path Setup:** Bundles FFmpeg cleanly via `imageio-ffmpeg` across Windows, macOS, and Linux CI.
- **Ken Burns `zoompan` + Cards:** Synthesizes smooth 16:9 chapter bumpers and animated scene slides.
- **3-Layer FFmpeg Audio Mix:** Combines timed chapter narration, looped ducked BGM, and delayed SFX via `filter_complex`.
- **Full QA Package:** Outputs `+faststart` `.mp4`, `.srt`, `qc_frame_01.jpg`, and `production_timeline.xlsx`.

---

## Core Code Highlights

```python
fc_parts = ["[0:a]volume=0.08[bgm]", "[1:a]adelay=0|0,volume=0.20[sfx0]"]
for ch in timeline["chapters"]:
    delay_ms = int(round(ch["voice_start"] * 1000))
    fc_parts.append(f"[{in_idx}:a]adelay={delay_ms}|{delay_ms},volume=1.0[v{ch['index']}]")
fc_parts.append(f"{''.join(mix_labels)}amix=inputs={len(mix_labels)}:duration=longest:normalize=0[aout]")
```

---

## Quick Start & Automated Tests

```bash
pip install -r requirements.txt
python video_assembler.py --output-dir out
# Run unit test suite:
python -m unittest discover -s tests -v
```

---

## Want a Custom Automation Pipeline?

Send 1–2 representative sample files or requirements via [mrhusiling.github.io](https://mrhusiling.github.io#estimator) (or email `mr.husiling@gmail.com`) to get a **free 20-row sample preview** before ordering.
