# EP001 — Runway prompts
Draft 1 · 2026-12-13 · **Nothing generated. Generation requires authorization 33-A-001 (PoC) and 33-A-003 (full).**

Global rules: no people, no faces, no logos, no text in frame (type is added in the edit), no real landmarks.
Style anchor appended to every prompt (keeps the world consistent and makes outputs reusable across episodes):

> STYLE: white birch forest, dense pale fog, overcast shadowless light, bone-white and ash-grey palette, one ochre-gold thread as the only color, still air, cinematic 35mm, shallow depth of field, quiet, minimal, no people, no text

Workflow per shot: (1) generate a still keyframe (image), pick the best; (2) image-to-video with Gen-4 Turbo, 5 s first, 10 s only if 5 s is approved; (3) re-render the final select at higher quality only after picture lock.

---

### P-S001 — shot S001 (0:00–0:06) · PoC
- Mode: text-to-image keyframe → image-to-video
- Model / duration / ratio: Gen-4 Turbo · 5 s (then 10 s if approved) · 16:9
- Prompt: Wide symmetric view of a white birch forest in thick fog. A single taut ochre-gold thread is stretched horizontally between two birch trunks at chest height, centered in frame. Nothing moves except the faintest drift of fog. + STYLE
- Camera: locked-off, eye level
- Variants: 4 keyframes, 2 video takes
- Accept: thread clean and continuous, no flicker, trunks stable, no extra threads

### P-S002 — shot S002 (0:06–0:10) · PoC
- Mode: image-to-video from a macro keyframe
- Model / duration: Gen-4 Turbo · 5 s
- Prompt: Extreme close-up of an ochre-gold thread under tension, individual fibers visible, one bead of condensation slowly forming on it, pale fog behind, very slow push-in. + STYLE
- Accept: fibers stable, no morphing, condensation subtle

### P-S006 — shot S006 (0:20–0:26) · PoC
- Mode: image-to-video from the approved S001 keyframe, edited to add threads (generate a new keyframe with the same composition)
- Model / duration: Gen-4 Turbo · 5 s, used at 6 s with slight slow-down
- Prompt: The same white birch forest, now many ochre-gold threads connect many trunks into an irregular web receding into the fog. Slow lateral track to the right. + STYLE
- Accept: web reads clearly, consistent with S001

### P-S007 — shot S007 (0:26–0:31) · PoC
- Mode: image-to-video
- Model / duration: Gen-4 Turbo · 5 s
- Prompt: One ochre-gold thread pulls taut toward the camera as the camera slowly dollies backward; the forest recedes and the fog thickens, light dims slightly. + STYLE
- Accept: movement slow, no snapping or stretching artifacts

### P-S013 — shot S013 (1:35–1:55)
- Prompt: A human spine rendered as a smooth white sculptural column of thirty-three stacked segments standing upright among birch trunks, like a museum sculpture in a forest, slow orbit. Abstract, not medical. + STYLE
- Note: models miscount; the narration does not depend on an exact visible count. Do not claim 33 visible segments on screen.

### P-S018 — shot S018 (2:55–3:15)
- Prompt: A white seamless void. Floating at different depths: an analog clock, a single vertebra, a vinyl record, a sheet of old paper. Fine ochre-gold threads connect them. Very slow drift. + STYLE (replace forest with white void)

### P-S023 — shot S023 (5:05–5:40) · stills
- Two keyframes, same composition: (a) forest at dusk with one birch lit by a soft pool of light, (b) the same frame with the light gone. Cross-fade in edit.

### P-S028 — shot S028 (8:10–8:30)
- Prompt: A single ochre-gold thread between two birches holds a small grey river stone hanging from its center; the thread bends slightly under the weight; still air. + STYLE

### P-S034 — shot S034 (11:00–11:30) · overlay
- Prompt: Fine ochre-gold threads grow slowly outward from the center of a dark frame, branching like roots, on pure black. (Composited over Musashi's screen capture.)

### P-S036 — shot S036 (11:55–12:20) · stills
- Five keyframes, same locked composition, threads removed step by step until one remains (use image editing / inpainting on the previous frame).

### P-S037 — shot S037 (12:20–12:45)
- Prompt: The last ochre-gold thread between two birches goes slack and slowly falls into fresh snow on the forest floor; fog; stillness after. + STYLE

### P-S038 — S038 is the end frame of S037, held. No generation.

## Result log
| Prompt | Asset IDs | Keeper | Credits used | Date |
|---|---|---|---|---|
