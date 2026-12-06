#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news front page (1024x1024 PNG).

Written from scratch for news-image-20261206. Layout: navy masthead with
the date, three lead stories, then three columns of region sections.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 28
GUTTER = 20
COL_W = (W - 2 * MARGIN - 2 * GUTTER) // 3

NAVY = (26, 42, 74)
GOLD = (201, 162, 39)
GOLD_LIGHT = (232, 196, 90)
INK = (20, 20, 20)
GREY = (90, 90, 90)
LIGHT_GREY = (230, 230, 230)
RED = (150, 30, 30)

FDIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FDIR + name, size)


F_KICKER = font("DejaVuSans-Bold.ttf", 19)
F_DATE = font("DejaVuSerif-Bold.ttf", 42)
F_META = font("DejaVuSans-Bold.ttf", 13)
F_META_SM = font("DejaVuSans.ttf", 11)
F_TOP_LABEL = font("DejaVuSans-Bold.ttf", 12)
F_TOP_HEAD = font("DejaVuSerif-Bold.ttf", 18)
F_TOP_SUB = font("DejaVuSans.ttf", 12)
F_BAR = font("DejaVuSans-Bold.ttf", 12)
F_HEAD = font("DejaVuSerif-Bold.ttf", 15)
F_SUB = font("DejaVuSans.ttf", 11)
F_FOOT = font("DejaVuSans.ttf", 10)


def wrap_lines(text, fnt, width, max_lines):
    """Greedy word wrap; truncate with an ellipsis if over max_lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
            if len(lines) == max_lines:
                break
    if cur and len(lines) < max_lines:
        lines.append(cur)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
    # If text was cut, mark the last line.
    joined = " ".join(lines)
    if len(joined) < len(text):
        last = lines[-1]
        while fnt.getlength(last + "…") > width and len(last) > 1:
            last = last[:-1]
        lines[-1] = last + "…"
    return lines


def draw_text_block(d, x, y, width, head_fnt, head, sub_fnt, sub,
                    head_max=2, sub_max=1, head_color=INK, sub_color=GREY):
    """Draw headline + sub; return the y just below the block."""
    hl = wrap_lines(head, head_fnt, width, head_max)
    for ln in hl:
        d.text((x, y), ln, font=head_fnt, fill=head_color)
        y += head_fnt.size + 3
    sl = wrap_lines(sub, sub_fnt, width, sub_max)
    for ln in sl:
        d.text((x, y), ln, font=sub_fnt, fill=sub_color)
        y += sub_fnt.size + 4
    return y


TOP = [
    ("US F-16 down over Hormuz; five tankers ablaze",
     "Pilot rescued by drone boat; US probes if friendly fire hit the jet."),
    ("China tested satellite missile interception",
     "Reuters: a satellite in orbit fired at a ground-launched missile in October."),
    ("Trump warns of 300% tariffs for firms not building in US",
     "At the Reagan Library, he defends his foreign policy after election setbacks."),
]

# (region title, bar colour, [(headline, sub), ...])
SECTIONS = [
    ("NORTH AMERICA", (150, 30, 30), [
        ("Fort Hood gunman executed by firing squad",
         "First US military firing-squad execution since WWII."),
        ("Trump names Mike Waltz as press secretary",
         "The UN ambassador takes the podium from January 1."),
        ("Nvidia delays filing over control lapses",
         "Cites weak controls; reviews Taiwan shipments."),
        ("US stocks to trade 23 hours a day",
         "Round-the-clock trading starts 9 p.m. ET Sunday."),
        ("Bitcoin falls below $42,000",
         "First time under that mark in three years."),
    ]),
    ("EUROPE", (52, 96, 140), [
        ("UK spy chief: 600,000 Russian troops killed",
         "Moscow escalates AI-amplified disinformation."),
        ("Hegseth presses Congress for $1.5tn defence budget",
         "Trump wants $1.5 trillion for 2027, up from $901bn."),
        ("England book Women's World Cup spot",
         "Big win over Ukraine seals qualification."),
        ("Judge lets Trump close Kennedy Center — for now",
         "Closure allowed, but demolition blocked for now."),
        ("Corgis in Christmas jumpers honour late Queen",
         "London stroll marks Elizabeth II's memory."),
    ]),
    ("ASIA", (110, 70, 150), [
        ("26 killed in China's tunnel fire",
         "Deadliest road tunnel fire on record, in eastern China."),
        ("Hackers used AI to breach US agencies",
         "Reuters links the intrusions to China."),
        ("Henna joins UNESCO heritage list",
         "India's tally of intangible heritage entries reaches 17."),
        ("Pakistan ends mine siege; 8 hostages dead",
         "All militants killed in the Reko Diq rescue, PM says."),
    ]),
    ("MIDDLE EAST", (140, 95, 30), [
        ("Saudi coalition downs missile bound for Riyadh",
         "Interceptor stops a missile aimed at the Saudi capital."),
        ("Iran: US bases are legitimate targets",
         "Araghchi says no country can deny Iran self-defence."),
        ("Gaza flooding raises health risks in tents",
         "Rain floods camps; 40,000 shelters damaged since Nov."),
        ("UN condemns West Bank church attacks",
         "Also notes Ebola trial doses and Yemen water crisis."),
    ]),
    ("AFRICA", (40, 130, 70), [
        ("Gambians await vote results",
         "Incumbent Barrow seeks a third presidential term."),
        ("UN warns of famine risk in Horn of Africa",
         "Guterres seeks $2.8bn to avert widespread hunger."),
        ("Fighting drives 100,000 from South Kivu",
         "Families flee into Burundi as aid strains, UNICEF warns."),
    ]),
    ("LATIN AMERICA", (180, 140, 20), [
        ("Brazil's Lula has cancerous skin lesion removed",
         "President undergoes procedure; office says he is well."),
        ("Brazil court allows Discord livestreams",
         "Platform was suspended over a teen's death."),
        ("Brazil's economy shrinks 0.4%",
         "High interest rates curb spending, data shows."),
    ]),
    ("OCEANIA & SPORT", (40, 110, 170), [
        ("Celtic's five-star second half retakes top spot",
         "Champions back to the summit in Scotland."),
        ("Chess title match resumes with Game 10",
         "Sindarov leads Gukesh 5.5–3.5 in Geneva."),
        ("Woods fires 73 in golf comeback",
         "Tiger shows improvement on his return."),
    ]),
    ("SCIENCE & CULTURE", (90, 100, 110), [
        ("UK selects Quantinuum for fault-tolerant quantum",
         "Government backs next-gen quantum computing."),
        ("FBI: AI is helping hackers automate attacks",
         "Bureau warns of AI-driven cyberattacks on US targets."),
    ]),
]

# Column assignment: (sections per column)
COLUMNS = [[0, 1], [2, 3, 7], [4, 5, 6]]


def main():
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    d.rectangle([0, 0, W, 104], fill=NAVY)
    d.text((MARGIN, 14), "THE WORLD IN ONE DAY", font=F_KICKER, fill=GOLD_LIGHT)
    d.text((MARGIN, 40), "SUNDAY, 6 DECEMBER 2026", font=F_DATE, fill="white")
    d.text((W - MARGIN - F_META.getlength("32 STORIES  ·  8 REGIONS"), 18),
           "32 STORIES  ·  8 REGIONS", font=F_META, fill="white")
    d.text((W - MARGIN - F_META_SM.getlength("ALL EVENTS REPORTED TODAY"), 44),
           "ALL EVENTS REPORTED TODAY", font=F_META_SM, fill=(200, 205, 220))
    d.rectangle([0, 104, W, 108], fill=GOLD)

    # ---- Top stories ----
    y0 = 122
    top_x = [MARGIN + i * (COL_W + GUTTER) for i in range(3)]
    max_y = y0
    for i, (head, sub) in enumerate(TOP):
        x = top_x[i]
        d.text((x, y0), "TOP STORY", font=F_TOP_LABEL, fill=RED)
        y = draw_text_block(d, x, y0 + 20, COL_W, F_TOP_HEAD, head,
                            F_TOP_SUB, sub, head_max=3, sub_max=3)
        max_y = max(max_y, y)
    d.line([(MARGIN, max_y + 8), (W - MARGIN, max_y + 8)], fill=LIGHT_GREY, width=1)

    # ---- Region columns ----
    body_y = max_y + 22
    for ci, secs in enumerate(COLUMNS):
        x = MARGIN + ci * (COL_W + GUTTER)
        y = body_y
        for si in secs:
            title, colour, stories = SECTIONS[si]
            d.rectangle([x, y, x + COL_W, y + 24], fill=colour)
            d.text((x + 8, y + 5), title, font=F_BAR, fill="white")
            y += 24 + 8
            for head, sub in stories:
                y = draw_text_block(d, x, y, COL_W, F_HEAD, head,
                                    F_SUB, sub, head_max=2, sub_max=1)
                y += 8
            y += 5
        # thin divider between columns
        if ci < 2:
            d.line([(x + COL_W + GUTTER // 2, body_y),
                    (x + COL_W + GUTTER // 2, H - 40)], fill=LIGHT_GREY, width=1)

    # ---- Footer ----
    foot = "Sources: Reuters · AP · AFP · BBC · The Guardian — compiled 6 December 2026"
    d.text(((W - F_FOOT.getlength(foot)) / 2, H - 26), foot,
           font=F_FOOT, fill=GREY)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
