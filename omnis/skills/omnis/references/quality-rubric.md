# Source rubric: Emilia, 2026-12-15

Quality rubric (Emilia)
Omnis Quality-Control Rubric (brief §12) — drafted by Emilia, 2026-12-15
0. Ground rules
1. Judge the rendered result, never the source code. A build that compiles, a page that loads, or a video file that exists is not a finished product. Every score below comes from looking at real output: browser screenshots, rendered frames, exported media, recorded audio.
2. Evidence required. Each criterion gets a score plus a short note that names what was observed (e.g. "screenshot at 390 px: heading wraps to 4 lines and collides with the nav"). No note, no score.
3. Iterate before delivery. Score → list the 3 lowest criteria → fix → re-render → re-score. Stop only when the delivery bar is met or after 3 rounds, and report any criterion still below the bar.
4. Honest reporting. If a check could not be run (no browser, no audio playback, no renderer), mark it "not checked", never a guessed pass.
1. Scoring scale (every criterion)
| Score | Meaning |
| --- | --- |
| 0 | Missing, broken or placeholder |
| 1 | Works but generic / "AI slop"; clear defects |
| 2 | Acceptable: competent, some defects or template feel |
| 3 | Good: deliberate choices, minor issues only |
| 4 | Excellent: stop-scrolling quality, no visible defects |
Each criterion has a weight. Section score = weighted average (0–4). Convert to percent: score ÷ 4 × 100.
2. Universal criteria (brief §12), weight 1 each unless noted
| Criterion | 4 = excellent looks like | 0–1 = failing looks like | How to check |
| --- | --- | --- | --- |
| Visual sophistication | Cohesive art direction; restrained palette; consistent radius/shadow/spacing; details look hand-tuned | Default purple gradients, glassmorphism everywhere, random emoji, inconsistent radii, stock "AI" look | Screenshot inspection at 2 viewports (or 3 frames) |
| Technical functionality (weight 2) | Everything interactive works; no console errors; links, controls, media play | Broken interactions, runtime errors, dead buttons, missing assets | Exercise the controls; check console/logs; probe the media file (ffprobe) |
| Composition | Clear focal point, balance, intentional negative space, grid alignment | Elements floating, crowding, uneven margins, no hierarchy | Grayscale screenshot test; alignment overlay |
| Typography | Purposeful pairing (≤2–3 families), clear scale, readable line length (45–90 chars), proper tracking/leading | Default system font everywhere, 6 sizes with no logic, lines too long, poor contrast | Inspect computed styles + screenshot |
| Motion quality | Eased, physically sensible motion; consistent direction; nothing moves without a reason | Linear tweens, jarring jumps, motion sickness, overshoot spam | Play / step through frames |
| Animation timing | Staggered, rhythmic, durations fit the element size; matches audio beats when scored | Everything at once or everything 1 s; dead air; off-beat cuts | Frame timestamps vs. beats/events |
| Rendering quality | Sharp at target resolution, no banding, aliasing, compression artefacts, clipping | Blurry upscales, JPEG blocks, banding in gradients, clipped text | Zoom crops of frames/screenshots |
| Physical plausibility | Gravity, inertia, light direction and shadows agree; camera moves feel like a real lens | Objects float/teleport, inconsistent light, impossible camera | Watch motion; compare shadows |
| Performance | Smooth (≈60 fps in browser; no dropped frames in video); reasonable load size | Jank, long first paint, huge assets, dropped frames | DevTools performance trace / ffprobe frame info |
| Accessibility | Text contrast ≥ 4.5:1 (3:1 large); keyboard reachable; alt text; prefers-reduced-motion respected; captions for spoken video | Unreadable low-contrast text, no focus states, flashing | Contrast checker, keyboard tab-through, reduced-motion emulation |
| Originality | Recognisable point of view; not a clone of a template | Identical to a common template or to earlier Omnis outputs | Compare with references/brief and previous outputs |
| Completion (weight 2) | All requested parts present and finished; no lorem ipsum, TODOs, empty sections, missing audio | Placeholders, cut-off sections, silent video when sound was requested | Checklist against the brief |
| Accuracy | Facts, numbers, names, spelling and on-screen text are correct | Typos, wrong data, mislabelled visuals | Proofread frames; verify numbers against sources |
3. Category-specific checks
A. Premium frontend / web UI
Capture real browser screenshots with a headless browser: 1440×900 desktop, 768 tablet, 390×844 mobile, plus full-page captures, and one with prefers-reduced-motion set to reduce. Then score:
| Check | Pass condition |
| --- | --- |
| Responsive | No horizontal scroll at any width; layout reflows deliberately (not just shrinks); tap targets ≥ 44 px |
| Hierarchy | Within 3 seconds the eye finds the main message and primary action |
| Hero | Hero says what the product is and why it matters; no generic "Build the future" copy |
| Design system | Consistent spacing scale, ≤ 1 accent colour family, consistent components |
| Interaction | Hover/focus/active states exist; transitions 150–400 ms; no layout shift on interaction (low CLS) |
| Assets | Real or generated-for-purpose imagery; no broken images, no visibly stretched assets |
| Scroll experience (if scroll-driven) | Scroll is smooth, pinned sections release correctly, content readable at every scroll position |
| Load | Key content visible quickly; no bad unstyled-font flash; large media lazy-loaded |
Delivery bar: all universal criteria ≥ 3, Technical functionality and Completion = 4, Accessibility ≥ 3. The mobile screenshot must pass as well as desktop.
B. Motion / animation
Record a screen capture or export frames; step through at key moments (start, 25 %, 50 %, end, and every transition).
| Check | Pass condition |
| --- | --- |
| Easing | Entrances decelerate, exits accelerate; springs settle without endless wobble; no linear motion unless mechanical on purpose |
| Duration | Small UI elements ~150–300 ms, larger transitions ~300–700 ms; nothing sluggish or too fast to read |
| Continuity | No pops, flicker or one-frame glitches; elements keep identity across morphs/shared-element transitions |
| Choreography | Stagger and order guide attention; primary action animates first |
| Readability | Text stays on screen long enough to read (roughly ≥ 1 s per short line, more for longer) |
| Determinism (for rendered/exported animation) | Same input gives identical frames; exported frame count and fps match the request |
| Reduced motion | A reduced-motion alternative exists for web animations |
| Loop | Loops are seamless (last frame matches first) where looping is intended |
Delivery bar: Motion quality and Animation timing ≥ 3; a continuity score of 0–1 is a fail.
C. Cinematic / programmatic video (Remotion, HyperFrames, Motion Canvas, etc.)
Probe the file with ffprobe (resolution, fps, duration, codec, audio streams) and measure loudness with ffmpeg ebur128. Extract frames: first, last, every scene change, and at least 1 frame per second for short films. Look at the extracted frames.
| Check | Pass condition |
| --- | --- |
| Media properties | Resolution, aspect ratio, fps, duration and codec match the brief; audio track present if requested |
| Frame quality | No black/blank frames, no partially rendered frames, fonts loaded (no fallback-font flashes), no text cut off at edges (safe margins ≥ 5 %) |
| Editing rhythm | Cuts land on beats or story beats; shot lengths vary with intent; no dead air |
| Camera | Camera moves are motivated and smooth; no accidental drift or jitter |
| Colour | Consistent grade; readable contrast for titles; no crushed blacks/blown highlights unless intentional |
| Typography in motion | Titles legible, kinetic type synced to speech/music, consistent type system |
| Audio | Dialogue/music balanced; no clipping; loudness consistent across the film; SFX hit their visual events |
| Captions (if any) | Accurate, in sync, inside safe area, readable |
| Story | Clear beginning, development and ending; the film says what it set out to say |
| Originality | Does not copy the reference videos shot-for-shot; references inform style only |
Delivery bar: Completion = 4, Rendering quality ≥ 3, no blank frames, media properties match the brief exactly.
H. Procedural / generative art
Render several outputs (e.g. 6 different seeds) and inspect them.
| Check | Pass condition |
| --- | --- |
| Code-constructed | The artwork is actually built by code (canvas/SVG/shader/geometry), not just an image-model picture pasted in. State which |
| Variation | Different seeds give visibly different, still coherent results; not 6 near-identical images |
| Composition | Balance, focal point, edge handling; no accidental empty or overcrowded areas |
| Craft | Clean lines/curves, no aliasing or artefacts, consistent palette, deliberate texture |
| Resolution | Vector output is crisp at any size; raster output at the requested size without blur |
| Parameters | Parameters do what their names say; extreme values degrade gracefully |
| Style intent | Matches the brief's style (e.g. plotter-ready SVG has continuous strokes, no fills) |
Delivery bar: Craft and Composition ≥ 3; at least 4 of 6 seeds are good outputs.
I. Audio / sound design / audio-reactive work
Listen to the rendered audio (or inspect waveform/spectrum if listening isn't possible, and say so) and measure with ffmpeg (ebur128, astats).
| Check | Pass condition |
| --- | --- |
| Integrity | No clipping (true peak ≤ −1 dBTP), no clicks/pops at cuts, no unintended silence, correct sample rate/channels |
| Loudness | Consistent level across the piece; appropriate for the destination (e.g. web/social ≈ −14 LUFS integrated; report the measured value) |
| Sound design fit | SFX match their visual events and the material/mood; not stock-sound spam |
| Music | Coherent harmony/rhythm; arrangement has structure; no obvious off-key or timing errors |
| Mix | Elements distinguishable; low end controlled; nothing masks dialogue |
| Sync (audio-reactive / video) | Visual reactions and cuts line up with beats/transients within about 1 frame |
| Loop (if looping) | Seamless loop, no click at the loop point |
| Licensing of samples | Any sample used has a known licence recorded (e.g. CC0); no unknown-origin audio |
Delivery bar: Integrity = 4 (no clipping/clicks), Sound design fit and Sync ≥ 3.
4. Hard fails (deliver nothing until fixed)
Output doesn't render, or the delivered file is missing/corrupt.
Placeholder content (lorem ipsum, TODO, default template text) in the final output.
Factual errors, typos or wrong names on screen.
Blank/black frames, clipped audio, or missing audio when the brief asks for sound.
Accessibility score 0–1 on a public-facing website (e.g. unreadable contrast).
Copied copyrighted material or unlicensed assets/samples.
5. Review record (attach to every delivery)
    Project: …
    Output inspected: [screenshot paths / extracted frames / ffprobe output / audio measurements]
    Round: 1 | 2 | 3
    Universal criteria: visual _ / function _ / composition _ / typography _ / motion _ / timing _ / rendering _ / physics _ / performance _ / accessibility _ / originality _ / completion _ / accuracy _
    Category checks: …
    Not checked (and why): …
    Top 3 fixes this round: …
    Delivery bar met: yes / no
