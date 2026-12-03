"""키 색 바탕의 부품 · 아이콘 시트를 잘라 이름별 투명 PNG로 저장한다.

사용: python sheet_cut.py <시트.png> <나올 폴더> --names a,b,c [--key magenta|green] [--grid 6x4] [--size 192] [--merge 6] [--preview <png>]
- 기본은 덩어리 찾기: 위→아래, 왼→오른 순으로 이름을 붙인다. 수가 다르면 멈춘다.
- --grid는 같은 칸 시트: 칸마다 그림 둘레로 자른다.
- --size는 정사각으로 맞춘다(여백 6%).
"""
import argparse
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

KEYS = ("magenta", "green")


def unkey(a: np.ndarray, key: str) -> np.ndarray:
    """키 색을 투명으로. 가장자리는 키 색을 빼고 알파를 남긴다."""
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    amount = np.minimum(r, b) - g if key == "magenta" else g - np.maximum(r, b)
    amount = np.clip(amount / 255.0, 0, 1)
    alpha = np.clip(1 - (amount - 0.25) / 0.55, 0, 1)
    return np.dstack([clean_edges(a, alpha, amount), alpha * 255])


def clean_edges(a: np.ndarray, alpha: np.ndarray, amount: np.ndarray) -> np.ndarray:
    """가장자리 번짐 화소의 색을 가장 가까운 깨끗한 안쪽 색으로 바꾼다(알파는 그대로)."""
    near = ndimage.binary_dilation(alpha < 1, iterations=2)
    dirty = (alpha < 1) | (near & (amount > 0.02))
    if dirty.all():
        return a
    nearest = ndimage.distance_transform_edt(dirty, return_distances=False, return_indices=True)
    return a[nearest[0], nearest[1]]


def drop_crumbs(alpha: np.ndarray) -> None:
    """옆 칸에서 넘어온 부스러기(가장 큰 덩어리의 4% 이하)를 지운다."""
    solid = alpha > 32
    labels, n = ndimage.label(ndimage.binary_dilation(solid, iterations=3))
    if not n:
        return
    sizes = ndimage.sum(solid, labels, range(1, n + 1))
    keep = np.isin(labels, [i + 1 for i, s in enumerate(sizes) if s > 0.04 * sizes.max()])
    alpha[~keep] = 0


def blobs(alpha: np.ndarray, merge: int) -> list[tuple[int, int, int, int]]:
    """덩어리의 (x0, y0, x1, y1)을 읽는 순서로. merge px 안의 조각은 하나로 본다."""
    solid = alpha > 32
    near = ndimage.binary_dilation(solid, iterations=merge) if merge else solid
    labels, _ = ndimage.label(near)
    boxes: list[tuple[int, int, int, int]] = []
    for i, found in enumerate(ndimage.find_objects(labels), 1):
        ys, xs = np.nonzero((labels[found] == i) & solid[found])
        if len(xs) >= 16:
            boxes.append((found[1].start + xs.min(), found[0].start + ys.min(), found[1].start + xs.max() + 1, found[0].start + ys.max() + 1))
    return reading_order(boxes)


def reading_order(boxes: list[tuple[int, int, int, int]]) -> list[tuple[int, int, int, int]]:
    """세로로 겹치는 덩어리를 한 줄로 묶어 줄마다 왼→오른."""
    rows: list[list[tuple[int, int, int, int]]] = []
    for box in sorted(boxes, key=lambda b: b[1]):
        if rows and box[1] < min(b[3] for b in rows[-1]):
            rows[-1].append(box)
        else:
            rows.append([box])
    return [b for row in rows for b in sorted(row, key=lambda b: b[0])]


def grid_boxes(alpha: np.ndarray, cols: int, rows: int) -> list[tuple[int, int, int, int] | None]:
    """칸마다 그림 둘레 상자. 빈 칸은 None."""
    h, w = alpha.shape
    out: list[tuple[int, int, int, int] | None] = []
    for r in range(rows):
        for c in range(cols):
            x0, y0 = c * w // cols, r * h // rows
            cell = alpha[y0:(r + 1) * h // rows, x0:(c + 1) * w // cols]
            drop_crumbs(cell)
            ys, xs = np.nonzero(cell > 32)
            out.append((x0 + xs.min(), y0 + ys.min(), x0 + xs.max() + 1, y0 + ys.max() + 1) if len(xs) else None)
    return out


def square(img: Image.Image, size: int) -> Image.Image:
    inner = round(size * 0.88)
    k = inner / max(img.size)
    small = img.resize((max(1, round(img.width * k)), max(1, round(img.height * k))), Image.LANCZOS)
    out = Image.new("RGBA", (size, size))
    out.paste(small, ((size - small.width) // 2, (size - small.height) // 2))
    return out


def preview(parts: dict[str, Image.Image], path: str) -> None:
    cell = 200
    cols = 6
    rows = (len(parts) + cols - 1) // cols
    sheet = Image.new("RGB", (cell * cols, (cell + 20) * rows), (120, 120, 120))
    d = ImageDraw.Draw(sheet)
    for i, (name, img) in enumerate(parts.items()):
        x, y = i % cols * cell, i // cols * (cell + 20)
        thumb = img.copy()
        thumb.thumbnail((cell - 8, cell - 8))
        sheet.paste(thumb, (x + 4, y + 4), thumb)
        d.text((x + 4, y + cell), name, fill=(255, 255, 255))
    sheet.save(path)


def cut(sheet: Path, out: Path, names: list[str], key: str, grid: str | None, size: int | None, merge: int) -> dict[str, Image.Image]:
    keyed = unkey(np.array(Image.open(sheet).convert("RGB")).astype(float), key)
    if grid:
        cols, rows = (int(n) for n in grid.split("x"))
        boxes = grid_boxes(keyed[..., 3], cols, rows)
    else:
        boxes = blobs(keyed[..., 3], merge)
    filled = [b for b in boxes if b]
    if len(filled) != len(names):
        raise SystemExit(f"그림 {len(filled)}개를 찾았는데 이름은 {len(names)}개입니다. 시트나 --merge를 고치세요.")
    image = Image.fromarray(keyed.astype(np.uint8), "RGBA")
    out.mkdir(parents=True, exist_ok=True)
    parts: dict[str, Image.Image] = {}
    for name, box in zip(names, filled):
        part = image.crop(box)
        part = square(part, size) if size else part
        part.save(out / f"{name}.png")
        parts[name] = part
    return parts


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")  # python -I는 환경 변수를 무시한다
    sys.stderr.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("sheet", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--names", required=True)
    p.add_argument("--key", choices=KEYS, default="magenta")
    p.add_argument("--grid")
    p.add_argument("--size", type=int)
    p.add_argument("--merge", type=int, default=6)
    p.add_argument("--preview")
    a = p.parse_args()
    parts = cut(a.sheet, a.out, a.names.split(","), a.key, a.grid, a.size, a.merge)
    if a.preview:
        preview(parts, a.preview)
    print(f"{len(parts)}개 저장: {a.out}")


if __name__ == "__main__":
    main()
