"""시안 · 게임 캡처에 같은 기준선을 그려 나란히 붙인다(가로 게임은 위아래, 세로 게임은 좌우).

사용: python guide_lines.py <시안.png> <캡처.png> <나올.png> [--base 1920x1080] [--grid 4] [--hud] 칸 이름=x,y,w,h ...
- --base: 기준 크기. 시안 · 캡처를 이 크기로 맞추고 좌표 · 격자도 이 크기로 잰다. 없으면 시안 크기.
- 캡처는 가운데를 같은 비율로 잘라 맞춘다. 비율이 달라 잘리면 경고한다.
- --hud: 화면 끝에 붙는 화면. 긴 쪽의 양 끝 32%와 가운데를 이어 붙인다(칸 크기 그대로, 가로 · 세로 모두).
- 칸마다 빨간 테두리와 화면 끝까지 옅은 기준선을 긋고, 같은 줄 칸끼리의 간격을 적는다.
"""
import sys

from PIL import Image, ImageDraw, ImageFont

Box = tuple[int, int, int, int]
Size = tuple[int, int]


def load_font(size: int) -> ImageFont.ImageFont:
    try:
        return ImageFont.truetype("malgun.ttf", size)
    except OSError:
        return ImageFont.load_default()


def fit(img: Image.Image, size: Size) -> Image.Image:
    want = size[0] / size[1]
    if img.width / img.height > want:
        w = round(img.height * want)
        x = (img.width - w) // 2
        img = img.crop((x, 0, x + w, img.height))
    else:
        h = round(img.width / want)
        y = (img.height - h) // 2
        img = img.crop((0, y, img.width, y + h))
    return img.convert("RGB").resize(size, Image.LANCZOS)


def fit_hud(img: Image.Image, size: Size) -> Image.Image:
    w, h = size
    out = Image.new("RGB", size)
    if img.width / img.height > w / h:
        big = img.convert("RGB").resize((round(img.width * h / img.height), h), Image.LANCZOS)
        side = round(w * 0.32)
        mid = (big.width - (w - 2 * side)) // 2
        out.paste(big.crop((0, 0, side, h)), (0, 0))
        out.paste(big.crop((big.width - side, 0, big.width, h)), (w - side, 0))
        out.paste(big.crop((mid, 0, mid + w - 2 * side, h)), (side, 0))
        return out
    big = img.convert("RGB").resize((w, round(img.height * w / img.width)), Image.LANCZOS)
    side = round(h * 0.32)
    mid = (big.height - (h - 2 * side)) // 2
    out.paste(big.crop((0, 0, w, side)), (0, 0))
    out.paste(big.crop((0, big.height - side, w, big.height)), (0, h - side))
    out.paste(big.crop((0, mid, w, mid + h - 2 * side)), (0, side))
    return out


def warnings(mock: Size, shot: Size, size: Size, boxes: dict[str, Box], hud: bool) -> list[str]:
    out: list[str] = []
    want = size[0] / size[1]
    if abs(mock[0] / mock[1] / want - 1) > 0.02:
        out.append(f"경고: 시안 비율({mock[0]}×{mock[1]})이 기준({size[0]}×{size[1]})과 다릅니다. 시안을 다시 뽑으세요.")
    if abs(shot[0] / shot[1] / want - 1) > 0.02:
        kind = "양 끝과 가운데를 이어 붙였습니다" if hud else "끝이 잘렸습니다. 끝에 붙는 칸이 있으면 --hud를 쓰세요"
        out.append(f"경고: 캡처 비율({shot[0]}×{shot[1]})이 달라 {kind}.")
    if shot[0] < size[0] or shot[1] < size[1]:
        out.append(f"경고: 캡처({shot[0]}×{shot[1]})가 기준보다 작아 흐려집니다. 기준 크기로 찍으세요.")
    for name, (x, y, w, h) in boxes.items():
        if x < 0 or y < 0 or x + w > size[0] or y + h > size[1]:
            out.append(f"경고: 칸 「{name}」이 화면 밖입니다({x},{y} {w}×{h}).")
    return out


def draw(img: Image.Image, boxes: dict[str, Box]) -> Image.Image:
    over = Image.new("RGBA", img.size)
    d = ImageDraw.Draw(over)
    font = load_font(max(14, min(img.size) // 60))
    for name, (x, y, w, h) in boxes.items():
        for gx in (x, x + w):
            d.line([(gx, 0), (gx, img.height)], fill=(255, 40, 40, 70), width=1)
        for gy in (y, y + h):
            d.line([(0, gy), (img.width, gy)], fill=(40, 120, 255, 70), width=1)
        d.rectangle([x, y, x + w, y + h], outline=(255, 30, 30, 255), width=2)
        label = (x + 3, y - 20 if y > 22 else y + h + 2)  # 칸 바깥(안 글자를 가리지 않게)
        d.text(label, f"{name} {x},{y} {w}×{h}", fill=(255, 255, 255, 255), font=font, stroke_width=2, stroke_fill=(0, 0, 0, 255))
    return Image.alpha_composite(img.convert("RGBA"), over).convert("RGB")


def gaps(boxes: dict[str, Box], grid: int = 4) -> list[str]:
    def note(a: str, arrow: str, b: str, axis: str, g: int) -> str:
        return f"{a} {arrow} {b} {axis} {g}px{'' if g % grid == 0 else f' ({grid}의 배수 아님)'}"

    out: list[str] = []
    items = sorted(boxes.items(), key=lambda kv: (kv[1][1], kv[1][0]))
    for i, (a, (ax, ay, aw, ah)) in enumerate(items):
        for b, (bx, by, _, _) in items[i + 1:]:
            if abs(ay - by) < 40 and 0 <= bx - (ax + aw) < 200:
                out.append(note(a, "→", b, "가로", bx - (ax + aw)))
            if abs(ax - bx) < 40 and 0 <= by - (ay + ah) < 200:
                out.append(note(a, "↓", b, "세로", by - (ay + ah)))
    return out


def parse_args(args: list[str]) -> tuple[list[str], dict[str, Box], int, bool, Size | None]:
    paths: list[str] = []
    boxes: dict[str, Box] = {}
    grid = 4
    hud = False
    base: Size | None = None
    rest = iter(args)
    for arg in rest:
        if arg == "--grid":
            grid = int(next(rest))
        elif arg == "--hud":
            hud = True
        elif arg == "--base":
            w, h = next(rest).split("x")
            base = (int(w), int(h))
        elif "=" in arg:
            name, value = arg.rsplit("=", 1)
            x, y, bw, bh = (int(n) for n in value.split(","))
            boxes[name] = (x, y, bw, bh)
        else:
            paths.append(arg)
    if len(paths) != 3:
        raise SystemExit(__doc__)
    return paths, boxes, grid, hud, base


def side_by_side(a: Image.Image, b: Image.Image, notes: list[str]) -> Image.Image:
    w, h = a.size
    tall = h > w
    width, height = (w * 2 + 10, h) if tall else (w, h * 2 + 10)
    sheet = Image.new("RGB", (width, height + 20 + 22 * len(notes)), (255, 255, 255))
    sheet.paste(a, (0, 0))
    sheet.paste(b, (w + 10, 0) if tall else (0, h + 10))
    d = ImageDraw.Draw(sheet)
    font = load_font(16)
    for i, n in enumerate(notes):
        strong = "아님" in n or n.startswith("경고")
        d.text((10, height + 10 + 22 * i), n, fill=(180, 120, 0) if strong else (40, 40, 40), font=font)
    return sheet


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")  # python -I는 환경 변수를 무시한다
    (mock_path, shot_path, out), boxes, grid, hud, base = parse_args(sys.argv[1:])
    mock, shot = Image.open(mock_path).convert("RGB"), Image.open(shot_path)
    size = base or mock.size
    notes = warnings(mock.size, shot.size, size, boxes, hud) + gaps(boxes, grid)
    a = draw(fit(mock, size), boxes)
    b = draw((fit_hud if hud else fit)(shot, size), boxes)
    side_by_side(a, b, notes).save(out)
    print("\n".join(notes))
    return 0


if __name__ == "__main__":
    sys.exit(main())
