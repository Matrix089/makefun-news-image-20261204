# Draw the 4 December 2026 world-news image (1024x1024) with PIL.
# Original drawing code: a navy header naming the day, six cards with
# geometric pictograms, and a footer naming the sources. No photographs,
# no borrowed art, no network. Run: python3 draw.py
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))

SANS = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
SERIF_BOLD = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
LATIN = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

W, H = 1024, 1024
PAPER = (246, 243, 236)
NAVY = (22, 35, 63)
GOLD = (201, 162, 39)
INK = (28, 30, 34)
BODY = (74, 74, 74)
MUTED = (122, 117, 106)
CARD = (255, 255, 255)
CARD_EDGE = (221, 213, 195)
WHITE = (255, 255, 255)
SUB_BLUE = (185, 196, 214)


def font(path, size, index=0):
    return ImageFont.truetype(path, size, index=index)


TITLE_FONT = font(SERIF_BOLD, 46)
SUB_FONT = font(LATIN, 18)
CARD_TITLE_FONT = font(SERIF_BOLD, 25)
FACT_FONT = font(SANS, 19)
TAG_FONT = font(SANS, 15)
SRC_FONT = font(SANS, 15)
FOOT_FONT = font(SANS, 15)

# (tag, colour, icon, title, fact, sources)
STORIES = [
    ("俄罗斯", (179, 55, 46), "flame",
     "俄核研究中心起火，5人死亡",
     "萨罗夫核武器研究中心起火，一枚火药装药意外引爆；5人遇难，核材料未受影响，辐射正常。",
     "来源：Al Jazeera · CNN · Reuters"),
    ("韩国", (43, 94, 167), "scales",
     "韩国前总统尹锡悦刑期减至23年",
     "首尔高等法院将尹锡悦涉朝无人机案刑期由30年减至23年，前防长金龙显同样减至23年。",
     "来源：Reuters · Yonhap · Korea Times"),
    ("澳大利亚", (46, 125, 79), "tag",
     "澳法院：Woolworths 假打折误导消费者",
     "联邦法院认定其“Prices Dropped”降价不实：266种商品先涨价至少15%再“打折”，12种抽查商品全部违规。",
     "来源：Reuters · ACCC · Morningstar"),
    ("中东", (185, 122, 26), "shield",
     "沙特拦截射向利雅得的胡塞导弹",
     "沙特防空系统黎明前击落射向利雅得的胡塞巡航导弹，连续第二夜遇袭；前一晚碎片致4人受伤。",
     "来源：Hürriyet · Sabq · Al Jazeera"),
    ("朝鲜", (31, 122, 110), "sub",
     "朝鲜首艘核潜艇接近完工",
     "韩国军方评估：朝鲜8,700吨级核动力潜艇外观建造将完工；反应堆与服役时间仍不明。",
     "来源：Reuters · Yonhap · Nikkei"),
    ("美国", (106, 74, 158), "chip",
     "特朗普为台积电凤凰城新厂破土",
     "特朗普在亚利桑那州为台积电第五期晶圆厂破土：2,650亿美元投资，预计带来逾21,000个岗位。",
     "来源：Reuters · AP"),
]


def tokens(text):
    """Split into wrappable tokens: CJK chars singly, Latin runs whole."""
    out, buf = [], ""
    for ch in text:
        if ch.isascii() and (ch.isalnum() or ch in ".,%-$'\""):
            buf += ch
        else:
            if buf:
                out.append(buf)
                buf = ""
            out.append(ch)
    if buf:
        out.append(buf)
    return out


def wrap(text, fnt, max_w):
    lines, cur = [], ""
    for tok in tokens(text):
        if not cur and tok == " ":
            continue
        trial = cur + tok
        if fnt.getlength(trial) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = tok.lstrip()
    if cur:
        lines.append(cur)
    return lines


def draw_icon(d, kind, x, y, s, colour):
    """White geometric pictogram inside a coloured chip at (x, y), size s."""
    d.rounded_rectangle([x, y, x + s, y + s], radius=12, fill=colour)
    cx, cy = x + s // 2, y + s // 2
    if kind == "flame":
        d.polygon([(cx, y + 10), (cx + 14, cy + 2), (cx + 10, cy + 12),
                   (cx - 2, y + s - 10), (cx - 14, cy + 4)],
                  fill=WHITE)
        d.polygon([(cx, cy + 2), (cx + 6, cy + 12), (cx - 2, y + s - 14),
                   (cx - 7, cy + 10)], fill=colour)
    elif kind == "scales":
        d.line([(cx, y + 10), (cx, y + s - 12)], fill=WHITE, width=3)
        d.line([(cx - 16, y + 16), (cx + 16, y + 16)], fill=WHITE, width=3)
        for sx in (cx - 16, cx + 16):
            d.line([(sx, y + 16), (sx, y + 34)], fill=WHITE, width=2)
            d.polygon([(sx - 9, y + 34), (sx + 9, y + 34), (sx, y + 44)],
                      fill=WHITE)
        d.line([(cx - 12, y + s - 12), (cx + 12, y + s - 12)],
               fill=WHITE, width=3)
    elif kind == "tag":
        d.polygon([(x + 10, y + 14), (x + s - 12, y + 14), (x + s - 12, y + 34),
                   (x + s // 2, y + s - 12), (x + 10, y + 34)], fill=WHITE)
        d.ellipse([x + 14, y + 20, x + 24, y + 30], fill=colour)
    elif kind == "shield":
        d.polygon([(cx, y + 10), (cx + 16, y + 16), (cx + 16, y + 32),
                   (cx, y + s - 10), (cx - 16, y + 32), (cx - 16, y + 16)],
                  fill=WHITE)
        d.line([(cx - 7, cy + 1), (cx - 1, cy + 8), (cx + 9, cy - 7)],
               fill=colour, width=3)
    elif kind == "sub":
        d.ellipse([x + 8, cy - 9, x + s - 8, cy + 9], fill=WHITE)
        d.rectangle([cx - 8, cy - 20, cx + 8, cy - 8], fill=WHITE)
        d.line([(cx, cy - 28), (cx, cy - 20)], fill=WHITE, width=3)
        for px in (x + 18, cx, x + s - 18):
            d.ellipse([px - 3, cy - 3, px + 3, cy + 3], fill=colour)
    elif kind == "chip":
        d.rectangle([x + 14, y + 14, x + s - 14, y + s - 14],
                    outline=WHITE, width=3)
        d.rectangle([x + 22, y + 22, x + s - 22, y + s - 22], fill=WHITE)
        for i in range(3):
            off = x + 20 + i * 9
            d.line([(off, y + 8), (off, y + 14)], fill=WHITE, width=2)
            d.line([(off, y + s - 14), (off, y + s - 8)], fill=WHITE, width=2)
            d.line([(x + 8, y + 20 + i * 9), (x + 14, y + 20 + i * 9)],
                   fill=WHITE, width=2)
            d.line([(x + s - 14, y + 20 + i * 9), (x + s - 8, y + 20 + i * 9)],
                   fill=WHITE, width=2)


def draw_header(d):
    d.rectangle([0, 0, W, 116], fill=NAVY)
    d.text((24, 20), "2026年12月4日世界新闻", font=TITLE_FONT, fill=WHITE)
    d.text((26, 82), "FRIDAY 4 DECEMBER 2026  ·  SIX STORIES FROM AROUND THE WORLD",
           font=SUB_FONT, fill=SUB_BLUE)
    gx, gy, gr = 946, 58, 34
    d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], outline=GOLD, width=3)
    d.ellipse([gx - 14, gy - gr, gx + 14, gy + gr], outline=GOLD, width=2)
    d.line([(gx - gr, gy), (gx + gr, gy)], fill=GOLD, width=2)
    d.rectangle([0, 116, W, 120], fill=GOLD)


def draw_card(d, story, x0, y0):
    tag, colour, icon, title, fact, sources = story
    cw, ch = 480, 262
    d.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], radius=10,
                        fill=CARD, outline=CARD_EDGE, width=1)
    draw_icon(d, icon, x0 + 18, y0 + 18, 58, colour)
    lines = wrap(title, CARD_TITLE_FONT, 374)
    ty = y0 + 16 if len(lines) > 1 else y0 + 32
    for ln in lines[:2]:
        d.text((x0 + 88, ty), ln, font=CARD_TITLE_FONT, fill=INK)
        ty += 33
    d.rectangle([x0 + 18, y0 + 90, x0 + 118, y0 + 93], fill=colour)
    fy = y0 + 104
    for ln in wrap(fact, FACT_FONT, 444)[:3]:
        d.text((x0 + 18, fy), ln, font=FACT_FONT, fill=BODY)
        fy += 27
    d.text((x0 + 18, y0 + 226), sources, font=SRC_FONT, fill=MUTED)
    tag_w = TAG_FONT.getlength(tag)
    d.text((x0 + cw - 18 - tag_w, y0 + 226), tag, font=TAG_FONT, fill=MUTED)


def draw_footer(d):
    d.rectangle([0, 966, W, H], fill=NAVY)
    line1 = "以上六条新闻均经至少两家独立媒体核实 · All stories verified against at least two independent sources"
    line2 = "Sources: Reuters · Yonhap · Al Jazeera · CNN · ACCC · AP · Hürriyet · Sabq · Nikkei · Korea Times"
    for i, ln in enumerate((line1, line2)):
        w = FOOT_FONT.getlength(ln)
        d.text(((W - w) / 2, 974 + i * 22), ln, font=FOOT_FONT,
               fill=WHITE if i == 0 else SUB_BLUE)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_header(d)
    for i, story in enumerate(STORIES):
        x0 = 24 + (i % 2) * (480 + 16)
        y0 = 136 + (i // 2) * (262 + 14)
        draw_card(d, story, x0, y0)
    draw_footer(d)
    img.save(os.path.join(HERE, "entry.png"), optimize=True)


if __name__ == "__main__":
    main()
