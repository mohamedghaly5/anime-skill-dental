---
name: dental-edit-style
description: >-
  Apply the project's Egyptian Arabic hybrid short-form dental video editing style guide
  (STYLE.md) to every edit, script, storyboard, Clean Anime / HyperFrames scene, live-action
  clinic merge, RTL Arabic caption pass (ASS/HTML), motion graphic, audio voice-match/ducking
  mix, or ffmpeg render. Activate whenever the user asks to edit a video, script a dental reel
  or short, build a storyboard, animate teeth/tools, style Arabic captions, mix voiceover and
  music, or review a draft cut — even if they don't explicitly mention STYLE.md.
---

# Dental Edit Style Skill (Egyptian Arabic Hybrid Pipeline)

Apply [`references/STYLE.md`](./references/STYLE.md) (mirrored at workspace root `STYLE.md`) to every edit, script, storyboard, animation, caption pass, and `ffmpeg` master so every reel carries a cohesive, unmistakable personal identity.

## Reference Files (Progressive Disclosure)

- **Primary Style Spec:** [`references/STYLE.md`](./references/STYLE.md) — Brand tokens, 0–3s hook rules, Hybrid 2-Act structure, Clean Anime visual system, Live-Action clinic framing, RTL Arabic captions, Voice-Matching & audio ducking.
- **Empirical Benchmarks:** [`references/analysis-benchmarks.md`](./references/analysis-benchmarks.md) — Quantitative telemetry from the 15 reference reels.
- **Render Audit Script:** [`scripts/check_edit_style.py`](./scripts/check_edit_style.py) — Deterministic `ffmpeg`/`ffprobe` verification before handing off any rendered `.mp4`.

## Non-Negotiable Originality Boundary

Extract structural and perceptual principles only — **never copy** reference footage, character designs, doctor/patient personas, illustrations, logos, watermarks, music tracks, or exact frame layouts. Every piece must use original **Clean Anime / Cel-Shaded** characters, the user's real live-action presence in Act 2, original Egyptian scripts, and licensed/original music.

## Full-Pipeline Workflow for Every Edit

### 1. Script & Beat Sheet (Egyptian Arabic Hybrid 2-Act)
- **Language:** Egyptian Colloquial Arabic (`عربي مصري عامّي بسيط`) + natural Arabized clinical terms (`كومبوزيت`, `فينير`, `جير`, `تقويم`).
- **Runtime:** Target `48s–58s` (bounds `42s–65s`), `9:16` (`1080×1920`, `30+ fps`).
- **0–3s Hook Stack:** Zero greetings or intros. Combine a Frame-0 climax flash (`0.07s–0.35s`) OR instant visual mystery frame + kinetic action `< 1.0s` + in-media-res Egyptian conflict line `< 2.2s`.
- **Act 1 (~60%, ~28–36s):** Locked-off **Clean Anime / Cel-Shaded** inside-the-mouth micro-drama (crisp `#1E293B` lines, 2-tone cel shading, expressive anime eyes, specular enamel shine) with visual beats every `1.8s–3.2s` and distinct AI character voices.
- **Act 2 (~40%, ~16–22s):** Hard cut on Act 1's reveal ding directly to **Live-Action You** in a daylight-bright clinic (white coat over Deep Navy `#0F172A` or Teal `#14B8A6` scrubs, Medium Close-Up). Answer the viewer's question in 3 crisp beats (treatment name → 1-sentence mechanism + floating **Clean Anime** shoulder card → 1 practical tip) and end sharply on the final tip (no long outro).

### 2. RTL Arabic Captions & Anime Motion Graphics (ASS / HyperFrames)
- **Font & Treatment:** `Cairo ExtraBold` (or `Alexandria ExtraBold`), RTL, `4.8%–5.5%` frame height (`~96px` at 1080×1920), **`1–2 words`** per beat, **Deep Navy `#0F172A` outline + soft shadow (no opaque box)**, `90–130ms` spring pop-in (`0.72 → 1.08 → 1.00`, `1.15×` on emphasis).
- **Semantic Highlights (15–25% of words max):** Off-white `#F8FAFC` base · **Mint/Teal `#2DD4BF`** for clinical solutions · **Warm Coral `#FB7185`** for warnings/myths · **Warm Amber `#FACC15`** fallback whenever overlapping teal scrubs or green visuals.
- **Safe Zone:** Centered at `Y = 70%–75%` by default; flip cleanly to `Y = 18%–22%` when lower-middle visuals are busy. Keep fixed `@YourHandle` in an upper safe corner at `15%–20%` opacity.
- **Overlays:** Pulsing dashed callout rings (Mint `#2DD4BF` / Amber `#FACC15`), 4–8 frame anime sparks/sparkles (`✦`), `0.85s–1.00s` Deep Navy time-skip cards when compressing weeks, and Act 2 upper-shoulder Clean Anime anatomy card (`Y = 14%–32%`).

### 3. Audio Voice-Matching, Ducking & Mastering (`ffmpeg`)
- **Voice-Match Act 1 (AI) ↔ Act 2 (Real Mic):** Level both to `-16` to `-18 dBFS` RMS; apply `90–100 Hz` high-pass, light de-reverb, `+2 dB @ 3 kHz` presence, and 3:1 compression to Act 2 live-action audio so the cut sounds seamless.
- **Music Shift & Ducking:** Unbroken bed (`0` dead air) transitioning from playful Pizzicato/Marimba/Pluck (Act 1) → calmer Warm Lo-Fi / Soft Acoustic (Act 2), sitting **`18–22 dB` under voice** (`-35` to `-39 dBFS`) via voice-triggered sidechain ducking + `-3 to -5 dB` EQ pocket at `500 Hz–3 kHz`, swelling `+3 to +5 dB` in `1s+` action pauses.
- **SFX & Master:** Punchy playful SFX (`-14` to `-20 dBFS`), final master normalized to **`-14.0 LUFS` (±0.5 LU)**, True Peak `≤ -1.0 dBTP`.

### 4. Automated Verification Before Delivery
Run the bundled audit script on every rendered `.mp4`:

```powershell
python .agents/skills/dental-edit-style/scripts/check_edit_style.py "<path-to-video.mp4>"
```

Resolve every `FAIL` check before delivering. For scripts/storyboards before rendering, verify against Section 8 of `references/STYLE.md`.
