"""Local renderer: storyboard frames (PIL) -> 9:16 MP4 (ffmpeg). No network, no paid APIs.

This produces animatic-quality drafts: branded scene cards with captions, subtle zoom,
crossfades and a silent AAC track. Real footage/avatars plug in via the video provider later.
"""
from __future__ import annotations

import shutil
import subprocess
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from .brief import Brief
from .scripts import Script

W, H, FPS = 1080, 1920, 30
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
# Platform UI safe zone for 9:16 (keep text out of top 14% / bottom 20% / side 6%).
SAFE = dict(top=int(H * 0.14), bottom=int(H * 0.80), left=int(W * 0.06), right=int(W * 0.94))


class RenderError(RuntimeError):
    pass


def _hex(c: str) -> tuple[int, int, int]:
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))


def _wrap_draw(d: ImageDraw.ImageDraw, text: str, font, y: int, fill, max_chars: int) -> tuple[int, list]:
    boxes = []
    for line in textwrap.wrap(text, max_chars) or [""]:
        bbox = d.textbbox((0, 0), line, font=font)
        w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
        x = (W - w) // 2
        d.text((x, y), line, font=font, fill=fill)
        boxes.append((x, y, x + w, y + h))
        y += h + 24
    return y, boxes


def draw_scene(brief: Brief, script: Script, idx: int, out: Path) -> dict:
    sc = script.scenes[idx]
    bg, fg, accent = [_hex(c) for c in (brief.brand_colors + ["#111111", "#FFFFFF", "#FF5A36"])[:3]]
    img = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(img)
    # Product placeholder (real product footage replaces this in production)
    if sc.role in ("demo", "proof"):
        d.rounded_rectangle((W * 0.22, H * 0.44, W * 0.78, H * 0.70), radius=40, outline=accent, width=10)
        d.text((W // 2, int(H * 0.57)), "[PRODUCT SHOT]", font=ImageFont.truetype(FONT_REG, 44),
               fill=accent, anchor="mm")
    head = ImageFont.truetype(FONT_BOLD, 84 if len(sc.on_screen) < 30 else 66)
    cap = ImageFont.truetype(FONT_REG, 46)
    y, b1 = _wrap_draw(d, sc.on_screen, head, SAFE["top"] + 60, fg, 18)
    # Caption bar near bottom of safe zone
    cap_lines = textwrap.wrap(sc.voiceover, 34)
    cap_y = SAFE["bottom"] - 70 * len(cap_lines) - 40
    d.rectangle((SAFE["left"], cap_y - 24, SAFE["right"], SAFE["bottom"] - 16), fill=(0, 0, 0))
    _, b2 = _wrap_draw(d, sc.voiceover, cap, cap_y, (255, 255, 255), 34)
    # Labels
    small = ImageFont.truetype(FONT_REG, 30)
    d.text((SAFE["left"], SAFE["top"] - 50), f"{brief.brand} • {script.hypothesis_id} {script.angle}",
           font=small, fill=accent)
    if brief.is_spec_work:
        d.text((W // 2, SAFE["bottom"] + 40), "SPEC WORK • FICTIONAL BRAND", font=small, fill=fg, anchor="mm")
    img.save(out)
    return {"scene": idx, "role": sc.role, "text_boxes": b1 + b2}


def render_script(brief: Brief, script: Script, workdir: Path) -> dict:
    if not shutil.which("ffmpeg"):
        raise RenderError("ffmpeg not found on PATH")
    workdir.mkdir(parents=True, exist_ok=True)
    frames, layout = [], []
    for i in range(len(script.scenes)):
        p = workdir / f"{script.hypothesis_id}_s{i}.png"
        layout.append(draw_scene(brief, script, i, p))
        frames.append(p)

    xf = 0.3  # crossfade seconds
    durs = [s.seconds for s in script.scenes]
    # Pad each clip so the total after crossfades equals the script duration.
    clip_durs = [d + (xf if i < len(durs) - 1 else 0) for i, d in enumerate(durs)]
    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for p, d in zip(frames, clip_durs):
        cmd += ["-loop", "1", "-framerate", str(FPS), "-t", f"{d:.2f}", "-i", str(p)]
    total = sum(durs)
    cmd += ["-f", "lavfi", "-t", f"{total:.2f}", "-i", "anullsrc=r=48000:cl=stereo"]
    parts = []
    for i, d in enumerate(clip_durs):
        n = int(d * FPS)
        parts.append(f"[{i}:v]scale={W}:{H},zoompan=z='min(1+0.0008*on,1.06)':d={n}:"
                     f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={W}x{H}:fps={FPS},"
                     f"trim=duration={d:.2f},setpts=PTS-STARTPTS,format=yuv420p[v{i}]")
    prev, offset = "v0", 0.0
    for i in range(1, len(clip_durs)):
        offset += durs[i - 1]
        parts.append(f"[{prev}][v{i}]xfade=transition=fade:duration={xf}:offset={offset:.2f}[x{i}]")
        prev = f"x{i}"
    out = workdir / f"{brief.brand.replace(' ', '_')}_{script.hypothesis_id}_9x16.mp4"
    cmd += ["-filter_complex", ";".join(parts), "-map", f"[{prev}]", "-map", f"{len(frames)}:a",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", str(out)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RenderError(r.stderr[-2000:])
    return {"video": str(out), "frames": [str(f) for f in frames], "layout": layout,
            "target_duration": total}
