from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageChops
import textwrap

ROOT = Path(__file__).resolve().parents[1]
CAPTURES = ROOT / "assets" / "demo-captures"
THEME_CAPTURES = ROOT / "assets" / "theme-full-captures"
DEMO_SOURCE = ROOT / "assets" / "demo-source"
OUT = ROOT / "assets" / "data-craft-demo-45s.gif"

W, H = 960, 540
FPS = 8
TIME_SCALE = 1.15
FRAME_MS = int(1000 / FPS)

PAPER = (246, 244, 238)
PAPER_2 = (238, 232, 218)
INK = (23, 20, 15)
MUTED = (112, 103, 91)
ACCENT = (196, 113, 26)
DARK = (18, 16, 13)
WHITE = (255, 255, 255)
SAMPLE_CHART_1 = DEMO_SOURCE / "sample_graph1.png"
SAMPLE_CHART_2 = DEMO_SOURCE / "sample_graph2.png"
SAMPLE_CHART_3 = DEMO_SOURCE / "sample_graph3.png"


def font(size, bold=False):
    candidates = [
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/georgiab.ttf" if bold else "C:/Windows/Fonts/georgia.ttf",
    ]
    for candidate in candidates:
        try:
            return ImageFont.truetype(candidate, size)
        except OSError:
            pass
    return ImageFont.load_default()


F_TITLE = font(58, True)
F_H2 = font(42, True)
F_BODY = font(24)
F_SMALL = font(16)
F_MONO = font(18)
F_TINY = font(13)


def blank(bg=PAPER):
    return Image.new("RGB", (W, H), bg)


def draw_wrapped(draw, text, xy, width, fnt, fill, spacing=8):
    avg = max(1, int(fnt.size * 0.52))
    chars = max(10, width // avg)
    y = xy[1]
    for para in text.split("\n"):
        if not para.strip():
            y += fnt.size
            continue
        for line in textwrap.wrap(para, chars):
            draw.text((xy[0], y), line, font=fnt, fill=fill)
            y += fnt.size + spacing
    return y


def add_footer(draw, left="data-craft", right="github.com/yixiliu617/data-craft"):
    draw.line((54, H - 44, W - 54, H - 44), fill=(218, 211, 196), width=1)
    draw.text((54, H - 31), left, font=F_SMALL, fill=MUTED)
    rw = draw.textlength(right, font=F_SMALL)
    draw.text((W - 54 - rw, H - 31), right, font=F_SMALL, fill=MUTED)


def title_slide(kicker, title, deck):
    im = blank()
    d = ImageDraw.Draw(im)
    d.text((58, 52), kicker.upper(), font=F_SMALL, fill=ACCENT)
    draw_wrapped(d, title, (58, 112), 790, F_TITLE, INK, spacing=6)
    draw_wrapped(d, deck, (60, 328), 760, F_BODY, (64, 58, 50), spacing=8)
    add_footer(d)
    return im


def two_panel_slide(kicker, title, left, right):
    im = blank()
    d = ImageDraw.Draw(im)
    d.text((58, 46), kicker.upper(), font=F_SMALL, fill=ACCENT)
    draw_wrapped(d, title, (58, 86), 820, F_H2, INK, spacing=4)
    y0 = 236
    d.rectangle((58, y0, 450, H - 76), fill=PAPER_2, outline=(218, 211, 196))
    d.rectangle((486, y0, W - 58, H - 76), fill=(255, 250, 240), outline=(218, 211, 196))
    draw_wrapped(d, left, (82, y0 + 28), 330, F_MONO, INK, spacing=6)
    draw_wrapped(d, right, (512, y0 + 28), 360, F_BODY, INK, spacing=8)
    add_footer(d)
    return im


def screenshot_slide(path, label, title, subtitle):
    base = Image.open(path).convert("RGB")
    base.thumbnail((W - 110, 285), Image.Resampling.LANCZOS)
    im = blank()
    d = ImageDraw.Draw(im)
    d.text((54, 36), label.upper(), font=F_SMALL, fill=ACCENT)
    d.text((54, 64), title, font=F_H2, fill=INK)
    d.text((54, 116), subtitle, font=F_SMALL, fill=MUTED)
    x = (W - base.width) // 2
    y = 150
    shadow = Image.new("RGBA", (base.width + 20, base.height + 20), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.rectangle((10, 10, base.width + 10, base.height + 10), fill=(0, 0, 0, 50))
    shadow = shadow.filter(ImageFilter.GaussianBlur(8))
    im.paste(shadow.convert("RGB"), (x - 10, y - 10))
    im.paste(base, (x, y))
    add_footer(d, left="Theme preview", right=Path(path).name)
    return im


def theme_preview_slide(path, title, subtitle, progress=0.0, section_label="Top of report"):
    base = Image.open(path).convert("RGB")
    im = blank()
    d = ImageDraw.Draw(im)
    d.text((54, 34), "SIX VISUAL LANGUAGES".upper(), font=F_SMALL, fill=ACCENT)
    d.text((54, 62), title, font=F_H2, fill=INK)
    d.text((54, 114), f"{subtitle} · {section_label}", font=F_SMALL, fill=MUTED)
    box = (92, 138, 868, 466)
    x1, y1, x2, y2 = box
    panel_w, panel_h = x2 - x1, y2 - y1
    scale = panel_w / base.width
    resized = base.resize((panel_w, max(panel_h + 1, int(base.height * scale))), Image.Resampling.LANCZOS)
    max_y = max(0, resized.height - panel_h)
    y = int(max_y * max(0, min(1, progress)))
    crop = resized.crop((0, y, panel_w, y + panel_h))
    mask = Image.new("L", (panel_w, panel_h), 0)
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle((0, 0, panel_w, panel_h), radius=12, fill=255)
    im.paste(crop, (x1, y1), mask)
    d.rounded_rectangle(box, radius=12, outline=(210, 198, 176), width=1)
    add_footer(d, left="Theme preview", right=Path(path).name)
    return im


def trim_capture_to_report(base):
    bg = base.getpixel((base.width - 1, base.height - 1))
    diff = ImageChops.difference(base, Image.new("RGB", base.size, bg)).convert("L")
    mask = diff.point(lambda p: 255 if p > 10 else 0)
    bbox = mask.getbbox()
    if not bbox:
        return base

    left, top, right, bottom = bbox
    pad_x = 24
    pad_y = 24
    left = max(0, left - pad_x)
    top = max(0, top - pad_y)
    right = min(base.width, right + pad_x)
    bottom = min(base.height, bottom + pad_y)
    return base.crop((left, top, right, bottom))


def theme_preview_pair_slide(path, title, subtitle, pair=0):
    base = trim_capture_to_report(Image.open(path).convert("RGB"))
    im = blank()
    d = ImageDraw.Draw(im)
    d.text((54, 34), "SIX VISUAL LANGUAGES".upper(), font=F_SMALL, fill=ACCENT)
    d.text((54, 62), title, font=F_H2, fill=INK)
    d.text((54, 114), subtitle, font=F_SMALL, fill=MUTED)

    panels = [(58, 148, 458, 452), (502, 148, 902, 452)]
    part_start = 0 if pair == 0 else 2
    part_h = base.height / 4
    for panel_idx, box in enumerate(panels):
        part = part_start + panel_idx
        x1, y1, x2, y2 = box
        panel_w, panel_h = x2 - x1, y2 - y1
        crop_top = int(part * part_h)
        crop_bottom = int(base.height if part == 3 else (part + 1) * part_h)
        crop = base.crop((0, crop_top, base.width, crop_bottom))
        fitted = ImageOps.contain(crop, (panel_w - 18, panel_h - 42), Image.Resampling.LANCZOS)

        rounded_box(d, box, (255, 250, 240), (210, 198, 176), width=1, radius=12)
        d.text((x1 + 14, y1 + 12), f"Part {part + 1} / 4", font=F_TINY, fill=ACCENT)
        px = x1 + (panel_w - fitted.width) // 2
        py = y1 + 38 + ((panel_h - 42) - fitted.height) // 2
        im.paste(fitted, (px, py))
        d.rounded_rectangle((px, py, px + fitted.width, py + fitted.height), radius=6, outline=(226, 216, 198), width=1)

    add_footer(d, left="Theme preview", right=Path(path).name)
    return im


def rounded_box(draw, xy, fill, outline, width=2, radius=16):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)


def workflow_diagram_slide():
    im = blank()
    d = ImageDraw.Draw(im)
    d.text((54, 34), "WORKFLOW CHANGE".upper(), font=F_SMALL, fill=ACCENT)
    draw_wrapped(d, "From messy data piles to agentic briefings.", (54, 62), 760, F_H2, INK, spacing=3)

    left = (54, 172, 448, 454)
    right = (512, 172, 906, 454)
    rounded_box(d, left, (255, 250, 240), (218, 211, 196), width=2, radius=22)
    rounded_box(d, right, (247, 239, 224), (196, 113, 26), width=2, radius=22)

    d.text((78, 194), "Before", font=F_BODY, fill=INK)
    d.text((536, 194), "After", font=F_BODY, fill=INK)

    # Left: warm messy-data illustration.
    d.text((80, 228), "Messy inputs everywhere.", font=F_SMALL, fill=MUTED)
    messy = [
        (82, 256, 176, 304, -7, (241, 226, 202), "Excel"),
        (192, 248, 308, 300, 6, (247, 238, 218), "Notes"),
        (86, 318, 206, 370, 5, (236, 221, 198), "Screenshot"),
        (268, 318, 406, 380, -5, (248, 241, 228), "Raw table"),
        (286, 258, 408, 306, 9, (241, 226, 202), "Chart"),
        (118, 286, 222, 336, -3, (250, 240, 222), "Tabs"),
        (240, 288, 342, 336, 4, (238, 226, 206), "PDF"),
    ]
    for x1, y1, x2, y2, _rot, fill, label in messy:
        d.rounded_rectangle((x1, y1, x2, y2), radius=8, fill=fill, outline=(200, 184, 160), width=2)
        d.text((x1 + 12, y1 + 10), label, font=F_SMALL, fill=INK)
        if label in {"Excel", "Chart"}:
            base_y = y2 - 16
            for j, h in enumerate([16, 28, 22]):
                d.rectangle((x1 + 18 + j * 20, base_y - h, x1 + 30 + j * 20, base_y), fill=[ACCENT, (177, 129, 79), (129, 94, 61)][j])
        if label == "Raw table":
            for yy in range(y1 + 32, y2 - 8, 14):
                d.line((x1 + 12, yy, x2 - 12, yy), fill=(218, 202, 176), width=1)
            for xx in range(x1 + 40, x2 - 12, 40):
                d.line((xx, y1 + 28, xx, y2 - 10), fill=(218, 202, 176), width=1)

    # Frustrated human at the bottom, mirroring the happy human on the right.
    hx, hy = 230, 410
    d.ellipse((hx - 22, hy - 36, hx + 22, hy + 8), fill=(246, 202, 160), outline=INK, width=2)
    d.arc((hx - 11, hy - 16, hx + 11, hy + 4), 200, 340, fill=INK, width=2)
    d.line((hx, hy + 8, hx, hy + 42), fill=INK, width=3)
    d.text((96, 410), "formatting\nbottleneck", font=F_SMALL, fill=MUTED)
    d.text((266, 410), "buried under\nsource chaos", font=F_SMALL, fill=MUTED)

    # Right: clean warm pipeline.
    d.text((536, 228), "Structured inputs become\none polished artifact.", font=F_SMALL, fill=MUTED)
    inputs = [
        (546, 270, 620, 302, "CSV"),
        (546, 314, 620, 346, "Notes"),
        (546, 358, 620, 390, "Links"),
    ]
    center = (662, 294, 762, 370)
    output = (806, 262, 890, 390)
    for x1, y1, x2, y2, text in inputs:
        rounded_box(d, (x1, y1, x2, y2), (255, 250, 240), (218, 211, 196), width=1, radius=9)
        d.text((x1 + 14, y1 + 8), text, font=F_SMALL, fill=INK)
        d.line((x2, (y1 + y2) // 2, center[0], 332), fill=(196, 113, 26), width=2)

    rounded_box(d, center, (255, 244, 226), (196, 113, 26), width=2, radius=18)
    d.text((684, 308), "Agents", font=F_SMALL, fill=INK)
    d.text((676, 334), "data-craft", font=F_SMALL, fill=ACCENT)
    d.line((center[2], 332, output[0], 326), fill=(196, 113, 26), width=3)

    rounded_box(d, output, (255, 250, 240), (196, 113, 26), width=2, radius=12)
    d.text((816, 278), "HTML", font=F_SMALL, fill=ACCENT)
    d.rectangle((816, 308, 870, 318), fill=ACCENT)
    d.rectangle((816, 328, 860, 336), fill=(177, 129, 79))
    d.rectangle((816, 348, 874, 356), fill=(129, 94, 61))

    # Smiling human receiving the clean artifact.
    sx, sy = 720, 410
    d.ellipse((sx - 22, sy - 36, sx + 22, sy + 8), fill=(246, 202, 160), outline=INK, width=2)
    d.arc((sx - 11, sy - 20, sx + 11, sy - 2), 20, 160, fill=INK, width=2)
    d.line((sx, sy + 8, sx, sy + 42), fill=INK, width=3)
    d.text((768, 408), "human focuses\non judgment", font=F_SMALL, fill=MUTED)

    add_footer(d)
    return im


def before_after_report_slide():
    im = blank()
    d = ImageDraw.Draw(im)
    d.text((54, 34), "BEFORE / AFTER".upper(), font=F_SMALL, fill=ACCENT)
    d.text((54, 62), "Ask for a briefing. Get an elegant report.", font=F_H2, fill=INK)

    left = (54, 140, 448, 456)
    right = (512, 140, 906, 456)
    rounded_box(d, left, (255, 250, 240), (218, 211, 196))
    rounded_box(d, right, (238, 232, 218), (196, 113, 26))
    d.text((78, 162), "Before: raw AI output", font=F_BODY, fill=INK)
    d.text((536, 162), "After: data-craft Sand Hill", font=F_BODY, fill=INK)

    # Ugly raw result.
    d.rectangle((82, 214, 420, 246), fill=(235, 235, 235), outline=(160, 160, 160))
    d.text((94, 221), "Summary: The market is growing fast...", font=F_SMALL, fill=(70, 70, 70))
    for i, y in enumerate([268, 296, 324, 352]):
        d.rectangle((82, y, 420, y + 14), fill=(210 + i * 8, 220, 235), outline=None)
    d.text((94, 386), "Chart pasted separately.\nSources unclear.\nNo visual hierarchy.", font=F_SMALL, fill=MUTED)

    # Elegant Sand Hill report.
    d.text((536, 216), "The AI Coding Tools Race", font=F_BODY, fill=INK)
    d.text((536, 252), "A chart essay with sources, caveats,\nand a real visual hierarchy.", font=F_SMALL, fill=MUTED)
    chart_x, chart_y = 548, 326
    for i, h in enumerate([42, 76, 58, 96]):
        x = chart_x + i * 54
        d.rectangle((x, chart_y + 100 - h, x + 34, chart_y + 100), fill=[ACCENT, (44, 90, 122), (90, 106, 78), (138, 58, 58)][i])
    d.line((548, 426, 760, 426), fill=(218, 211, 196), width=2)
    d.text((786, 320), "Methodology\n& sources", font=F_SMALL, fill=ACCENT)
    d.text((786, 364), "estimates\nlabeled", font=F_SMALL, fill=MUTED)

    add_footer(d)
    return im


def paste_scroll_panel(im, source_path, box, progress=0.0, label=None):
    d = ImageDraw.Draw(im)
    x1, y1, x2, y2 = box
    panel_w, panel_h = x2 - x1, y2 - y1
    rounded_box(d, box, (255, 250, 240), (218, 211, 196), width=1, radius=12)
    src = Image.open(source_path).convert("RGB")
    scale = panel_w / src.width
    resized = src.resize((panel_w, max(panel_h + 1, int(src.height * scale))), Image.Resampling.LANCZOS)
    max_y = max(0, resized.height - panel_h)
    y = int(max_y * max(0, min(1, progress)))
    crop = resized.crop((0, y, panel_w, y + panel_h))
    mask = Image.new("L", (panel_w, panel_h), 0)
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle((0, 0, panel_w, panel_h), radius=12, fill=255)
    im.paste(crop, (x1, y1), mask)
    d.rounded_rectangle(box, radius=12, outline=(218, 211, 196), width=1)
    # warm, thin scroll bar
    bar_x = x2 - 10
    d.rounded_rectangle((bar_x, y1 + 12, bar_x + 3, y2 - 12), radius=2, fill=(226, 216, 198))
    handle_h = max(34, int((panel_h / max(panel_h, resized.height)) * (panel_h - 24)))
    handle_y = y1 + 12 + int((panel_h - 24 - handle_h) * progress)
    d.rounded_rectangle((bar_x - 1, handle_y, bar_x + 4, handle_y + handle_h), radius=3, fill=ACCENT)
    if label:
        d.text((x1 + 12, y1 + 10), label, font=F_TINY, fill=ACCENT)


def plain_ai_text_panel(im, box, progress=0.0):
    d = ImageDraw.Draw(im)
    x1, y1, x2, y2 = box
    panel_w, panel_h = x2 - x1, y2 - y1
    rounded_box(d, box, (255, 250, 240), (218, 211, 196), width=1, radius=12)
    long_text = (
        "User: do a deep analysis on AI coding agents and their competitive landscape\n\n"
        "AI response:\n"
        "The AI coding agent market is becoming increasingly competitive. Key players include Cursor, Claude Code, "
        "Codex, GitHub Copilot, Replit, Devin, OpenHands, Cline, Aider, and other open-source tools. These products "
        "compete across model quality, developer workflow integration, repository understanding, terminal execution, "
        "debugging ability, reviewability, and enterprise adoption.\n\n"
        "The market can be divided into several categories. First, IDE-native assistants. Second, terminal-native agents. "
        "Third, autonomous software engineering systems. Fourth, open-source agent frameworks. Fifth, enterprise coding "
        "assistants bundled into larger productivity suites.\n\n"
        "The core competitive variables are context, trust, speed, price, model access, distribution, and workflow depth. "
        "Benchmarks are useful but incomplete. In real workflows, developers care about whether an agent understands the "
        "repo, runs tests, explains diffs, recovers from errors, and fits team permissions.\n\n"
        "Risks include hallucinated changes, broken tests, security issues, tool overreach, data privacy concerns, and "
        "unclear ROI. The likely winners will be products that move from autocomplete to workflow ownership."
    )
    text_im = Image.new("RGB", (panel_w, 720), (255, 250, 240))
    td = ImageDraw.Draw(text_im)
    td.text((18, 18), "Plain text answer", font=F_TINY, fill=ACCENT)
    draw_wrapped(td, long_text, (18, 48), panel_w - 46, F_TINY, INK, spacing=5)
    max_y = max(0, text_im.height - panel_h)
    y = int(max_y * max(0, min(1, progress)))
    crop = text_im.crop((0, y, panel_w, y + panel_h))
    mask = Image.new("L", (panel_w, panel_h), 0)
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle((0, 0, panel_w, panel_h), radius=12, fill=255)
    im.paste(crop, (x1, y1), mask)
    d.rounded_rectangle(box, radius=12, outline=(218, 211, 196), width=1)
    bar_x = x2 - 10
    d.rounded_rectangle((bar_x, y1 + 12, bar_x + 3, y2 - 12), radius=2, fill=(226, 216, 198))
    handle_h = 70
    handle_y = y1 + 12 + int((panel_h - 24 - handle_h) * progress)
    d.rounded_rectangle((bar_x - 1, handle_y, bar_x + 4, handle_y + handle_h), radius=3, fill=ACCENT)


def real_result_comparison_slide(progress=0.0):
    im = blank()
    d = ImageDraw.Draw(im)
    d.text((54, 34), "BEFORE / AFTER".upper(), font=F_SMALL, fill=ACCENT)
    draw_wrapped(d, "Same ask. Very different artifact.", (54, 62), 780, F_H2, INK, spacing=2)
    d.text((58, 128), "Ask: do a deep analysis on AI coding agents and their competitive landscape.", font=F_SMALL, fill=MUTED)
    d.text((70, 168), "Plain AI reply", font=F_BODY, fill=INK)
    d.text((520, 168), "data-craft HTML briefing", font=F_BODY, fill=INK)
    plain_ai_text_panel(im, (58, 206, 440, 454), progress)
    paste_scroll_panel(im, DEMO_SOURCE / "AI_coding_tool1.png", (512, 206, 906, 454), progress, label="Sand Hill")
    add_footer(d)
    return im


def information_package_slide(step=6):
    im = blank()
    d = ImageDraw.Draw(im)
    d.text((54, 34), "FULL BRIEFING".upper(), font=F_SMALL, fill=ACCENT)
    draw_wrapped(d, "Ask for a briefing. All information combined.", (54, 62), 780, F_H2, INK, spacing=2)
    y0 = 172
    items = [
        ("Charts", "visual comparisons, trends, composition"),
        ("Graphs", "relationships, networks, maps, flows"),
        ("Tables", "dense facts without losing structure"),
        ("Notes", "narrative, caveats, and interpretation"),
        ("Sources", "methodology footer for every figure"),
        ("Estimates", "labeled in the chart, not hidden later"),
    ]
    for i, (title, desc) in enumerate(items):
        x = 78 + (i % 3) * 284
        y = y0 + (i // 3) * 132
        active = i < step
        fill = (255, 250, 240) if active else (239, 234, 224)
        outline = ACCENT if active else (218, 211, 196)
        rounded_box(d, (x, y, x + 238, y + 94), fill, outline, width=2 if active else 1, radius=16)
        if active:
            d.ellipse((x + 16, y + 20, x + 40, y + 44), fill=ACCENT)
            d.line((x + 22, y + 32, x + 28, y + 38), fill=WHITE, width=3)
            d.line((x + 28, y + 38, x + 36, y + 26), fill=WHITE, width=3)
        else:
            d.ellipse((x + 16, y + 20, x + 40, y + 44), outline=(190, 180, 164), width=2)
        d.text((x + 52, y + 18), title, font=F_BODY, fill=INK)
        draw_wrapped(d, desc, (x + 52, y + 50), 160, F_TINY, MUTED, spacing=3)
    add_footer(d)
    return im


def warm_recolor_dark_chart(src):
    src = src.convert("RGBA")
    out = Image.new("RGBA", src.size)
    pixels = src.load()
    out_pixels = out.load()

    for y in range(src.height):
        for x in range(src.width):
            r, g, b, a = pixels[x, y]
            if a == 0:
                out_pixels[x, y] = (r, g, b, a)
                continue

            mx = max(r, g, b)
            mn = min(r, g, b)
            sat = mx - mn

            if mx < 24:
                out_pixels[x, y] = (*PAPER, a)
            elif sat < 16 and mx < 78:
                out_pixels[x, y] = (218, 211, 196, a)
            elif sat < 22 and mx < 150:
                out_pixels[x, y] = (*MUTED, a)
            elif sat < 18 and mx >= 150:
                out_pixels[x, y] = (*INK, a)
            else:
                out_pixels[x, y] = (r, g, b, a)

    return out.convert("RGB")


def paste_full_chart(im, path, box, label=None, warm=False):
    d = ImageDraw.Draw(im)
    x1, y1, x2, y2 = box
    panel_w, panel_h = x2 - x1, y2 - y1
    rounded_box(d, box, (255, 250, 240), (218, 211, 196), width=1, radius=14)
    src = Image.open(path).convert("RGB")
    if warm:
        src = warm_recolor_dark_chart(src)
    fitted = ImageOps.contain(src, (panel_w - 18, panel_h - 34), Image.Resampling.LANCZOS)
    px = x1 + (panel_w - fitted.width) // 2
    py = y1 + 24 + ((panel_h - 34) - fitted.height) // 2
    im.paste(fitted, (px, py))
    d.rounded_rectangle((px, py, px + fitted.width, py + fitted.height), radius=6, outline=(226, 216, 198), width=1)
    if label:
        d.text((x1 + 12, y1 + 8), label, font=F_TINY, fill=ACCENT)


def elegant_charts_slide(step=3):
    im = blank()
    d = ImageDraw.Draw(im)
    d.text((54, 34), "VISUAL DISPLAY".upper(), font=F_SMALL, fill=ACCENT)
    draw_wrapped(d, "Elegant charts for smart visual display.", (54, 62), 780, F_H2, INK, spacing=2)
    charts = [
        (SAMPLE_CHART_2, (54, 154, 344, 448), "Valuation + market structure", False),
        (SAMPLE_CHART_1, (370, 154, 660, 448), "AI coding agents", False),
        (SAMPLE_CHART_3, (686, 154, 906, 448), "Robot specs", True),
    ]
    for idx, (path, box, label, warm) in enumerate(charts):
        if idx < step:
            paste_full_chart(im, path, box, label, warm=warm)
        else:
            rounded_box(d, box, (247, 239, 224), (218, 211, 196), width=1, radius=14)
            d.text((box[0] + 12, box[1] + 8), label, font=F_TINY, fill=(166, 154, 133))
    add_footer(d)
    return im


def draw_lightbulb(d):
    d.ellipse((144, 196, 184, 236), fill=(255,244,226), outline=ACCENT, width=2)
    d.ellipse((157, 204, 171, 218), outline=ACCENT, width=2)
    d.line((164, 218, 164, 224), fill=ACCENT, width=2)
    d.rectangle((158, 224, 170, 228), fill=ACCENT)
    d.line((152, 210, 148, 210), fill=ACCENT, width=2)
    d.line((176, 210, 180, 210), fill=ACCENT, width=2)
    d.line((154, 200, 151, 197), fill=ACCENT, width=2)
    d.line((174, 200, 177, 197), fill=ACCENT, width=2)


def full_package_slide(step=4):
    im = blank()
    d = ImageDraw.Draw(im)
    d.text((54, 34), "FULL PACKAGE".upper(), font=F_SMALL, fill=ACCENT)
    draw_wrapped(d, "Ask for a full package, not just a part.", (54, 62), 780, F_H2, INK, spacing=2)
    # Idea human
    x0, y0 = 110, 292
    d.ellipse((x0-24,y0-54,x0+24,y0-6), fill=(246,202,160), outline=INK, width=2)
    d.arc((x0-12,y0-32,x0+12,y0-14), 20, 160, fill=INK, width=2)
    d.line((x0,y0-6,x0,y0+56), fill=INK, width=3)
    d.line((x0, y0+10, x0-40, y0+30), fill=INK, width=3)
    d.line((x0, y0+10, x0+38, y0+26), fill=INK, width=3)
    d.line((x0, y0+56, x0-28, y0+98), fill=INK, width=3)
    d.line((x0, y0+56, x0+28, y0+98), fill=INK, width=3)
    if step >= 2:
        d.text((74, 410), "interesting\nidea", font=F_SMALL, fill=MUTED)
        draw_lightbulb(d)
    if step >= 3:
        d.line((172, 276, 292, 292), fill=ACCENT, width=3)
        rounded_box(d, (292, 184, 646, 402), (255,250,240), (196,113,26), width=2, radius=22)
        d.text((320, 210), "AI agent + data-craft", font=F_BODY, fill=INK)
        draw_wrapped(d, "The agent handles themes, layouts, charts, prose, and source discipline.", (322, 258), 285, F_SMALL, MUTED, spacing=5)
    if step >= 4:
        rounded_box(d, (742, 214, 872, 372), (255,250,240), (196,113,26), width=2, radius=14)
        d.text((766, 234), "HTML", font=F_SMALL, fill=ACCENT)
        d.rectangle((764, 270, 850, 282), fill=ACCENT)
        d.rectangle((764, 304, 836, 314), fill=(177,129,79))
        d.rectangle((764, 338, 858, 348), fill=(90,106,78))
        d.line((646, 292, 742, 292), fill=ACCENT, width=3)
        d.text((682, 402), "You stay focused\non the thinking.", font=F_BODY, fill=INK)
    add_footer(d)
    return im


def integrity_slide(step=5):
    im = blank()
    d = ImageDraw.Draw(im)
    d.text((54, 34), "DATA INTEGRITY".upper(), font=F_SMALL, fill=ACCENT)
    draw_wrapped(d, "Elegant data that is reliable.", (54, 62), 810, F_H2, INK, spacing=2)
    rounded_box(d, (62, 180, 440, 426), (255,250,240), (218,211,196), width=1, radius=18)
    draw_wrapped(d, '"If the number is wrong, the design is just a nicer way to lose credibility."', (90, 222), 300, F_BODY, INK, spacing=8)
    rounded_box(d, (514, 180, 906, 426), (247,239,224), (196,113,26), width=2, radius=18)
    d.text((544, 212), "Our solutions", font=F_BODY, fill=INK)
    details = ["Every figure gets a source", "Estimates are labeled", "Current data must be verified", "Methodology footer required", "Finance pieces avoid advice"]
    for i, item in enumerate(details):
        y = 262 + i * 30
        active = i < step
        if active:
            d.ellipse((548, y, 566, y+18), fill=ACCENT)
            d.line((553, y+9, 558, y+14), fill=WHITE, width=2)
            d.line((558, y+14, 564, y+4), fill=WHITE, width=2)
        else:
            d.ellipse((548, y, 566, y+18), outline=(190, 180, 164), width=2)
        d.text((578, y-1), item, font=F_SMALL, fill=INK if active else MUTED)
    add_footer(d)
    return im


def use_cases_slide(step=7):
    im = blank()
    d = ImageDraw.Draw(im)
    d.text((54, 34), "USE CASES".upper(), font=F_SMALL, fill=ACCENT)
    draw_wrapped(d, "For people who live in messy information.", (54, 62), 790, F_H2, INK, spacing=2)

    left = (58, 176, 436, 438)
    right = (502, 176, 902, 438)
    rounded_box(d, left, (247, 239, 224), (218, 211, 196), width=1, radius=16)
    rounded_box(d, right, (255, 250, 240), (218, 211, 196), width=1, radius=16)

    draw_wrapped(
        d,
        "Investors, Analysts, Builders, Operators, Students...\n\nAnyone tired of screenshot archaeology.",
        (86, 220),
        300,
        F_BODY,
        INK,
        spacing=10,
    )

    bubbles = [
        ("Market\nbriefings", (526, 194, 622, 236), (255, 244, 226)),
        ("Equity\ntearsheets", (652, 190, 756, 232), (241, 231, 211)),
        ("Dashboards", (786, 194, 876, 236), (244, 235, 218)),
        ("Industry\nmaps", (552, 258, 654, 300), (247, 239, 224)),
        ("CSV-to-\nreport", (718, 258, 820, 302), (255, 244, 226)),
        ("Visual\nnotes", (552, 308, 654, 348), (241, 231, 211)),
        ("Research\nmemos", (718, 308, 820, 348), (244, 235, 218)),
    ]
    for idx, (text, box, fill) in enumerate(bubbles):
        if idx >= step:
            continue
        d.rounded_rectangle(box, radius=18, fill=fill, outline=ACCENT, width=1)
        draw_wrapped(d, text, (box[0] + 12, box[1] + 9), box[2] - box[0] - 20, F_TINY, INK, spacing=1)

    people = [
        (572, 396, (246, 202, 160)),
        (640, 400, (236, 190, 144)),
        (710, 396, (246, 202, 160)),
        (780, 400, (236, 190, 144)),
        (842, 396, (246, 202, 160)),
    ]
    for x, y, skin in people:
        d.ellipse((x - 11, y - 38, x + 11, y - 16), fill=skin, outline=INK, width=2)
        d.arc((x - 6, y - 30, x + 6, y - 21), 20, 160, fill=INK, width=1)
        d.line((x, y - 16, x, y + 16), fill=INK, width=2)
        d.line((x, y - 6, x - 17, y + 4), fill=INK, width=2)
        d.line((x, y - 6, x + 17, y + 4), fill=INK, width=2)
        d.line((x, y + 16, x - 11, y + 26), fill=INK, width=2)
        d.line((x, y + 16, x + 11, y + 26), fill=INK, width=2)

    d.line((536, 424, 870, 424), fill=(218, 211, 196), width=2)
    add_footer(d)
    return im


def hold(frame, seconds):
    return [frame.copy() for _ in range(max(1, int(seconds * FPS * TIME_SCALE)))]


def make_frames():
    frames = []
    frames += hold(title_slide(
        "data-craft",
        "Data display and briefing, rebuilt for coding agents.",
        "Give an agent messy data, a topic, or a market question. Get back a designed HTML briefing."
    ), 2.5)

    frames += hold(workflow_diagram_slide(), 3.2)
    for p in [0.0, 0.18, 0.36, 0.54, 0.72, 0.9]:
        frames += hold(real_result_comparison_slide(p), 0.55)

    for step in range(1, 7):
        frames += hold(information_package_slide(step), 0.55)

    for step in range(1, 4):
        frames += hold(elegant_charts_slide(step), 0.75)
    frames += hold(elegant_charts_slide(), 1.0)

    for step in range(1, 5):
        frames += hold(full_package_slide(step), 0.8)

    for step in range(1, 6):
        frames += hold(integrity_slide(step), 0.5)
    frames += hold(integrity_slide(), 0.8)

    theme_info = [
        ("Sand Hill", "Longform research and chart essays", "sand-hill.png"),
        ("Pitch Black", "Product races and state-of-category dashboards", "pitch-black.png"),
        ("Trading Floor", "Finance tearsheets and dense KPI views", "trading-floor.png"),
        ("Helvetica Riot", "Culture, lawsuits, and sharp market drama", "helvetica-riot.png"),
        ("Sunday Press", "Consumer, hospitality, and brand stories", "sunday-press.png"),
        ("Apollo White", "Hard tech, semis, aerospace, and data centers", "apollo-white.png"),
    ]
    for title, subtitle, filename in theme_info:
        frames += hold(theme_preview_pair_slide(THEME_CAPTURES / filename, title, subtitle, 0), 1.0)
        frames += hold(theme_preview_pair_slide(THEME_CAPTURES / filename, title, subtitle, 1), 1.0)

    for step in range(1, 8):
        frames += hold(use_cases_slide(step), 0.45)
    frames += hold(use_cases_slide(), 0.9)

    frames += hold(title_slide(
        "Open source",
        "Try it. Break it. Tell me what workflow should exist next.",
        "GitHub: github.com/yixiliu617/data-craft"
    ), 2.5)
    return frames


def main():
    frames = make_frames()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    frames[0].save(
        OUT,
        save_all=True,
        append_images=frames[1:],
        duration=FRAME_MS,
        loop=0,
        optimize=True,
    )
    print(f"Saved {OUT}")
    print(f"Frames: {len(frames)}  Duration: {len(frames) / FPS:.1f}s")


if __name__ == "__main__":
    main()
