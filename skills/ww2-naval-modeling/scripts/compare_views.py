"""Build a labelled before/after plate from screenshots captured with matched cameras."""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps


def plate_font(path):
    if path:
        return ImageFont.truetype(str(path), 24)
    for candidate in (
        "/System/Library/Fonts/Hiragino Sans GB.ttc",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
        "C:/Windows/Fonts/msyh.ttc",
    ):
        if Path(candidate).is_file():
            return ImageFont.truetype(candidate, 24)
    raise ValueError("请用 --font 指定支持中文标签的字体文件。")


def read_cell(path, width):
    with Image.open(path) as source:
        image = ImageOps.exif_transpose(source).convert("RGBA")
    size = image.size
    if image.width > width:
        image.thumbnail((width, image.height), Image.Resampling.LANCZOS)
    return size, image


def build_plate(pairs, output, cell_width, font, before_label="修改前", after_label="修改后"):
    rows = []
    background = "#182830"
    margin, gap, heading = 16, 16, 43
    column = 0
    for label, old_path, new_path in pairs:
        paths = [Path(old_path), Path(new_path)]
        if output.resolve() in (path.resolve() for path in paths):
            raise ValueError("输出文件与输入截图重名。")
        old_size, old = read_cell(paths[0], cell_width)
        new_size, new = read_cell(paths[1], cell_width)
        if old_size != new_size:
            raise ValueError(f"{label} 的原始画幅不一致：{old_size} 与 {new_size}。请用同一画幅重新取景。")
        column = max(column, old.width, int(font.getlength(f"{label}  ·  {before_label}")) + 2)
        rows.append((label, old, new))

    height = margin + sum(heading + old.height + margin for _, old, _ in rows)
    plate = Image.new("RGB", (margin * 2 + column * 2 + gap, height), background)
    draw = ImageDraw.Draw(plate)
    y = margin
    for label, old, new in rows:
        for index, (caption, image) in enumerate(((before_label, old), (after_label, new))):
            x = margin + index * (column + gap)
            draw.text((x, y), f"{label}  ·  {caption}", font=font, fill="#eef3f4")
            plate.paste(image, (x, y + heading), image)
        y += heading + old.height + margin
    output.parent.mkdir(parents=True, exist_ok=True)
    options = {"quality": 92} if output.suffix.lower() in {".jpg", ".jpeg"} else {}
    plate.save(output, **options)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="输出 PNG 或 JPEG 文件")
    parser.add_argument("--pair", action="append", nargs=3, required=True,
                        metavar=("视角", "旧图", "新图"), help="每组图占一行，可重复传入")
    parser.add_argument("--cell-width", type=int, default=960, help="单张图的最大显示宽度")
    parser.add_argument("--font", type=Path, help="用于中文标签的字体")
    parser.add_argument("--before-label", default="修改前", help="左栏标题")
    parser.add_argument("--after-label", default="修改后", help="右栏标题")
    args = parser.parse_args()
    if args.cell_width < 1 or args.output.suffix.lower() not in {".png", ".jpg", ".jpeg"}:
        parser.error("请使用正数宽度和 PNG 或 JPEG 输出文件。")
    try:
        build_plate(args.pair, args.output, args.cell_width, plate_font(args.font),
                    args.before_label, args.after_label)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
