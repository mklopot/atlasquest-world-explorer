"""Generate AtlasQuest multi-resolution favicon.ico (16/24/32/48/64px),
SVG favicon, PNG icon sizes (16/32/48/180/192/512px), and site.webmanifest.
"""

from __future__ import annotations

import json
import struct
from pathlib import Path

import cv2
import numpy as np

WEB_DIR = Path(__file__).resolve().parent.parent / "web"
ICONS_DIR = WEB_DIR / "icons"


def render_globe_rgba(size: int = 1024) -> np.ndarray:
    """Render an antialiased, vibrant AtlasQuest globe emblem at high resolution (BGRA)."""
    img = np.zeros((size, size, 4), dtype=np.uint8)
    cx = cy = size / 2.0
    r = size * 0.44

    # Coordinate grid for smooth radial ocean lighting
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    dx = (xx - cx) / r
    dy = (yy - cy) / r
    dist2 = dx * dx + dy * dy
    dist = np.sqrt(dist2)

    # Ocean sphere gradient (bright sky-cyan highlight upper-left -> rich deep ocean lower-right)
    lx, ly = -0.32, -0.34
    light = np.clip(1.0 - 0.55 * np.sqrt((dx - lx) ** 2 + (dy - ly) ** 2), 0.0, 1.0)

    # Colors in BGR
    ocean_b = np.clip(108 + 135 * light, 0, 255)
    ocean_g = np.clip(62 + 128 * light, 0, 255)
    ocean_r = np.clip(12 + 42 * light, 0, 255)

    # Smooth antialiased outer edge
    edge_px = 1.6 / r
    alpha = np.clip((1.0 - dist) / edge_px + 0.5, 0.0, 1.0)

    img[:, :, 0] = ocean_b.astype(np.uint8)
    img[:, :, 1] = ocean_g.astype(np.uint8)
    img[:, :, 2] = ocean_r.astype(np.uint8)
    img[:, :, 3] = (alpha * 255).astype(np.uint8)

    # Draw crisp stylized emerald continents onto a separate mask clipped to the globe
    land_mask = np.zeros((size, size), dtype=np.uint8)

    def poly(pts_norm: list[tuple[float, float]]) -> None:
        pts = np.array([[int(cx + px * r), int(cy + py * r)] for px, py in pts_norm], dtype=np.int32)
        cv2.fillPoly(land_mask, [pts], 255, lineType=cv2.LINE_AA)

    # Americas (left)
    poly([
        (-0.82, -0.52), (-0.52, -0.68), (-0.28, -0.54), (-0.30, -0.26),
        (-0.46, -0.06), (-0.54, 0.06), (-0.64, -0.05), (-0.82, -0.24),
    ])
    poly([
        (-0.46, 0.08), (-0.20, 0.16), (-0.12, 0.40), (-0.24, 0.72),
        (-0.38, 0.80), (-0.45, 0.54), (-0.52, 0.28),
    ])
    # Europe + Africa (center-right)
    poly([
        (0.02, -0.66), (0.36, -0.70), (0.64, -0.56), (0.76, -0.28),
        (0.62, -0.08), (0.38, -0.14), (0.14, -0.20), (-0.02, -0.38),
    ])
    poly([
        (0.04, -0.14), (0.36, -0.10), (0.50, 0.14), (0.42, 0.44),
        (0.24, 0.68), (0.10, 0.54), (0.04, 0.22), (-0.06, 0.04),
    ])
    # Australia / Oceania (bottom-right)
    poly([
        (0.56, 0.26), (0.80, 0.24), (0.84, 0.48), (0.68, 0.58), (0.52, 0.46),
    ])

    # Slightly smooth land borders for lush cartographic feel
    land_f = cv2.GaussianBlur(land_mask.astype(np.float32) / 255.0, (11, 11), 0)
    land_f = np.clip((land_f - 0.35) * 2.8, 0.0, 1.0) * alpha

    # Vibrant sunlit emerald-lime landmass shading (BGR)
    land_b = np.clip(95 + 48 * light, 0, 255)
    land_g = np.clip(165 + 75 * light, 0, 255)
    land_r = np.clip(22 + 52 * light, 0, 255)

    for ch, lc in enumerate((land_b, land_g, land_r)):
        img[:, :, ch] = np.clip(img[:, :, ch] * (1.0 - land_f) + lc * land_f, 0, 255).astype(np.uint8)

    # Subtle golden equator arc & longitude meridian inside the sphere
    grid_layer = np.zeros((size, size, 4), dtype=np.uint8)
    cv2.ellipse(grid_layer, (int(cx), int(cy)), (int(r * 0.99), int(r * 0.28)), 0, 0, 360, (60, 210, 252, 130), max(6, size // 90), cv2.LINE_AA)
    cv2.ellipse(grid_layer, (int(cx), int(cy)), (int(r * 0.42), int(r * 0.99)), 0, 0, 360, (255, 235, 190, 95), max(5, size // 110), cv2.LINE_AA)

    ga = (grid_layer[:, :, 3].astype(np.float32) / 255.0) * alpha
    for ch in range(3):
        img[:, :, ch] = np.clip(img[:, :, ch] * (1.0 - ga) + grid_layer[:, :, ch] * ga, 0, 255).astype(np.uint8)

    # Crisp golden-white ring border around globe (readable on both light & dark browser tabs!)
    ring_thick = max(14, int(size * 0.042))
    cv2.circle(img, (int(cx), int(cy)), int(r), (252, 238, 200, 255), ring_thick, cv2.LINE_AA)

    # Bright compass star sparkle near upper-right rim
    sx, sy = int(cx + r * 0.62), int(cy - r * 0.62)
    sr = int(size * 0.13)
    star_pts = np.array([
        [sx, sy - sr], [sx + sr // 4, sy - sr // 4],
        [sx + sr, sy], [sx + sr // 4, sy + sr // 4],
        [sx, sy + sr], [sx - sr // 4, sy + sr // 4],
        [sx - sr, sy], [sx - sr // 4, sy - sr // 4],
    ], dtype=np.int32)
    cv2.fillPoly(img, [star_pts], (36, 191, 251, 255), lineType=cv2.LINE_AA)
    cv2.polylines(img, [star_pts], True, (255, 255, 255, 255), max(4, size // 160), cv2.LINE_AA)

    return img


def write_multi_ico(png_frames: list[tuple[int, bytes]], dest: Path) -> None:
    """Write a valid multi-resolution ICO file containing PNG-encoded frames."""
    count = len(png_frames)
    header = struct.pack("<HHH", 0, 1, count)
    entries = bytearray()
    offset = 6 + 16 * count
    payload = bytearray()

    for dim, png_bytes in png_frames:
        w = 0 if dim >= 256 else dim
        h = 0 if dim >= 256 else dim
        entries.extend(struct.pack("<BBBBHHII", w, h, 0, 0, 1, 32, len(png_bytes), offset))
        payload.extend(png_bytes)
        offset += len(png_bytes)

    dest.write_bytes(header + bytes(entries) + bytes(payload))


def main() -> None:
    ICONS_DIR.mkdir(parents=True, exist_ok=True)
    master = render_globe_rgba(1024)

    def encode_png(dim: int) -> bytes:
        resized = cv2.resize(master, (dim, dim), interpolation=cv2.INTER_AREA)
        ok, buf = cv2.imencode(".png", resized, [cv2.IMWRITE_PNG_COMPRESSION, 9])
        if not ok:
            raise RuntimeError(f"Failed to encode {dim}x{dim} PNG")
        return buf.tobytes()

    # Multi-size favicon.ico (16, 24, 32, 48, 64px)
    ico_sizes = [16, 24, 32, 48, 64]
    ico_frames = [(s, encode_png(s)) for s in ico_sizes]
    write_multi_ico(ico_frames, WEB_DIR / "favicon.ico")

    # Individual standard PNG icons (browser tabs, Apple touch, Android/PWA)
    named_pngs = {
        "favicon-16x16.png": 16,
        "favicon-32x32.png": 32,
        "favicon-48x48.png": 48,
        "apple-touch-icon.png": 180,
        "android-chrome-192x192.png": 192,
        "android-chrome-512x512.png": 512,
    }
    for fname, dim in named_pngs.items():
        (ICONS_DIR / fname).write_bytes(encode_png(dim))

    # Crisp vector SVG favicon for modern browsers
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <defs>
    <radialGradient id="g" cx="34%" cy="32%" r="68%">
      <stop offset="0%" stop-color="#38bdf8"/>
      <stop offset="58%" stop-color="#0284c7"/>
      <stop offset="100%" stop-color="#0b2640"/>
    </radialGradient>
    <clipPath id="c"><circle cx="32" cy="32" r="27"/></clipPath>
  </defs>
  <circle cx="32" cy="32" r="27" fill="url(#g)"/>
  <g clip-path="url(#c)" fill="#34d399">
    <path d="M9 17 L18 13 L25 18 L24 27 L17 34 L10 27 Z"/>
    <path d="M19 35 L27 38 L29 45 L25 55 L20 53 L18 42 Z"/>
    <path d="M33 13 L45 12 L53 19 L54 27 L44 30 L34 25 Z"/>
    <path d="M33 28 L43 30 L47 38 L42 52 L36 47 L32 36 Z"/>
    <path d="M47 40 L55 39 L56 47 L49 50 Z"/>
  </g>
  <g clip-path="url(#c)" fill="none" stroke-linecap="round">
    <ellipse cx="32" cy="32" rx="27" ry="8" stroke="#fbbf24" stroke-opacity="0.55" stroke-width="1.4"/>
    <ellipse cx="32" cy="32" rx="11" ry="27" stroke="#fef3c7" stroke-opacity="0.4" stroke-width="1.2"/>
  </g>
  <circle cx="32" cy="32" r="27" fill="none" stroke="#e0f2fe" stroke-width="2.6"/>
  <path d="M49 7 L51 13 L57 15 L51 17 L49 23 L47 17 L41 15 L47 13 Z" fill="#fbbf24" stroke="#ffffff" stroke-width="1"/>
</svg>
"""
    (WEB_DIR / "favicon.svg").write_text(svg, encoding="utf-8")

    # Web App Manifest
    manifest = {
        "name": "AtlasQuest — Interactive World Explorer",
        "short_name": "AtlasQuest",
        "description": "Interactive zoomable middle-school world map and country fact explorer.",
        "start_url": "/",
        "display": "standalone",
        "background_color": "#0b2640",
        "theme_color": "#0b2640",
        "icons": [
            {"src": "/icons/android-chrome-192x192.png", "sizes": "192x192", "type": "image/png"},
            {"src": "/icons/android-chrome-512x512.png", "sizes": "512x512", "type": "image/png"},
        ],
    }
    (WEB_DIR / "site.webmanifest").write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    print("Generated favicon.ico (16/24/32/48/64px), favicon.svg, PNG icons, and site.webmanifest!")
    print(f"  favicon.ico: {(WEB_DIR / 'favicon.ico').stat().st_size:,} bytes")
    for fname in named_pngs:
        print(f"  icons/{fname}: {(ICONS_DIR / fname).stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
