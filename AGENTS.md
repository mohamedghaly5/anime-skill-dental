# Workspace Editing Rules

**From now on, apply `STYLE.md` to every video edit in this workspace.**

1. Before planning, scripting, storyboarding, animating, captioning, color-grading, audio-mixing, or rendering any video edit (including `ffmpeg`, HyperFrames, or short-form reels), read [`STYLE.md`](./STYLE.md) and activate the `dental-edit-style` skill (`.agents/skills/dental-edit-style/SKILL.md`).
2. **Originality Mandate (Zero Copying):** Take structural and pacing inspiration from `STYLE.md`, never copy reference footage, character designs, doctor/patient personas, logos, watermarks, exact frame layouts, or music tracks. Every edit must use 100% original characters, original/licensed audio, and the user's own visual identity.
3. **Verify Every Render:** Before delivering a rendered video file, run:
   `python .agents/skills/dental-edit-style/scripts/check_edit_style.py "<video.mp4>"`
   and resolve any `FAIL` checks.
