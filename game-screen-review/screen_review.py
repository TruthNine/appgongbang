"""게임 화면 리뷰 재료 만들기: 캡처를 리뷰 폴더로 모으고 시안 비교 · 확대 조각 · 눌림 비교를 만든다.

사용: python screen_review.py <캡처 폴더> <리뷰 폴더> [--pairs <짝 표>] [--guide <기준선 스크립트>] [--tiles 3x2] [--glob page_*.png]
- 캡처 폴더의 <이름>.png(평소), <이름>_press.png(켜진 버튼을 모두 누른 채), buttons.txt, overflow.txt를 읽는다.
- shots/<이름>.png     원본 복사
- shots/vs_<결과>.png   위 시안 · 아래 캡처(짝 표가 있을 때). --guide가 있으면 대신 `<guide> <시안> <캡처> shots/guide_<결과>.png`를 부른다
- tiles/<이름>_<행><열>.png  실제 크기 그대로 자른 조각(작은 글자 · 1px 테두리 · 도트까지 보이게)
- press/<이름>.png     켜진 버튼마다 「평소 | 누른 채」 두 칸과 바뀐 화소 % — 0%(빨강)면 눌러도 그림이 안 변함
짝 표(텍스트, 한 줄에 하나): `<캡처 이름> <시안 경로> <결과 이름> [vs]`, `#`은 주석. 끝에 vs면 기준선 없이 위아래만. 시안 경로는 짝 표 기준 상대 경로도 된다.
buttons.txt(탭 구분, 한 줄에 버튼 하나): 캡처 이름(앞의 page_ 없이도 됨) · 경로 · 글자 · `칸 W×H` · `화면 x,y,w,h`(캡처 픽셀, 위가 0) · 켜짐|꺼짐 · 눌림 표시 · 그 밖.
"""
import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont

FONTS = ["malgun.ttf", "/System/Library/Fonts/AppleSDGothicNeo.ttc", "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"]


def font(size: int) -> ImageFont.ImageFont:
    for name in FONTS:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def read_pairs(path: Path | None) -> dict[str, tuple[Path, str, bool]]:
    pairs: dict[str, tuple[Path, str, bool]] = {}
    if path is None:
        return pairs
    for line in path.read_text(encoding="utf-8").splitlines():
        parts = line.split("#")[0].split()
        if len(parts) in (3, 4):
            mock = Path(parts[1])
            pairs[parts[0]] = (mock if mock.is_absolute() else path.parent / mock, parts[2], parts[3:] != ["vs"])
    return pairs


def stack(mock: Path, shot: Path, out: Path) -> None:
    a, b = Image.open(mock).convert("RGB"), Image.open(shot).convert("RGB")
    w = 1600
    a, b = a.resize((w, round(a.height * w / a.width))), b.resize((w, round(b.height * w / b.width)))
    sheet = Image.new("RGB", (w, a.height + b.height + 10), "white")
    sheet.paste(a, (0, 0))
    sheet.paste(b, (0, a.height + 10))
    sheet.save(out)


def pair(png: Path, mock: Path, name: str, boxed: bool, shots: Path, guide: Path | None) -> str:
    if not mock.exists():
        return f"시안 없음({mock})"
    if guide is None or not boxed:
        stack(mock, png, shots / f"vs_{name}.png")
        return f"vs_{name}.png"
    r = subprocess.run([sys.executable, str(guide), str(mock), str(png), str(shots / f"guide_{name}.png")], capture_output=True, text=True, encoding="utf-8")
    return f"guide_{name}.png" if r.returncode == 0 else f"기준선 실패: {r.stderr[-200:]}"


def tiles(png: Path, out: Path, cols: int, rows: int, overlap: int = 60) -> None:
    img = Image.open(png).convert("RGB")
    tw, th = img.width // cols, img.height // rows
    for r in range(rows):
        for c in range(cols):
            box = (max(0, c * tw - overlap), max(0, r * th - overlap), min(img.width, (c + 1) * tw + overlap), min(img.height, (r + 1) * th + overlap))
            img.crop(box).save(out / f"{png.stem}_{r}{c}.png")


def press_cells(normal: Image.Image, pushed: Image.Image, rows: list[list[str]]) -> list[tuple[Image.Image, Image.Image, float, str]]:
    cells = []
    for row in rows:
        if len(row) < 6 or row[5] != "켜짐" or "scrollbar" in row[1].lower():
            continue
        x, y, w, h = (int(float(v)) for v in row[4].removeprefix("화면 ").split(","))
        box = (max(0, x - 12), max(0, y - 12), min(normal.width, x + w + 12), min(normal.height, y + h + 12))
        if box[2] - box[0] < 8 or box[3] - box[1] < 8:  # 화면 밖(스크롤 아래 등)
            continue
        a, b = normal.crop(box), pushed.crop(box)
        diff = ImageChops.difference(a, b).convert("L").point(lambda v: 255 if v > 24 else 0)
        pct = 100 * diff.histogram()[255] / max(1, diff.width * diff.height)
        label = re.sub(r"<[^>]+>", "", row[2])[:14] or row[1].split("/")[-1]
        cells.append((a, b, pct, f"{label} · {pct:.0f}% · {row[6] if len(row) > 6 else ''}"))
    return cells


def press(png: Path, pushed_png: Path, rows: list[list[str]], out: Path) -> str:
    cells = press_cells(Image.open(png).convert("RGB"), Image.open(pushed_png).convert("RGB"), rows)
    if not cells:
        return "켜진 버튼 없음(buttons.txt 확인)"
    sheet = Image.new("RGB", (min(2400, max(a.width for a, *_ in cells) * 2 + 30), sum(a.height + 40 for a, *_ in cells)), "white")
    d, y = ImageDraw.Draw(sheet), 0
    for a, b, pct, text in cells:
        d.text((4, y + 4), text, fill=(200, 0, 0) if pct < 0.5 else (30, 30, 30), font=font(22))
        sheet.paste(a, (0, y + 34))
        sheet.paste(b, (a.width + 20, y + 34))
        y += a.height + 40
    sheet.save(out / f"{png.stem}.png")
    return f"버튼 {len(cells)}개, 반응 없음 {sum(1 for c in cells if c[2] < 0.5)}개"


def read_buttons(path: Path) -> dict[str, list[list[str]]]:
    buttons: dict[str, list[list[str]]] = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            row = line.split("\t")
            buttons.setdefault(row[0], []).append(row)
    return buttons


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("shots_dir", type=Path)
    ap.add_argument("review_dir", type=Path)
    ap.add_argument("--pairs", type=Path)
    ap.add_argument("--guide", type=Path)
    ap.add_argument("--tiles", default="3x2")
    ap.add_argument("--glob", default="*.png", help="캡처 이름 꼴(예: page_*.png)")
    a = ap.parse_args()
    cols, rows = (int(v) for v in a.tiles.split("x"))
    for sub in ("shots", "tiles", "press"):
        (a.review_dir / sub).mkdir(parents=True, exist_ok=True)
    for extra in ("buttons.txt", "overflow.txt"):
        if (a.shots_dir / extra).exists():
            shutil.copy(a.shots_dir / extra, a.review_dir / extra)
    pairs, buttons = read_pairs(a.pairs), read_buttons(a.shots_dir / "buttons.txt")
    for png in sorted(p for p in a.shots_dir.glob(a.glob) if not p.stem.endswith("_press")):
        shutil.copy(png, a.review_dir / "shots" / png.name)
        tiles(png, a.review_dir / "tiles", cols, rows)
        notes = [pair(png, *pairs[png.stem], a.review_dir / "shots", a.guide) if png.stem in pairs else "시안 짝 없음"]
        pushed = png.with_name(f"{png.stem}_press.png")
        if pushed.exists():
            notes.append(press(png, pushed, buttons.get(png.stem, buttons.get(png.stem.removeprefix("page_"), [])), a.review_dir / "press"))
        print(f"{png.name}: {' · '.join(notes)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
