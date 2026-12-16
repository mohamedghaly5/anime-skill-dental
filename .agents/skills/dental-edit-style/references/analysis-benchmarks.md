# Reference Analysis Benchmarks (15 Dental Explainer Reels)

> **Privacy & Originality Notice:** This file stores **only extracted quantitative telemetry and structural patterns** measured via `yt-dlp`, `ffmpeg`, `ffprobe`, and `faster-whisper` across 15 reference dental explainer reels. No reference video frames, character art, logos, scripts, or audio assets are stored or reused here.

## Corpus Summary (N = 15 Reels)

| Metric | Observed Range | Mean | Median | Style Principle Derived |
|---|---|---|---|---|
| **Total Duration** | `41.1s – 67.9s` | `54.2s` | `53.9s` | Sweet spot **48s–58s** (hard bounds 42s–65s) |
| **Resolution / FPS** | `1080×1920` (14/15), `1440×2560` (1/15) @ `30 fps` | — | `1080×1920 @ 30fps` | `9:16` vertical, 30fps minimum |
| **Macro Hard Cuts (`scene > 0.28`)** | `1 – 3` cuts | `1.9` cuts | `2` cuts | Locked-off 2-act staging (avoid camera chaos) |
| **Macro ASL (Hard Scene Cuts)** | `12.6s – 31.6s` | `21.1s` | `21.7s` | Stable stage per act; let animation carry motion |
| **Act 1 → Act 2 Cut Point** | `55.4% – 77.6%` of runtime | `62.6%` | `60.6%` | **60/40 split** (micro-drama → clinical payoff) |
| **Time-Skip Intertitle Duration** | `0.83s – 1.00s` (in 7/15 reels) | `0.95s` | `1.00s` | Crisp **0.85s–1.00s** dark intertitle card |
| **Visual Beat Interval (4fps MAD)** | `1.58s – 6.83s` | `3.35s` | `2.88s` | Target **1.8s–3.2s** between visual action beats |
| **Frame-0 Climax Flash-Forward** | Present in **10/15** (`0.067s` / 2 frames in 8/15) | — | `2 frames` | Instant Frame-0 cover hook or immediate visual problem |
| **First Spoken Word Timestamp** | `0.00s – 2.29s` (excl. 1 VAD outlier) | `0.95s` | `0.91s` | Dialogue starts `0.0s–1.2s` (or `~2s` after silent visual hook) |
| **Speech Rate (WPM)** | `118.6 – 197.8 WPM` | `157.9 WPM` | `152.6 WPM` | Target **145–175 WPM** energetic conversational pace |
| **Speech Coverage** | `56.5% – 81.1%` (excl. 1 VAD outlier) | `68.6%` | `68.9%` | Leave **25%–38%** space for SFX & visual beats |
| **Integrated Loudness (LUFS)** | `-14.41 to -14.15 LUFS` | `-14.25 LUFS` | `-14.24 LUFS` | Lock master at **`-14.0 LUFS ± 0.5 LU`** |
| **Loudness Range (LRA)** | `3.6 – 13.0 LU` | `6.4 LU` | `5.8 LU` | Compressed phone-friendly dynamics (`4–8 LU`) |
| **Voice RMS vs Music Bed (P25)** | `+16.5 to +22.7 dB` separation | `+19.6 dB` | `+19.7 dB` | Sit music **`18–22 dB` under voice** |
| **SFX Peaks in Pauses (P90)** | `-10.9 to -22.2 dBFS` | `-16.6 dBFS` | `-16.7 dBFS` | Match SFX accents near voice RMS (`-14` to `-20 dBFS`) |
| **Silent Gaps `< -32 dB` (>0.25s)** | `0` in 9/15 reels; max `1.14s` total | `0.26s` | `0.00s` | Continuous unbroken music bed (zero dead air) |
| **Average Luma (Brightness)** | `0.513 – 0.692` | `0.591` | `0.600` | Bright, clean daylight look (`0.55–0.65`) |
| **Average Saturation** | `0.226 – 0.361` | `0.299` | `0.310` | Controlled editorial/pastel saturation (`0.25–0.35`) |
| **Dark Pixel Ratio (`luma < 0.22`)** | `1.7% – 13.3%` (2–6% without intertitle) | `4.5%` | `2.4%` | Keep dark pixels `< 8%` for friendly, approachable feel |
| **Color Warmth (`R - B`)** | `+0.061 to +0.184` | `+0.125` | `+0.131` | Warm Act 1 oral tissue → cool/neutral Act 2 clinic |

## Per-Video Telemetry Snapshot

| ID | Views (Reported) | Dur (s) | Act 2 Start | Visual Beat Avg | WPM | LUFS | Voice–Bed (dB) | Hook Pattern (0–3s) |
|---|---|---|---|---|---|---|---|---|
| `vid_01` | 525K | 67.9 | 57.4% | 1.75s | 148 | -14.15 | 21.5 | 2f climax flash (purple paste) + dialogue at 0.4s |
| `vid_02` | 1.2M | 62.4 | 57.7% | 6.83s | 151 | -14.25 | 16.7 | Climax flash (scalpel) + pain reaction at 0.8s |
| `vid_03` | 5.6M | 43.3 | 64.6% | 4.25s | 198* | -14.24 | 17.1 | 2f climax flash (tooth pulled) + incision action |
| `vid_04` | 1.5M | 53.9 | 59.8% | 1.67s | 155 | -14.38 | 21.3 | 2f climax flash (UV braces) + tool action → line at 2.0s |
| `vid_05` | 1.8M | 41.1 | 61.4% | 3.09s | 140 | -14.28 | 22.0 | Quick flash + foaming brush + dashed green callout |
| `vid_06` | 11M | 62.3 | 68.6% | 2.88s | 146 | -14.26 | 22.6 | Immediate sideways tooth + yellow pain sparks → line 1.8s |
| `vid_07` | 5.8M | 50.6 | 55.4% | 4.58s | 181 | -14.22 | 22.7 | 2f climax flash + top-down arch (captions flipped top) |
| `vid_08` | 1.9M | 47.0 | 64.8% | 1.78s | 119 | -14.23 | 21.5 | 2f flash + shade guide + dashed green gap callout |
| `vid_09` | 2.9M | 57.4 | 58.0% | 2.84s | 191 | -14.18 | 19.6 | 2f climax flash (wax) + red ulcer sparks + green ring |
| `vid_10` | **27M** | 42.6 | 56.4% | 5.88s | 173 | -14.24 | 20.5 | Immediate pulsing red bump + scalpel reveal → line 2.3s + `LATER...` card |
| `vid_11` | **19M** | 63.2 | 69.6% | 3.91s | 175 | -14.22 | 17.4 | Immediate tartar-encased eyes + scaler spark at 1.0s |
| `vid_12` | 9.7M | 61.1 | 60.6% | 2.75s | 153 | -14.21 | 19.7 | Immediate wedged meat + line at 0.0s (no burned captions) |
| `vid_13` | 2.2M | 52.0 | 56.2% | 3.42s | 173 | -14.26 | 16.5 | Climax bracket tease + shock line at 1.2s |
| `vid_14` | 6.3M | 48.1 | 71.2% | 2.80s | 140 | -14.41 | 17.8 | 2f gold crown flash + swollen root + Act 2 reaction punch-in |
| `vid_15` | 602K | 60.5 | 77.6% | 1.58s | 143 | -14.28 | 16.7 | 2f shaved-tooth flash + yellow dashed callout (over green food) + `LATER...` |

## What Separates the 10M–27M View Outliers (`vid_06`, `vid_10`, `vid_11`)

1. **Instant Visual Mystery Without Needing Words:** All three top performers (`vid_10` 27M, `vid_11` 19M, `vid_06` 11M) present an *immediately weird, self-explanatory visual puzzle* on Frame 0 (a glowing red bump in the gum; eyes peeking out of solid tartar; a sideways tooth stabbing its neighbor).
2. **Satisfying Physical Resolution:** Each delivers a deeply tactile mechanical transformation (exposing & pulling a hidden tooth with a chain; cracking and vacuuming away hardened buildup; sectioning and extracting an impacted tooth).
3. **Zero Wasted Seconds in Act 2:** High-performing reels deliver the clinical takeaway in **3 crisp sentences** while keeping the Act 1 story punchy (`42s–63s` total).
