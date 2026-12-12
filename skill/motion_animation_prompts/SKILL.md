# Motion Animation from Prompt Library

- Use this skill for any brief asking for an animated video, motion graphics, an explainer, a logo reveal, a 3D scene or an interactive animation built as code.

- Work from the prompt library mirror at `~/workspace/awesome-opus5-5-videos-muse`. It holds 703 proven prompts in `prompts/`, an index at `data/videos.json`, and the full SOP at `MUSE_SKILL_ADAPTATION.md`.

- Treat the library as structure to adapt, never as finished work to copy. Keep creator credit in the report and adapt the subject, text and palette to the brief.

## Find a candidate prompt

- Lock four parameters from the brief first. Category is one of motion, explainer, 3d or interactive, plus duration in seconds, aspect ratio, and output form.

- Default to motion, 20 seconds, 16:9 and one HTML file when the brief does not say.

- Search the index with the helper script instead of reading the prompts folder:

```text
python3 ~/workspace/custom-skills/motion_animation_prompts/scripts/find_prompts.py --category explainer --tech canvas
python3 ~/workspace/custom-skills/motion_animation_prompts/scripts/find_prompts.py --keyword "logo|galaxy" --remake-only --limit 5
```

- Prefer complete prompts with a proven remake. The helper already filters partial prompts out unless `--include-partial` is passed.

- Read the full prompt file for at most three to five candidates:

```text
python3 ~/workspace/custom-skills/motion_animation_prompts/scripts/find_prompts.py --show ror-fly-880547
```

- Choose the candidate whose beat structure fits the brief best. Subject matter is easy to swap, a good timeline is the valuable part.

- Clone the library again when the local mirror is missing:

```text
git clone https://github.com/xliamvr/awesome-opus5-5-videos-muse.git ~/workspace/awesome-opus5-5-videos-muse
```

## Extract and adapt the parameters

- Write out the subject, the start state and the end state before writing any code.

- Write out the beats with second ranges. Scale beats proportionally when the duration changes.

- Write out aspect ratio, palette, typography, on-screen text with exact numbers, audio needs, interaction needs and anything the original prompt forbids.

- Pick technology by need. Canvas 2D is the safe default for procedural 2D and labels, SVG with GSAP fits sharp vector shapes and logo work, Three.js fits scenes with a moving camera, and a GLSL shader fits surface and atmosphere effects.

- Collect every editable parameter in one `CONFIG` object at the top of the script. Revisions then change `CONFIG` instead of the logic.

- Keep the timeline deterministic with a pure `draw(t)` function of time in seconds. Avoid per-frame accumulation so any frame can be reproduced, checked and rendered.

## Build the animation

- Start from the working template at `~/workspace/custom-skills/motion_animation_prompts/templates/canvas-animation.html` for Canvas work. It already carries `CONFIG`, deterministic particles, beats, a progress bar, replay and reduced-motion handling.

- Study the verified worked example at `~/workspace/custom-skills/motion_animation_prompts/references/example-ror-fly.html` when the brief is a step-by-step explainer with labels and measurements.

- Deliver one self-contained HTML file with CSS in a style tag and JavaScript in a script tag. Include no placeholders and no API keys in the browser.

- Make the stage responsive with a fixed aspect ratio and text that stays readable on a phone.

- Add a replay button and stop cleanly on the final frame unless the brief asks for a loop.

- Show the final frame statically when the viewer prefers reduced motion.

- Name any CDN dependency in the report and keep a sensible fallback when it fails to load.

- Start audio only after a user interaction, and tie every sound to a visible movement.

## Verify before reporting

- Check the JavaScript syntax with `node --check` on the extracted script, or open the file and confirm a clean console.

- Check the frame at t equals 0, at the midpoint and at the end against the beat list.

- Check the real duration, label readability and phone-width framing.

- Replay once and confirm the result is identical, which proves the timeline is deterministic.

- Render to MP4 only when the user asks. ffmpeg is available on this machine, and the deterministic timeline allows frame-by-frame rendering, but that pipeline still needs a first test run before promising quality or audio.

## Report the result

- Name the source prompt slug, its author and the original post link.

- State what was adapted and what structure was kept.

- State the output file, technology, duration and aspect ratio.

- State the verification actually performed, including the frames checked.

## Available connectors

- [GitHub (custom, token)](~/workspace/custom-connectors/custom.github/CONNECTOR.md) for pushing the library or finished animations to the user GitHub account when asked.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask for the exact on-screen text and numbers before building when the brief is an explainer, because label changes after layout cost more than asking once.

- Offer a 9:16 variant alongside 16:9 when the animation is headed for social video, since the `CONFIG` layout makes the second version cheap.

- Shortlist two different beat structures and let the user pick when the brief is open-ended, instead of polishing one guess.
