import ctypes
import math
import os
import subprocess
import time
import tkinter as tk
from datetime import datetime, timedelta
from tkinter import messagebox

try:
    from PIL import Image, ImageChops, ImageDraw, ImageTk
except ImportError:
    _r = tk.Tk()
    _r.withdraw()
    messagebox.showerror("Missing package", "Please run this in CMD first:\n\npip install pillow")
    raise SystemExit

# ---------- Crisp rendering on high-DPI screens ----------
if os.name == "nt":
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except Exception:
        try:
            ctypes.windll.user32.SetProcessDPIAware()
        except Exception:
            pass

# ---------- Theme ----------
W, H = 420, 620
STOPS = [(0.0, (26, 11, 61)), (0.38, (61, 26, 133)),
         (0.70, (182, 106, 181)), (1.0, (255, 208, 194))]
RING_A, RING_B = (94, 242, 255), (255, 143, 184)
DIAL = "#210f4f"
TRACK = "#3a2d63"
CARD = "#5a3074"
ROUND_BTN = "#74508f"
ROUND_HOVER = "#8a64a6"
PILL = "#3a2b66"
CHIP = "#e8cbe3"
CHIP_HOVER = "#f6e2f1"
INK = "#2a1060"
WHITE = "#ffffff"
MUTED = "#d9d2f5"
DANGER = "#ff6b88"
CYAN = "#7ff3ff"

LOGOS = {
    36: "iVBORw0KGgoAAAANSUhEUgAAACQAAAAkCAYAAADhAJiYAAAEUklEQVR42rWYS4hcRRSG/9vdM5MEnQzGF1ESxReoiIqRQYhEEQlkoWajIkGNEYVEFwqiiPjABwYFFyqiBB+EoKALxYVgVFSCSnRhQiI6imGCLlRiHDWZmXT35yJ/DYfi3p7p7rHg0vdWnzp16j//OaeqCkB9trqktqS+FUlSo8/xhaSW5rHVrLSXp25Urpe01H396CskFbU+FoKkkyRtlbTJ3/X5QKhXV7UlPWG3b5R0uqRmHzqPNqDo8mkAAlYALWCao+0t9zd60DnzFEDRA6ptSZ9KWmlUEqdWub+RkT1xpCM2ktrqEZ0bjErTKB3x906g7ieNURfPwm4QSnKLJO2WtNxIJSK3/L5B0hZJQ5KmJG02ktMlpG9Z77Ck3yS9qB7QecRoJO68AowHpH4Bllq+AVwKtOncPjAn50zq5ILTgH88cQvY7/57sgnuDG44Gxize6eBqSD3JXB1kK2pS3TetKKk9Cb3L/KkPwHXuO944Glg0rJHgiG/AhuD3kZatLowZmXmqs8z9M4BBiy7wW7E7mqGsc8BJ1uuyNPEbAbVQtTsDEpb5kYBDAXIVwFfBSQmw/v7wMVBdqBsTs0RndsyV72afO7fs4BtFYbsBtYGQxoeV3RrUM3PiH3eMvQTwKlWvthRNxF4ktzzB3AfsNCyeX7q2qCEzuZs1ZvcfzPwQ0BiKnDmZWBZMGSgEypzMSgS9XCWiUeB7RXu2Q5cFtwzlGXing1K6Lybhex3AYmYT8ZCChCwILyvdkReMpfiqw7GrA71KrZ2MHDCHBr2mMFQv84D3g7jPgwunLNBteDzXZlB7Sy5bQXODNGWctBxwFPAoYBuyl1rZ0NJFejclRkTDdkBXFnCkwJYD+wrWUDT32OOunoVyZURuQacCPyebb5w5r09uCQS9grzpIzoP2eLe6ATSipB54WsRBxyTVoSMmxKiGcAb5SEPsAe17UR7wBSHvvLeaxWxqe8nlyQre4d4PyAxKB/jwUeAg6WJMQ/gQctk8bdkhn8ehVKCu4S8JEHfA2sqQjjG4HvK1B5LRTOyLGBUOOmzafRMqOU1asJE3qwhCejDt0ynnySNljAKcAW4H5v1FSxW9hR5raE0DHeZC3P9ieyv18yB3JEfgTWWW4EeAw4EP4/YOMut8zzmY51OUq5yyIqC4B7HXEpSlIY/+3JF4dk92iWQKey78+Ahz22ZbeNm2upkM8YVAtuEnAd8G2Fe7Z5W6qSqFvmsN4b5PP00crSwOMRJYUMK+Ai4L0KQ74ArioxJGb5iPK11hWRmg7otP3+r9NHAdSTgiXAsyHdT4WTwn7gjjBho0M9qmcLFHCuS8m+zIXNMM/MqVfOGQdLjiaTwDPACVX731k2d42Mm8Mm8ccVR6E1gApgj6RJSYfDkXdc0pOSdoV7pFafVz7N0LdC0q2SLgyHzW8k3V3McoM2n7djRbgXqNSXH6ULC9dmDv//T6uX3L4hSf8Ber2OReVXFtEAAAAASUVORK5CYII=",
    45: "iVBORw0KGgoAAAANSUhEUgAAAC0AAAAtCAYAAAA6GuKaAAAFk0lEQVR42s2ZW6hVVRSG/732OurJstQsK8kKIyvQKMIoCbFMq5ekoBsURiZRBlEkBWFEDykGXehGYmQPhkWldBWqB7thFzJ9yDAy8tLFRLGL5+yz19dDY8pgMtfa7rP3IRdMWJd5+cc//znGmHPVAHX5qknqeqf+yoagzyEFLEl5lxmWpLoBL4bKgMwG60YJYB+XdKfd513s/2CpAbUuGV9IOl3SFkm/SJosaf9QSCbr8uJbas/jJd1vhnR93XSD6bqkAUlzJL0rqWlG9EmaKmmrm4nDgunA8DBJSyIP0mvvcIv0sACdGbMLJE2x+7qVpqS5kmbZTNQTBmeDKHQij9DuWEmbJY2NvhUGdKOk850LpMPFmecdsjwgabGkcY5lr/Wm6Xq+pGfMBWLvF0u6UFIjMQv+CmthlKR9kpYL/mO7zVIHBEwF+oEmMAAUwPfADrsP734FxljbHmt7Ge1dnwIzgbxT0OuswwErANOAee59n92vtLbDHPCnrc4B10fDngtrtwm42uoLqA0GdG6Nr0oAXmvfhttgYeACeA4Y4Qa/ztUpXF/hfg/wADDS6tettA06s4a9JoMggSbwD3CG1REwxwb/CLjYgZ0GvBdNfeEMB1gBnOLa5B5Hu6DDtN6XYHmpfetxErrEDXwy8KyrH4xtOLCxgT1GQm2woOvWwQRgb7T4dgCj7XvmpjJI5V5bjCSMBfgBuDlitl6GRYPQ8ouJgec5ZnI3+FzgmwTYpj3/CTwCHGP1s1gKnYAOQC5wDAfAG4yV4Q7sVODNBFjP7ipgcpluuwE6TNX6CEQBzHADjwOWmcvCGeh1+7n56Erddgo6sHxDQharHUsLgJ8rdLsduN31lxvgertuV4fg4jLgKGBbFOV2A2OBS00i4WpEuj0APGazIOeFvPa7ynTo+GEHqGmgV1jAIHJhnt01pm8vhR73fA4w3QWPjkGHTk6zVd6MIlxfFBi8bjdaxFQkhRB4jgYesoC0HTjSudSOQAeWVzsm4yvW7W/APS5c1xNSuAnY6hYqZsAhexC1ADyjArCXQtOi3YQKKUwHPoy037SyHzg1muG2QdcN+JcJ0EUkhXWWT5SBnQi8ECVFA1E4D35bgw0ugeX5CcD+/jvL1JRwYQKOABYBf0TaL5NZ4fKOvB3QwcWNAXa66fMp417gQVs8Zbq9Btic0L7v43lbzEUiutbbAR0GXmad9EfMvGTepEwK5wFvtwjfK4FJFXnMLVG2WAk6WHeWuaI+N9D6KFz3uE4FnAA85bSeCt8f23bJy+mkRMa4M8oYK0EHln2i86NZXot0G+oOA+4CdlW4wW3AbQ7s8GiGFlXk5nkV6ABitksZHzWLQ5iNpXAl8FVF+P7LBg/he0S0G8nMgJHAlsQuaHKZC5SbhtHG7OtRyhiDPRt4rUX4ftXqhTZXmPvcZ5qe6WYvLNyY7TVlbMu5qFnAtQmwIfSOBZYAf1fo9gvg8mhhrio5EtgA3AGMt7pvJIDPabVHVIkLy4BbgZ8qdLsLWBilnVNcuMYZ2HCuD8sWn7Tt1v7IBX7rfH9W5vJiKcwEPqnQbT/whGMrrI+wTxxnW7H1EcsNV3xa0JcIZAtjF5jyHjI/+nKCWT/IW8C5LXYgcuUiYLmLkLjdeCMhn8K+/w4c512gHPUCRlnGta8i9MYnPnlFSpm576H+icDdwNcJ9puJd9hJ1EFteyZutAOYstC72847euMTnzY2x3m0dmYDr5h7TI0bSOt3m4k8TJs/8emLdFtYljZxMDvnEvZ7IvlMAhabv47T337D8H4wVi1OKj8wowa9c24BPma/13z2OwY2vq4HVANmRGfLuH8mnyX+DQ7Vr8Fw3h2uMyUdHx2+75G0qXYIv5mzIQSrkl8alQTVgFan8Oj/ubLEDyYkFf8CPHHJbI76/HwAAAAASUVORK5CYII=",
    54: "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",
    72: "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",
}

NO_WINDOW = 0x08000000 if os.name == "nt" else 0
SS = 3  # supersampling = smooth, anti-aliased edges


def run_shutdown(*args):
    try:
        subprocess.run(["shutdown", *args], creationflags=NO_WINDOW,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception:
        pass


root = tk.Tk()
root.title("Shutdown Timer")
ICON_PNG = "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"
try:
    root.iconphoto(True, tk.PhotoImage(data=ICON_PNG))
except Exception:
    pass
S = max(1.0, root.winfo_fpixels("1i") / 96)


def s(v):
    return int(round(v * S))


def u(v):
    """design px -> supersampled px"""
    return int(round(v * S * SS))


def lerp(a, b, t):
    return a + (b - a) * t


def grad_color(t):
    for (t0, c0), (t1, c1) in zip(STOPS, STOPS[1:]):
        if t <= t1:
            k = (t - t0) / (t1 - t0)
            return tuple(int(lerp(c0[i], c1[i], k)) for i in range(3))
    return STOPS[-1][1]


root.geometry(f"{s(W)}x{s(H)}")
root.resizable(False, False)
canvas = tk.Canvas(root, width=s(W), height=s(H), highlightthickness=0, bd=0)
canvas.pack()
keep = []  # keep image references alive


def new_layer(wp, hp):
    return Image.new("RGBA", (wp * SS, hp * SS), (0, 0, 0, 0))


def finish(layer, wp, hp):
    return layer.resize((wp, hp), Image.LANCZOS)


# ---------- Static background (gradient + dial + cards, all anti-aliased) ----------
Wp, Hp = s(W), s(H)
base = Image.new("RGB", (Wp, Hp))
bd = ImageDraw.Draw(base)
for y in range(Hp):
    bd.line([(0, y), (Wp, y)], fill=grad_color(y / (Hp - 1)))

CX, CY, R = W // 2, 204, 104
layer = new_layer(Wp, Hp)
d = ImageDraw.Draw(layer)
d.rounded_rectangle([u(316), u(30), u(396), u(58)], radius=u(14), fill=PILL)
d.ellipse([u(CX - 110), u(CY - 110), u(CX + 110), u(CY + 110)], fill=DIAL)
d.ellipse([u(CX - R - 6), u(CY - R - 6), u(CX + R + 6), u(CY + R + 6)],
          outline=TRACK, width=u(12))
d.rounded_rectangle([u(24), u(340), u(204), u(432)], radius=u(20), fill=CARD)
d.rounded_rectangle([u(216), u(340), u(396), u(432)], radius=u(20), fill=CARD)
base = base.convert("RGBA")
base.alpha_composite(finish(layer, Wp, Hp))
bg_photo = ImageTk.PhotoImage(base)
keep.append(bg_photo)
canvas.create_image(0, 0, image=bg_photo, anchor="nw")

# ---------- Header ----------
best = min(LOGOS, key=lambda px: abs(px - 34 * S))
logo_img = tk.PhotoImage(data=LOGOS[best])
canvas.create_image(s(41), s(44), image=logo_img)
canvas.create_text(s(70), s(44), anchor="w", text="Shutdown Timer", fill=WHITE,
                   font=("Segoe UI", 15, "bold"))
pill_text = canvas.create_text(s(356), s(44), text="Idle", fill=WHITE,
                               font=("Segoe UI", 9, "bold"))

# ---------- Progress ring (smooth gradient arc with round ends) ----------
rp = s(2 * (R + 6))
diag = Image.new("RGB", (rp, rp))
dd = ImageDraw.Draw(diag)
for k in range(2 * rp):
    t = k / (2 * rp - 1)
    dd.line([(k, 0), (0, k)], width=2,
            fill=tuple(int(lerp(RING_A[i], RING_B[i], t)) for i in range(3)))
rm = Image.new("L", (rp * SS, rp * SS), 0)
rmd = ImageDraw.Draw(rm)
c = rp * SS / 2
ro, ri = (R + 6) * S * SS, (R - 6) * S * SS
rmd.ellipse([c - ro, c - ro, c + ro, c + ro], fill=255)
rmd.ellipse([c - ri, c - ri, c + ri, c + ri], fill=0)
ring_alpha = rm.resize((rp, rp), Image.LANCZOS)


def make_ring(frac):
    if frac <= 0:
        return Image.new("RGBA", (rp, rp), (0, 0, 0, 0))
    mask = Image.new("L", (rp * SS, rp * SS), 0)
    md = ImageDraw.Draw(mask)
    md.pieslice([0, 0, rp * SS - 1, rp * SS - 1], start=-90,
                end=-90 + 360 * min(frac, 1.0), fill=255)
    rc = (R * S * SS)
    cap = 6 * S * SS
    for ang in (-90, -90 + 360 * min(frac, 1.0)):
        a = math.radians(ang)
        x, y = c + rc * math.cos(a), c + rc * math.sin(a)
        md.ellipse([x - cap, y - cap, x + cap, y + cap], fill=255)
    wedge = mask.resize((rp, rp), Image.LANCZOS)
    out = diag.convert("RGBA")
    out.putalpha(ImageChops.multiply(ring_alpha, wedge))
    return out


ring_item = canvas.create_image(s(CX), s(CY), image="")
ring_state = {"key": -1}


def set_ring(frac):
    key = int(round(max(0.0, min(1.0, frac)) * 720))
    if key == ring_state["key"]:
        return
    ring_state["key"] = key
    ph = ImageTk.PhotoImage(make_ring(key / 720))
    keep.append(ph)
    if len(keep) > 40:
        del keep[1:20]
    canvas.itemconfig(ring_item, image=ph)
    ring_state["photo"] = ph


time_text = canvas.create_text(s(CX), s(CY - 8), text="01:00:00", fill=WHITE,
                               font=("Consolas", 30, "bold"))
status_text = canvas.create_text(s(CX), s(CY + 32), text="Pick a time and hit start",
                                 fill=MUTED, font=("Segoe UI", 10))

# ---------- Button images (anti-aliased) ----------
def button_images(w, h, fill, hover, outline=None, ow=0, glyph=None, circle=False):
    wp, hp = s(w), s(h)
    photos = []
    for col in (fill, hover):
        lay = new_layer(wp, hp)
        dr = ImageDraw.Draw(lay)
        box = [0, 0, wp * SS - 1, hp * SS - 1]
        if circle:
            dr.ellipse(box, fill=col)
        else:
            dr.rounded_rectangle(box, radius=hp * SS // 2, fill=col,
                                 outline=outline, width=u(ow) if outline else 0)
        if glyph:
            cx, cy, arm, gw = wp * SS / 2, hp * SS / 2, u(8), u(3)
            segs = [(cx - arm, cy, cx + arm, cy)]
            if glyph == "plus":
                segs.append((cx, cy - arm, cx, cy + arm))
            for x1, y1, x2, y2 in segs:
                dr.line([(x1, y1), (x2, y2)], fill=WHITE, width=gw)
                for x, y in ((x1, y1), (x2, y2)):
                    dr.ellipse([x - gw / 2, y - gw / 2, x + gw / 2, y + gw / 2], fill=WHITE)
        photos.append(ImageTk.PhotoImage(finish(lay, wp, hp)))
    keep.extend(photos)
    return photos


# ---------- Hours / Minutes cards ----------
vals = {"h": 1, "m": 0}
limits = {"h": 99, "m": 59}
COLS = {"h": 114, "m": 306}
num_items = {}
state = {"end": None, "total": 0, "job": None}

canvas.create_text(s(COLS["h"]), s(357), text="HOURS", fill=MUTED, font=("Segoe UI", 8, "bold"))
canvas.create_text(s(COLS["m"]), s(357), text="MINUTES", fill=MUTED, font=("Segoe UI", 8, "bold"))
for k, x in COLS.items():
    num_items[k] = canvas.create_text(s(x), s(399), text=f"{vals[k]:02d}", fill=WHITE,
                                      font=("Consolas", 27, "bold"))


def refresh():
    for k, item in num_items.items():
        canvas.itemconfig(item, text=f"{vals[k]:02d}")
    if state["end"] is None:
        canvas.itemconfig(time_text, text=f"{vals['h']:02d}:{vals['m']:02d}:00")


def bump(key, d_):
    vals[key] = (vals[key] + d_) % (limits[key] + 1)
    refresh()


def set_time(h, m):
    vals["h"], vals["m"] = h, m
    refresh()


def make_round(cx, cy, key, d_):
    tag = f"rb_{key}_{d_}"
    normal, hover = button_images(44, 44, ROUND_BTN, ROUND_HOVER,
                                  glyph="plus" if d_ > 0 else "minus", circle=True)
    item = canvas.create_image(s(cx), s(cy), image=normal, tags=(tag,))
    job = {"id": None}

    def repeat():
        bump(key, d_)
        job["id"] = root.after(70, repeat)

    def press(e):
        bump(key, d_)
        job["id"] = root.after(380, repeat)

    def release(e=None):
        if job["id"]:
            root.after_cancel(job["id"])
            job["id"] = None

    def enter(e):
        canvas.itemconfig(item, image=hover)
        canvas.config(cursor="hand2")

    def leave(e):
        release()
        canvas.itemconfig(item, image=normal)
        canvas.config(cursor="")

    canvas.tag_bind(tag, "<Enter>", enter)
    canvas.tag_bind(tag, "<Leave>", leave)
    canvas.tag_bind(tag, "<Button-1>", press)
    canvas.tag_bind(tag, "<ButtonRelease-1>", release)


for k, x in COLS.items():
    make_round(x - 62, 399, k, -1)
    make_round(x + 62, 399, k, +1)


def on_wheel(e):
    if s(340) <= e.y <= s(432):
        bump("h" if e.x < s(W // 2) else "m", 1 if e.delta > 0 else -1)


canvas.bind("<MouseWheel>", on_wheel)

# ---------- Pill buttons ----------
_btn_id = [0]


def make_button(cx, cy, w, h, text, fill, hover, fg, command, size=11, outline=None):
    _btn_id[0] += 1
    tag = f"btn{_btn_id[0]}"
    normal, hov = button_images(w, h, fill, hover, outline=outline, ow=2)
    item = canvas.create_image(s(cx), s(cy), image=normal, tags=(tag,))
    canvas.create_text(s(cx), s(cy), text=text, fill=fg,
                       font=("Segoe UI", size, "bold"), tags=(tag,))
    canvas.tag_bind(tag, "<Enter>", lambda e: (canvas.itemconfig(item, image=hov),
                                               canvas.config(cursor="hand2")))
    canvas.tag_bind(tag, "<Leave>", lambda e: (canvas.itemconfig(item, image=normal),
                                               canvas.config(cursor="")))
    canvas.tag_bind(tag, "<Button-1>", lambda e: command())


for x, label, (ph, pm) in [(66, "15 min", (0, 15)), (160, "30 min", (0, 30)),
                           (254, "1 hour", (1, 0)), (348, "2 hours", (2, 0))]:
    make_button(x, 471, 86, 38, label, CHIP, CHIP_HOVER, INK,
                lambda ph=ph, pm=pm: set_time(ph, pm), size=10)


# ---------- Timer logic ----------
def tick():
    if state["end"] is None:
        return
    left = max(0, state["end"] - time.time())
    h, rem = divmod(int(left + 0.999), 3600)
    m, sec = divmod(rem, 60)
    canvas.itemconfig(time_text, text=f"{h:02d}:{m:02d}:{sec:02d}")
    set_ring(left / state["total"])
    if left <= 0:
        canvas.itemconfig(status_text, text="Shutting down...")
        return
    state["job"] = root.after(200, tick)


def start():
    secs = vals["h"] * 3600 + vals["m"] * 60
    if secs <= 0:
        canvas.itemconfig(status_text, text="Pick a time first", fill=DANGER)
        return
    stop(silent=True)
    run_shutdown("/s", "/t", str(secs))
    state["total"] = secs
    state["end"] = time.time() + secs
    at = (datetime.now() + timedelta(seconds=secs)).strftime("%I:%M %p")
    canvas.itemconfig(status_text, text=f"Shuts down at {at}", fill=MUTED)
    canvas.itemconfig(pill_text, text="Running", fill=CYAN)
    set_ring(1.0)
    tick()


def stop(silent=False):
    run_shutdown("/a")
    if state["job"]:
        root.after_cancel(state["job"])
    state.update(end=None, total=0, job=None)
    set_ring(0)
    canvas.itemconfig(pill_text, text="Idle", fill=WHITE)
    refresh()
    canvas.itemconfig(status_text, fill=MUTED,
                      text="Pick a time and hit start" if silent else "Cancelled")


make_button(93, 569, 138, 54, "Cancel", "#ebb4be", "#f2c6cf", INK, stop,
            size=12, outline=INK)
make_button(285, 569, 222, 54, "Start timer", INK, "#3d1a85", WHITE, start, size=12)

set_ring(0)
root.mainloop()
