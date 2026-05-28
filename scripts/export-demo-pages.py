from pathlib import Path
from create_demo_gif import (
    title_slide,
    workflow_diagram_slide,
    real_result_comparison_slide,
    information_package_slide,
    elegant_charts_slide,
    full_package_slide,
    integrity_slide,
    use_cases_slide,
    two_panel_slide,
    theme_preview_pair_slide,
    PAPER,
    INK,
    F_SMALL,
)
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
THEME_CAPTURES = ROOT / "assets" / "theme-full-captures"
OUT_DIR = ROOT / "assets" / "demo-pages"
CONTACT = ROOT / "assets" / "demo-pages-contact-sheet.png"


def make_pages():
    pages = []
    pages.append((
        "01-title",
        title_slide(
            "data-craft",
            "Data display and briefing, rebuilt for coding agents.",
            "Give an agent messy data, a topic, or a market question. Get back a designed HTML briefing.",
        ),
    ))
    pages.append(("02-workflow-change", workflow_diagram_slide()))
    pages.append(("03-real-result-start", real_result_comparison_slide(0.0)))
    pages.append(("04-real-result-middle", real_result_comparison_slide(0.5)))
    pages.append(("05-real-result-end", real_result_comparison_slide(0.9)))
    pages.append(("06-all-information-combined", information_package_slide(6)))
    pages.append(("07-elegant-charts", elegant_charts_slide()))
    pages.append(("08-full-package", full_package_slide()))
    pages.append(("09-data-integrity", integrity_slide()))

    theme_info = [
        ("Sand Hill", "Longform research and chart essays", "sand-hill.png"),
        ("Pitch Black", "Product races and state-of-category dashboards", "pitch-black.png"),
        ("Trading Floor", "Finance tearsheets and dense KPI views", "trading-floor.png"),
        ("Helvetica Riot", "Culture, lawsuits, and sharp market drama", "helvetica-riot.png"),
        ("Sunday Press", "Consumer, hospitality, and brand stories", "sunday-press.png"),
        ("Apollo White", "Hard tech, semis, aerospace, and data centers", "apollo-white.png"),
    ]
    page_num = 10
    for title, subtitle, filename in theme_info:
        stem = filename.replace(".png", "").lower().replace("_", "-")
        pages.append((f"{page_num:02d}-{stem}-parts-1-2", theme_preview_pair_slide(THEME_CAPTURES / filename, title, subtitle, 0)))
        page_num += 1
        pages.append((f"{page_num:02d}-{stem}-parts-3-4", theme_preview_pair_slide(THEME_CAPTURES / filename, title, subtitle, 1)))
        page_num += 1

    pages.append((
        f"{page_num:02d}-use-cases",
        use_cases_slide(),
    ))
    page_num += 1
    pages.append((
        f"{page_num:02d}-cta",
        title_slide(
            "Open source",
            "Try it. Break it. Tell me what workflow should exist next.",
            "GitHub: github.com/yixiliu617/data-craft",
        ),
    ))
    return pages


def make_contact_sheet(pages):
    thumb_w, thumb_h = 320, 180
    cols = 3
    rows = (len(pages) + cols - 1) // cols
    pad = 28
    label_h = 38
    sheet = Image.new("RGB", (cols * thumb_w + (cols + 1) * pad, rows * (thumb_h + label_h) + (rows + 1) * pad), PAPER)
    d = ImageDraw.Draw(sheet)
    for idx, (name, im) in enumerate(pages):
        row, col = divmod(idx, cols)
        x = pad + col * (thumb_w + pad)
        y = pad + row * (thumb_h + label_h + pad)
        thumb = im.copy()
        thumb.thumbnail((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        sheet.paste(thumb, (x, y))
        d.text((x, y + thumb_h + 8), name, font=F_SMALL, fill=INK)
    return sheet


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for old in OUT_DIR.glob("*.png"):
        old.unlink()
    pages = make_pages()
    for name, im in pages:
        im.save(OUT_DIR / f"{name}.png")
    make_contact_sheet(pages).save(CONTACT)
    print(f"Saved {len(pages)} pages to {OUT_DIR}")
    print(f"Saved contact sheet to {CONTACT}")


if __name__ == "__main__":
    main()
