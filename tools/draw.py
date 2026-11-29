#!/usr/bin/env python3
"""Draw the front page for news-image-20261129.

Build tool only: it renders entry.png from the verified story list below.
It is NOT run by the entry; main.ts only copies the finished entry.png.
Every headline/detail here was verified against a primary wire source
on 29 Nov 2026 (see SOURCES.md). Run: python3 tools/draw.py
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 233)
INK = (18, 18, 18)
RED = (178, 34, 34)
GREY = (90, 90, 90)
RULE = (120, 115, 100)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap using real text widths."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# (region, colour, headline, detail)
STORIES = [
    ("TAIWAN", (124, 45, 18), "KMT holds Taipei as DPP gains ground",
     "Nuclear referendum passes with 62% voting yes"),
    ("MYANMAR", (14, 116, 144), "Myanmar airstrikes kill dozens at wedding",
     "21 dead at Moe Bye wedding, five of them children"),
    ("AFGHANISTAN", (107, 33, 168), "Kunar school blast kills 10, wounds 110",
     "Most of the hurt are children, officials say"),
    ("UKRAINE", (26, 77, 143), "Russian drones kill at least 10 civilians",
     "Seven dead in Nizhyn; Kyiv hit again overnight"),
    ("UKRAINE", (26, 77, 143), "Zelenskyy: corvette sinking was Kyiv alone",
     "Merkury sunk 22 Nov without EU coordination"),
    ("STRAIT OF HORMUZ", (143, 26, 26), "Two tankers explode on Hormuz mines",
     "IRGC reports blasts near Khasab port"),
    ("GULF OF OMAN", (143, 26, 26), "US stops ship breaching blockade on Iran",
     "Second vessel stopped in the Gulf of Oman"),
    ("KUWAIT", (143, 26, 26), "Two Italians killed by downed-drone debris",
     "Kuwait summons Iran's envoy; Tehran denies role"),
    ("GAZA", (143, 26, 26), "Two MSF watchmen buried in Gaza",
     "MSF staff killed in Gaza now number 17"),
    ("GAZA", (143, 26, 26), "Hamas: Israel tried to kill al-Hayya",
     "Hamas says he and his family survived"),
    ("ISRAEL", (143, 26, 26), "Unity deal offered; Eisenkot to lead first",
     "Rotation talks stall over terms, reports say"),
    ("SAUDI ARABIA", (143, 26, 26), "Houthi missiles intercepted over Riyadh",
     "Pakistan and Turkey pledge Saudi support"),
    ("LEBANON", (143, 26, 26), "UN force may stay in south Lebanon",
     "PM says proposal covers the mandate's expiry"),
    ("ALBANIA", (26, 77, 143), "Tirana protest turns violent on holiday",
     "Eight hurt; students demand PM Rama resigns"),
    ("FRANCE", (26, 77, 143), "Turnout falls at peaceful French marches",
     "44,500 protest over violence against women"),
    ("BRITAIN", (26, 77, 143), "UK pensions hit by deliberate cyberattack",
     "Outage confirmed; payments still flowing"),
    ("UNITED STATES", (20, 83, 45), "Hackers breach USAF cloud platform",
     "Cloud One hit; no classified systems affected"),
    ("CALIFORNIA", (20, 83, 45), "Magnitude 5.0 quake shakes Los Angeles",
     "Off Manhattan Beach; aftershocks follow"),
    ("UNITED STATES", (20, 83, 45), "Biggest US bank failure since April 2024",
     "United Fidelity seized; First Citizens takes over"),
    ("WALL STREET", (20, 83, 45), "Stocks jump to best week in over a year",
     "Erratic week ends higher for Wall Street"),
    ("NEW YORK", (20, 83, 45), "Macy's 100th parade marches at last",
     "100 balloons, 1,000 clowns step off Saturday"),
    ("UNITED STATES", (20, 83, 45), "Top court to rule on assault-weapons bans",
     "Supreme Court takes Second Amendment case"),
    ("COSTA RICA", (161, 98, 7), "Costa Rica bars UN rapporteur Albanese",
     "She spends two nights at airport, flies to Mexico"),
    ("FALKLAND ISLANDS", (161, 98, 7), "Court backs Falklands oil drilling",
     "Argentina loses Sea Lion case at ITLOS"),
    ("KENYA - DRC", (159, 18, 57), "Ruto and Tshisekedi bury the hatchet",
     "Thaw after frosty ties over Kabila"),
    ("ALGERIA", (159, 18, 57), "Algerians vote in local and provincial polls",
     "Municipal elections held across the country"),
    ("INDIA", (107, 33, 168), "Delimitation bill shifts 97 MPs' seats",
     "DMK backs bill in the Lok Sabha"),
    ("CHESS", (22, 101, 52), "Gukesh-Sindarov draw again; match 2-2",
     "Fourth straight draw in Game 4"),
    ("DAVIS CUP", (22, 101, 52), "Alcaraz powers Spain into Davis Cup final",
     "Spain beats Britain 2-0; Italy awaits today"),
    ("COLLEGE FOOTBALL", (22, 101, 52), "Ohio State routs Michigan 45-0 in rivalry",
     "Jeremiah Smith sets Big Ten TD record"),
    ("MOTOR RACING", (22, 101, 52), "Qatar Grand Prix runs today at Lusail",
     "F1 under lights in Doha, 7pm local"),
    ("ARTIFICIAL INTELLIGENCE", (76, 29, 149), "AI may have cracked encryption maths",
     "Guardian: experts warn of 'bombshell' claims"),
    ("AUSTRALIA", (21, 94, 117), "Victorians vote in state election",
     "State election held across Victoria"),
]

TOP_HEADLINE = "Spain votes in snap election as right leads polls"
TOP_DECK = ("38.7m voters elect 350 seats  ·  PP-Vox tipped for a majority  ·  "
            "Sánchez's eight-year rule on the line  ·  Polls 09:00-20:00 CET")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=3)

    # ---- Masthead ----
    title_f = font(SERIF_B, 56)
    d.text((W // 2, 20), "THE WORLD IN ONE PAGE", font=title_f,
           fill=INK, anchor="ma")
    d.line([(40, 84), (W - 40, 84)], fill=INK, width=2)
    date_f = font(SERIF_B, 27)
    d.text((W // 2, 92), "SUNDAY, 29 NOVEMBER 2026", font=date_f,
           fill=RED, anchor="ma")
    d.line([(40, 128), (W - 40, 128)], fill=INK, width=2)
    sub_f = font(SANS_B, 13)
    d.text((W // 2, 136), "34 STORIES  ·  10 REGIONS  ·  EVERY STORY CHECKED AGAINST A PRIMARY SOURCE",
           font=sub_f, fill=GREY, anchor="ma")

    # ---- Top story ----
    ty = 158
    d.rectangle([16, ty, W - 16, ty + 88], outline=INK, width=2)
    d.rectangle([16, ty, W - 16, ty + 88], fill=(255, 255, 255))
    d.rectangle([24, ty + 8, 24 + 218, ty + 30], fill=RED)
    tag_f = font(SANS_B, 13)
    d.text((24 + 109, ty + 19), "TOP STORY  ·  SPAIN VOTES", font=tag_f,
           fill=(255, 255, 255), anchor="mm")
    head_f = font(SERIF_B, 29)
    d.text((24, ty + 36), TOP_HEADLINE, font=head_f, fill=INK)
    deck_f = font(SANS, 14)
    d.text((24, ty + 68), TOP_DECK, font=deck_f, fill=(60, 60, 60))

    # ---- Story grid: 3 columns x 11 rows ----
    gx, gy = 16, 254
    gw, gh = 992, 730
    cols, rows = 3, 11
    cw = gw // cols
    rh = gh // rows
    tag_f = font(SANS_B, 11)
    hl_f = font(SERIF_B, 13)
    dt_f = font(SANS, 11)
    for i, (region, colour, headline, detail) in enumerate(STORIES):
        r, c = divmod(i, cols)
        x = gx + c * cw
        y = gy + r * rh
        # column rules
        if c > 0:
            d.line([(x - 5, y + 2), (x - 5, y + rh - 4)], fill=RULE, width=1)
        if r > 0:
            d.line([(x + 2, y - 3), (x + cw - 10, y - 3)], fill=RULE, width=1)
        d.text((x + 2, y + 3), region, font=tag_f, fill=colour)
        lines = wrap(d, headline, hl_f, cw - 16)
        yy = y + 18
        for ln in lines[:2]:
            d.text((x + 2, yy), ln, font=hl_f, fill=INK)
            yy += 16
        d.text((x + 2, y + rh - 16), detail, font=dt_f, fill=(70, 70, 70))

    # ---- Footer ----
    d.line([(40, 992), (W - 40, 992)], fill=INK, width=1)
    foot_f = font(SANS, 11)
    d.text((W // 2, 999),
           "Sunday 29 November 2026  ·  Sources: Reuters, AP, BBC, Al Jazeera, AFP, The Guardian, CNN, FDIC, USGS — full list in SOURCES.md",
           font=foot_f, fill=GREY, anchor="ma")

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
