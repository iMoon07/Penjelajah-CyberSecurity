#!/usr/bin/env python3
"""OCR screenshot helper for PortSwigger lab writeups.

Goal: read EVERYTHING in a screenshot and print the full text. This tool does
NOT try to understand or cherry-pick fields (no hardcoded payloads/status/etc).
It only maximizes OCR quality and dumps the complete text; the human/agent then
reads it and decides what matters.

How it maximizes quality: each image is rendered through several preprocessing
variants (grayscale -> upscale 2x/3x -> autocontrast -> threshold -> denoise),
each OCR'd with multiple page-segmentation modes. The variant that produces the
most text (the most complete read) is printed in full.

Dependencies: Pillow + the `tesseract` binary on PATH. No pytesseract needed.

Usage:
    python3 Tools/ocr_screenshot.py <image> [<image> ...]
    python3 Tools/ocr_screenshot.py --all <dir> [<dir> ...]
    python3 Tools/ocr_screenshot.py --json <image> ...      # full text as JSON
    python3 Tools/ocr_screenshot.py --variants <image> ...  # show every variant
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageFilter, ImageOps


# ---------------------------------------------------------------------------
# Preprocessing variants (mild -> aggressive).
# ---------------------------------------------------------------------------

def _gray(im: Image.Image) -> Image.Image:
    return im.convert("L")


def _upscale(im: Image.Image, factor: int) -> Image.Image:
    w, h = im.size
    return im.resize((w * factor, h * factor), Image.LANCZOS)


def _autocontrast(im: Image.Image) -> Image.Image:
    return ImageOps.autocontrast(im, cutoff=1)


def _threshold(im: Image.Image, level: int) -> Image.Image:
    return im.point(lambda p: 0 if p < level else 255)


def _median_denoise(im: Image.Image) -> Image.Image:
    return im.filter(ImageFilter.MedianFilter(size=3))


def variants(im: Image.Image):
    """Yield (name, prepared_image) tuples."""
    base = _gray(im)
    for scale in (2, 3):
        up = _autocontrast(_upscale(base, scale))
        yield f"up{scale}-auto", up
        yield f"up{scale}-thr140", _threshold(up, 140)
        yield f"up{scale}-thr160", _threshold(up, 160)
        yield f"up{scale}-denoise", _median_denoise(up)


# ---------------------------------------------------------------------------
# OCR
# ---------------------------------------------------------------------------

def ocr_image(img: Image.Image, psm: int = 6) -> str:
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tf:
        path = tf.name
    try:
        img.save(path)
        proc = subprocess.run(
            ["tesseract", path, "-", "--psm", str(psm)],
            capture_output=True,
            text=True,
        )
        return proc.stdout
    finally:
        Path(path).unlink(missing_ok=True)


def ocr_all_variants(path: Path) -> list[tuple[str, str]]:
    im = Image.open(path)
    out: list[tuple[str, str]] = []
    for name, prep in variants(im):
        for psm in (6, 4, 3):
            out.append((f"{name}-psm{psm}", ocr_image(prep, psm)))
    return out


def _score(text: str) -> int:
    """Completeness heuristic: count non-whitespace characters."""
    return sum(1 for c in text if not c.isspace())


def best_variant(results: list[tuple[str, str]]) -> tuple[str, str]:
    """Return the (name, text) with the most extracted content."""
    return max(results, key=lambda r: _score(r[1]))


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def process(path: Path, show_variants: bool, as_json: bool) -> dict | None:
    results = ocr_all_variants(path)
    name, text = best_variant(results)

    if as_json:
        payload = {"image": str(path), "variant": name, "text": text}
        if show_variants:
            payload["variants"] = {n: t for n, t in results}
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return payload

    print(f"==================== {path.name}  [{name}] ====================")
    print(text.rstrip())
    if show_variants:
        for n, t in results:
            print(f"\n----- variant {n} -----")
            print(t.rstrip())
    print()
    return None


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(
        description="Maximal full-text OCR for lab screenshots (no field picking)."
    )
    ap.add_argument("images", nargs="+", help="image file(s), or dirs with --all")
    ap.add_argument("--all", action="store_true", help="treat each arg as a directory")
    ap.add_argument("--json", action="store_true", help="emit full text as JSON")
    ap.add_argument(
        "--variants", action="store_true", help="also print every variant's text"
    )
    args = ap.parse_args(argv)

    paths: list[Path] = []
    for a in args.images:
        p = Path(a)
        if args.all and p.is_dir():
            paths.extend(sorted(p.glob("*.png")))
        elif p.is_dir():
            paths.extend(sorted(p.glob("*.png")))
        else:
            paths.append(p)

    if not paths:
        print("no images found", file=sys.stderr)
        return 2

    for p in paths:
        process(p, args.variants, args.json)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))