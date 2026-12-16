# Anime Dental Short-Form Editing Skill (`dental-edit-style`)

An Agent Skill and complete style guide (`STYLE.md`) for producing **Egyptian Arabic Hybrid Short-Form Dental Explainer Reels** (`9:16`, 42s–65s):

- **Act 1 (~60%):** Original **Clean Anime / Cel-Shaded** inside-the-mouth micro-drama with distinct AI character voices.
- **Act 2 (~40%):** **Live-Action Clinic** clinical payoff with a floating Clean Anime anatomy card, acoustic voice-matching, and a sharp medical tip ending.
- **RTL Arabic Captions:** `Cairo ExtraBold` / `Alexandria ExtraBold`, 1–2 word spring pop-ins, Deep Navy outline (no opaque box), semantic Mint/Coral/Amber highlights, and adaptive safe-zone anchoring.
- **Automated Quality Audit:** Built-in `check_edit_style.py` script verifying aspect ratio, frame rate, duration, `-14 LUFS` loudness, True Peak, dead-air continuity, and daylight luma/dark-pixel balance via `ffmpeg`/`ffprobe`.

## Repository Structure

```text
.
├── AGENTS.md                                                    # Workspace rule enforcing STYLE.md
├── STYLE.md                                                     # Full editing style specification
└── .agents/skills/dental-edit-style/
    ├── SKILL.md                                                 # Agent skill entry point
    ├── references/
    │   ├── STYLE.md                                             # Skill-bundled style spec
    │   └── analysis-benchmarks.md                               # Quantitative telemetry benchmarks
    ├── scripts/
    │   └── check_edit_style.py                                  # Automated ffmpeg/ffprobe render auditor
    └── evals/
        └── evals.json                                           # Skill evaluation prompts
```

## Quick Start

### 1. Install the Skill
Copy `.agents/skills/dental-edit-style` into your workspace's `.agents/skills/` directory (or install with the Skills CLI):

```bash
npx skills add mohamedghaly5/anime-skill-dental
```

### 2. Customize Your Brand Handle
Replace the `@YourHandle` placeholder in `STYLE.md` and `.agents/skills/dental-edit-style/references/STYLE.md` with your own channel handle before rendering.

### 3. Audit Any Rendered Reel
Requires `ffmpeg`, `ffprobe`, and Python (`pip install pillow numpy`):

```bash
python .agents/skills/dental-edit-style/scripts/check_edit_style.py path/to/reel.mp4
```

## Originality Policy

This skill encodes structural, pacing, visual, and audio *principles* only. Always use 100% original characters, original scripts, your own live-action footage, and original or properly licensed music and sound effects.
