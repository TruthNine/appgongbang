"""guide_lines 점검: python test_guide_lines.py"""
from PIL import Image

from guide_lines import fit, fit_hud, gaps, parse_args, side_by_side, warnings


def check_hud() -> None:
    wide = Image.new("RGB", (2400, 1080), (0, 0, 0))
    wide.paste((255, 0, 0), (0, 0, 10, 1080))  # 왼쪽 끝
    wide.paste((0, 0, 255), (2390, 0, 2400, 1080))  # 오른쪽 끝
    hud = fit_hud(wide, (1920, 1080))
    assert hud.getpixel((0, 500)) == (255, 0, 0) and hud.getpixel((1919, 500)) == (0, 0, 255)
    tall = Image.new("RGB", (1080, 2400), (0, 0, 0))
    tall.paste((255, 0, 0), (0, 0, 1080, 10))  # 맨 위
    tall.paste((0, 0, 255), (0, 2390, 1080, 2400))  # 맨 아래
    hud = fit_hud(tall, (1080, 1920))
    assert hud.getpixel((500, 0)) == (255, 0, 0) and hud.getpixel((500, 1919)) == (0, 0, 255)


def check_warnings() -> None:
    size = (1080, 1920)
    assert warnings(size, size, size, {"칸": (0, 0, 100, 100)}, False) == []
    assert any("화면 밖" in w for w in warnings(size, size, size, {"닫기": (1792, 84, 84, 84)}, False))
    assert any("잘렸" in w for w in warnings(size, (1080, 2400), size, {}, False))
    assert any("이어 붙" in w for w in warnings(size, (1080, 2400), size, {}, True))
    assert any("시안 비율" in w for w in warnings((1024, 1536), size, size, {}, False))
    assert any("흐려" in w for w in warnings(size, (540, 960), size, {}, False))


def main() -> None:
    assert fit(Image.new("RGB", (2400, 1080)), (1920, 1080)).size == (1920, 1080)  # 넓은 폰
    assert fit(Image.new("RGB", (1080, 2400)), (1080, 1920)).size == (1080, 1920)  # 세로 게임
    boxes = {"가": (0, 0, 100, 50), "나": (108, 0, 100, 50), "다": (0, 58, 100, 50)}
    assert gaps(boxes) == ["가 → 나 가로 8px", "가 ↓ 다 세로 8px"]
    assert gaps(boxes, 16) == ["가 → 나 가로 8px (16의 배수 아님)", "가 ↓ 다 세로 8px (16의 배수 아님)"]
    check_hud()
    check_warnings()
    tall, flat = Image.new("RGB", (100, 200)), Image.new("RGB", (200, 100))
    assert side_by_side(tall, tall, []).size == (210, 220)  # 세로 게임은 좌우로
    assert side_by_side(flat, flat, []).size == (200, 230)  # 가로 게임은 위아래로
    paths, parsed, grid, hud, base = parse_args(["a.png", "b.png", "c.png", "--grid", "8", "--hud", "--base", "1080x1920", "머리표=1,2,3,4"])
    assert paths == ["a.png", "b.png", "c.png"] and parsed == {"머리표": (1, 2, 3, 4)} and grid == 8 and hud and base == (1080, 1920)
    print("통과")


if __name__ == "__main__":
    main()
