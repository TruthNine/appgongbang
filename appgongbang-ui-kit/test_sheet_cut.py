"""sheet_cut 점검: python test_sheet_cut.py"""
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw

from sheet_cut import cut


def make_sheet(path: Path, key: tuple[int, int, int]) -> None:
    img = Image.new("RGB", (400, 300), key)
    d = ImageDraw.Draw(img)
    d.rectangle([20, 20, 119, 69], fill=(200, 100, 50))  # 왼쪽 위
    d.rectangle([200, 30, 299, 79], fill=(60, 60, 200))  # 오른쪽 위(조금 낮음)
    d.rectangle([20, 150, 179, 249], fill=(250, 240, 220))  # 아래(2x2 왼쪽 칸 안)
    img.save(path)


def main() -> None:
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        for key, rgb in (("magenta", (255, 0, 255)), ("green", (0, 255, 0))):
            sheet = tmp / f"{key}.png"
            make_sheet(sheet, rgb)
            parts = cut(sheet, tmp / key, ["a", "b", "c"], key, None, None, 6)
            assert parts["a"].size == (100, 50) and parts["c"].size == (160, 100), parts
            assert parts["a"].getpixel((5, 5))[:3] == (200, 100, 50)
            assert parts["b"].getpixel((5, 5))[:3] == (60, 60, 200)
            assert parts["a"].getpixel((5, 5))[3] == 255
        icons = cut(tmp / "magenta.png", tmp / "icons", ["a", "b", "c"], "magenta", "2x2", 64, 6)
        assert icons["c"].size == (64, 64)
        crumb = Image.new("RGB", (200, 100), (255, 0, 255))
        draw = ImageDraw.Draw(crumb)
        draw.rectangle([20, 20, 79, 79], fill=(200, 100, 50))
        draw.rectangle([98, 0, 99, 1], fill=(60, 60, 200))  # 왼쪽 칸 오른쪽 끝의 부스러기
        draw.rectangle([120, 20, 179, 79], fill=(60, 60, 200))
        crumb.save(tmp / "crumb.png")
        clean = cut(tmp / "crumb.png", tmp / "crumb", ["l", "r"], "magenta", "2x1", None, 6)
        assert clean["l"].size == (60, 60), clean["l"].size
        fringe = Image.new("RGB", (100, 100), (255, 0, 255))
        draw = ImageDraw.Draw(fringe)
        draw.rectangle([20, 20, 79, 79], fill=(180, 80, 180))  # 분홍 번짐 테
        draw.rectangle([22, 22, 77, 77], fill=(250, 240, 220))
        fringe.save(tmp / "fringe.png")
        rim = cut(tmp / "fringe.png", tmp / "fringe", ["p"], "magenta", None, None, 6)["p"]
        assert rim.getpixel((0, 0))[:3] == (250, 240, 220) and rim.getpixel((0, 0))[3] < 255  # 번짐은 안쪽 색 + 반투명으로
        try:
            cut(tmp / "magenta.png", tmp / "bad", ["a", "b"], "magenta", None, None, 6)
        except SystemExit as e:
            assert "3개" in str(e)
        else:
            raise AssertionError("이름 수가 달라도 멈추지 않았다")
    print("통과")


if __name__ == "__main__":
    main()
