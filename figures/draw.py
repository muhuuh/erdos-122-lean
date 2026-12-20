"""Recreate the number-line illustration. Python 3 and Pillow. No Lean dependency."""
from functools import lru_cache
import math
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W, H = 1152, 744
BG, INK, SOFT = "#0e1728", "#f0f5ff", "#adbed7"
TEAL, AMBER = "#4de3c3", "#ffc470"
END, STEP = 1050, 40


def counts(n):
    divisors = [d for d in range(1, n+1) if n % d == 0]
    primes = [d for d in divisors if d > 1 and all(d % k for k in range(2, math.isqrt(d)+1))]
    return len(divisors), len(primes)


hits = [[n for n in range(1, 319) if n + counts(n)[i] == 318] for i in range(2)]
assert hits == [[300, 306, 310, 314], [315, 316, 317]]


@lru_cache(None)
def font(size, bold):
    for name in (os.getenv("FONT_BOLD" if bold else "FONT_REGULAR"),
                 "segoeuib.ttf" if bold else "segoeui.ttf",
                 "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"):
        if name:
            try:
                return ImageFont.truetype(name, size)
            except OSError:
                pass
    raise RuntimeError("Set FONT_REGULAR and FONT_BOLD to TrueType font paths.")


def frame(t):
    im = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(im)

    def label(x, y, msg, size, color=INK, bold=False, anchor="lm"):
        draw.text((x, y), msg, font=font(size, bold), anchor=anchor, fill=color)

    label(46, 51, "Seven ways to reach 318", 42, INK, True)
    label(47, 105, "Each row starts at a different integer. The counting rule sets the length of the step.", 24, SOFT)
    for i, (nums, top, color, title) in enumerate([
        (hits[0], 158, TEAL, "τ(n)    Add the number of divisors"),
        (hits[1], 458, AMBER, "ω(n)    Add the number of distinct prime factors")]):
        last = top + (260 if i == 0 else 210)
        draw.rounded_rectangle((28, top, W-28, last), radius=18, fill="#152238", outline="#2a3c56", width=2)
        label(51, top+35, title, 26, color, True)
        label(1090, top+35, f"{len(nums)} inputs", 22, color, True, "rm")
        for tick in range(300, 319):
            x = END - STEP * (318-tick)
            draw.line((x, top+72, x, last-20), fill="#556983" if tick % 3 == 0 else "#23324a",width=1)
        draw.line((END, top+72, END, last-20), fill=color,width=2)
        for k, n in enumerate(nums):
            y = top + 92 + k*48
            count = counts(n)[i]
            x0 = END - STEP*count
            phase = min(1, max(0, (t-0.09*k)/0.70))
            x1 = round(x0 + STEP*count*(1-math.cos(math.pi*phase))/2)
            label(56, y, str(n), 25, INK, True)
            label(122, y, f"+ {count}", 25, color, True)
            label(196, y, "= 318", 25, INK if phase>=1 else "#7086a3", True)
            draw.line((x0,y,END,y), fill="#617792",width=2)
            draw.line((x0,y,x1,y), fill=color,width=5)
            draw.ellipse((x0-6,y-6,x0+6,y+6), fill="#152238",outline=color,width=3)
            draw.ellipse((x1-9,y-9,x1+9,y+9),fill=color)
            if phase>=1:
                draw.ellipse((x1-4,y-4,x1+4,y+4),fill=BG)
    for n in range(300,319,3):
        label(END-STEP*(318-n),437,str(n),21,INK if n==318 else SOFT,n==318,"mm")
    return im


if __name__ == "__main__":
    frame(1).save(HERE / "seven-ways.png")
    frames = [frame(k / 72) for k in range(73)]
    frames[0].save(HERE / "seven-ways.gif", save_all=True, append_images=frames[1:],
                   loop=0, duration=[950]+[60]*71+[3200], optimize=True)
