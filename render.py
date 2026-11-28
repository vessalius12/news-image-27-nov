#!/usr/bin/env python3
"""Render the 27 November 2026 world-news front page as a 1024x1024 PNG.

Drawn entirely in code with PIL: no photos, no AI imagery, every word is
real text. Layout: newspaper front page -- masthead naming the day, one lead
story, then six more stories in a two-column grid, with a sources footer.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36
CONTENT_W = W - 2 * MARGIN  # 952

PAPER = (247, 242, 231)
INK = (27, 23, 18)
GREY = (92, 86, 76)
RED = (155, 27, 20)
RULE = (27, 23, 18)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap using real pixel widths."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def centered(draw, text, y, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text(((W - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


def fit_font(draw, path, size, text, max_w):
    """Largest font size at or below `size` whose text fits max_w."""
    while size > 10:
        fnt = ImageFont.truetype(path, size)
        if draw.textlength(text, font=fnt) <= max_w:
            return fnt
        size -= 2
    return ImageFont.truetype(path, 10)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Outer frame: double rule, newspaper style.
    d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=3)
    d.rectangle([22, 22, W - 23, H - 23], outline=INK, width=1)

    y = 40
    # Masthead kicker.
    y = centered(d, "T H E   W O R L D   I N   O N E   D A Y", y,
                 font(SANS_B, 24), RED)
    y += 6
    # The date: the single biggest line on the page (auto-fit to the frame).
    y = centered(d, "FRIDAY, 27 NOVEMBER 2026", y,
                 fit_font(d, SERIF_B, 62, "FRIDAY, 27 NOVEMBER 2026", W - 60),
                 INK)
    y += 4
    y = centered(d, "Seven stories that defined the day, from the Gulf to Brussels to Wall Street",
                 y, font(SANS, 21), GREY)
    y += 16
    # Thick + thin rule under the masthead.
    d.rectangle([MARGIN, y, W - MARGIN, y + 4], fill=INK)
    y += 10
    d.line([MARGIN, y, W - MARGIN, y], fill=INK, width=1)
    y += 14

    # ---- Lead story ----
    lead_tag = font(SANS_B, 20)
    d.text((MARGIN, y), "MIDDLE EAST  •  TOP STORY", font=lead_tag, fill=RED)
    y += 30
    lead_head = font(SERIF_B, 40)
    lines = wrap(d, "U.S. JET DISABLES SHIP IN IRAN BLOCKADE", lead_head, CONTENT_W)
    y = draw_lines(d, lines, MARGIN, y, lead_head, INK, 48)
    y += 6
    lead_body = font(SANS, 21)
    lines = wrap(d, "A U.S. aircraft fired on the Palau-flagged Pacific Archer in the Gulf of "
                  "Oman after it tried to run the naval blockade of Iranian ports.",
                  lead_body, CONTENT_W)
    y = draw_lines(d, lines, MARGIN, y, lead_body, INK, 27)
    y += 12
    d.line([MARGIN, y, W - MARGIN, y], fill=INK, width=1)
    y += 14

    # ---- Six more stories, 2 columns x 3 rows ----
    stories = [
        ("UKRAINE", (29, 78, 137),
         "ZELENSKY: CALLING PUTIN A 'FRIEND' IS STRANGE",
         "Ukraine's president rebuked the label in a BBC interview; Trump replied "
         "that he wants a deal, not a feud."),
        ("EUROPE", (46, 107, 52),
         "EU BUDGET TALKS COLLAPSE",
         "No deal on the 2028-2034 budget or a 45bn euro loan for Ukraine; "
         "leaders try again on 17-18 December."),
        ("EUROPE", (46, 107, 52),
         "FRANCE SLIPS INTO RECESSION",
         "Revised data show GDP fell 0.2% in the third quarter after a slight fall "
         "in Q2; the deficit widened to 5.6% of GDP."),
        ("AMERICAS", (15, 118, 110),
         "MEXICO PROTESTS U.S. DEA TIP LINE",
         "Mexico lodged a formal complaint over a U.S. hotline asking Mexicans to "
         "report drug traffickers and corrupt officials."),
        ("U.S. ECONOMY", (124, 45, 18),
         "U.S. TRADE DEFICIT HITS RECORD $149.5BN",
         "The October goods gap widened to $149.5bn as imports hit a record "
         "$365.3bn, the Census Bureau said."),
        ("MARKETS", (180, 83, 9),
         "STOCKS CAP BEST WEEK IN OVER A YEAR",
         "The S&P 500 rose 1.6% on Friday as Black Friday shopping began after a "
         "storm-hit Thanksgiving."),
    ]
    tag_f = font(SANS_B, 18)
    head_f = font(SERIF_B, 27)
    body_f = font(SANS, 20)
    col_w = (CONTENT_W - 28) // 2  # 462
    row_h = 176
    gx0 = MARGIN
    gy0 = y
    for i, (tag, color, head, body) in enumerate(stories):
        col = i % 2
        row = i // 2
        x = gx0 + col * (col_w + 28)
        yy = gy0 + row * row_h
        d.text((x, yy), tag, font=tag_f, fill=color)
        yy += 26
        lines = wrap(d, head, head_f, col_w)
        yy = draw_lines(d, lines, x, yy, head_f, INK, 33)
        yy += 4
        lines = wrap(d, body, body_f, col_w)
        draw_lines(d, lines, x, yy, body_f, INK, 25)
        # Column divider between the two columns.
        if col == 0:
            d.line([gx0 + col_w + 14, gy0 + row * row_h + 4,
                    gx0 + col_w + 14, gy0 + (row + 1) * row_h - 12],
                   fill=(190, 180, 165), width=1)
        # Row divider.
        if row < 2:
            d.line([MARGIN, gy0 + (row + 1) * row_h - 8,
                    W - MARGIN, gy0 + (row + 1) * row_h - 8],
                   fill=(190, 180, 165), width=1)

    # ---- Footer: sources ----
    fy = gy0 + 3 * row_h + 6
    d.line([MARGIN, fy, W - MARGIN, fy], fill=INK, width=1)
    fy += 8
    centered(d, "Sources: AP  •  Reuters  •  BBC  •  INSEE  •  U.S. Census Bureau",
             fy, font(SANS, 16), GREY)
    fy += 22
    centered(d, "All events of Friday, 27 November 2026", fy, font(SANS_B, 16), GREY)

    img.save("entry.png", "PNG")
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
