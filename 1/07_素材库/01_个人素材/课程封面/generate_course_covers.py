from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

W, H = 1080, 1080
BG_TOP = (246, 239, 225)
BG_BOTTOM = (219, 199, 163)
INK = (28, 24, 20)
MUTED = (92, 78, 62)
ACCENT = (198, 120, 58)
CARD = (255, 250, 242)
LINE = (120, 99, 77)

FONT_PATH = "/System/Library/Fonts/Hiragino Sans GB.ttc"

out_dir = Path("/Users/break/Desktop/1/07_素材库/01_个人素材/课程封面")


def gradient_bg():
    img = Image.new("RGB", (W, H), BG_TOP)
    px = img.load()
    for y in range(H):
        t = y / (H - 1)
        r = int(BG_TOP[0] * (1 - t) + BG_BOTTOM[0] * t)
        g = int(BG_TOP[1] * (1 - t) + BG_BOTTOM[1] * t)
        b = int(BG_TOP[2] * (1 - t) + BG_BOTTOM[2] * t)
        for x in range(W):
            px[x, y] = (r, g, b)
    return img


def rounded_rect(draw, box, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def wrap_text(text, font, max_width):
    pieces = []
    current = ""
    dummy = Image.new("RGB", (10, 10))
    draw = ImageDraw.Draw(dummy)
    for ch in text:
        test = current + ch
        if draw.textlength(test, font=font) <= max_width:
            current = test
        else:
            if current:
                pieces.append(current)
            current = ch
    if current:
        pieces.append(current)
    return pieces


def draw_cover(filename, badge, title, subtitle, price, bottom_tag):
    img = gradient_bg()
    draw = ImageDraw.Draw(img)

    # Background shapes
    draw.ellipse((690, 90, 1060, 460), fill=(240, 216, 175))
    draw.ellipse((-110, 700, 290, 1100), fill=(230, 209, 177))
    draw.polygon([(0, 0), (220, 0), (0, 240)], fill=(238, 224, 199))

    # Main card
    rounded_rect(draw, (70, 90, 1010, 990), 46, fill=CARD, outline=(223, 208, 185), width=3)

    # Brand line
    small_font = ImageFont.truetype(FONT_PATH, 30)
    medium_font = ImageFont.truetype(FONT_PATH, 42)
    title_font = ImageFont.truetype(FONT_PATH, 76)
    subtitle_font = ImageFont.truetype(FONT_PATH, 34)
    price_font = ImageFont.truetype(FONT_PATH, 78)
    tiny_font = ImageFont.truetype(FONT_PATH, 28)

    draw.text((130, 140), "短视频获客课程", font=small_font, fill=MUTED)
    draw.line((130, 188, 340, 188), fill=ACCENT, width=4)

    # Badge
    rounded_rect(draw, (760, 128, 930, 194), 24, fill=(255, 238, 214), outline=(225, 180, 132), width=2)
    badge_w = draw.textlength(badge, font=tiny_font)
    draw.text((845 - badge_w / 2, 145), badge, font=tiny_font, fill=ACCENT)

    # Title
    y = 250
    for line in title:
        draw.text((125, y), line, font=title_font, fill=INK)
        y += 96

    # Subtitle
    subtitle_lines = wrap_text(subtitle, subtitle_font, 760)
    y += 30
    for line in subtitle_lines:
        draw.text((130, y), line, font=subtitle_font, fill=MUTED)
        y += 52

    # Divider
    y += 24
    draw.line((130, y, 930, y), fill=(223, 208, 185), width=2)

    # Price block
    y += 55
    draw.text((130, y), "课程价格", font=small_font, fill=MUTED)
    draw.text((130, y + 48), price, font=price_font, fill=ACCENT)

    # Result box
    rounded_rect(draw, (530, y - 8, 930, y + 180), 30, fill=(247, 241, 231), outline=(222, 207, 184), width=2)
    draw.text((565, y + 18), "核心结果", font=small_font, fill=MUTED)
    result_lines = wrap_text(bottom_tag, medium_font, 315)
    ry = y + 68
    for line in result_lines:
        draw.text((565, ry), line, font=medium_font, fill=INK)
        ry += 52

    # Footer
    draw.text((130, 915), "适合放在视频号小店课程封面 / 统一系列视觉", font=tiny_font, fill=(120, 110, 98))

    img.save(out_dir / filename, quality=95)


draw_cover(
    "01_9.9小课_发了内容为什么还是没客户.png",
    "前端引流品",
    ["发了内容", "为什么还是", "没客户"],
    "快速看清账号为什么没有转化，不是更努力，而是先找对问题。",
    "¥9.9",
    "先知道问题出在哪",
)

draw_cover(
    "02_199系统课_把账号做成获客工具.png",
    "入门系统课",
    ["把账号做成", "获客工具"],
    "从定位、内容、信任到承接，搭一个能筛选客户的短视频账号。",
    "¥199",
    "搭出一个能获客的账号",
)

draw_cover(
    "03_699咨询_个人IP定位与短视频获客诊断.png",
    "高价值咨询",
    ["个人IP定位", "与短视频", "获客诊断"],
    "一次看清你当前账号的问题、优先级和接下来 7 天该怎么改。",
    "¥699",
    "看清问题并给出路线图",
)
