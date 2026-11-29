#!/usr/bin/env python3
"""2026-11-29 reel «یه کلیپ خام، پنج جور ادیت», rebuilt in the look and motion of Shahin's third reference (the ROAR ad):
warm paper, deep red, black; cards on a concrete pedestal with a printing receipt and a red starburst; negative flashes;
a red flashlight cone; tall cards picked by a black cursor; text-only blur-ins; a camera flying along a wiggly line from
one red tile to the next; result cards; a grey folder; a letter-by-letter typed ending with a wordmark.
The motion rows and the mapping are in .reanimate/roar/spec.md (not committed).

usage: python3 build_styles.py [VOICE.wav] [WHISPER.json]   -> index.html, assets/music.wav, assets/sfx.wav, timing.json
Footage: python3 tools/styles_footage.py; textures: python3 tools/prep_styles.py.
"""
import json, os, random, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools"))
import build as B

A = B.A; esc = B.esc; SR = B.SR
VN = 0


def vid(src, start, dur, ms=0.0, cls="clip"):
    global VN; VN += 1
    return (f'<video id="v{VN}" class="{cls}" muted playsinline src="assets/video/{src}" data-start="{start:.3f}" '
            f'data-duration="{dur:.3f}" data-media-start="{ms:.3f}" data-track-index="3"></video>')


def words(items, cls="w"):
    """items: (text, time, red) -> word spans that blur in on their time"""
    return " ".join(f'<span class="{cls}{" r" if r else ""}" data-t="{t:.3f}">{esc(x)}</span>' for x, t, r in items)


ICON = {
    "film": '<rect x="14" y="30" width="72" height="52" rx="6"/><path d="M14 30 L22 14 H86 L78 30 M34 14 L28 30 M52 14 L46 30 M70 14 L64 30"/>',
    "bolt": '<path d="M56 8 L24 54 H48 L40 92 L76 40 H52 Z"/>',
    "type": '<path d="M20 22 H80 M50 22 V82 M36 82 H64"/>',
    "tape": '<rect x="12" y="24" width="76" height="52" rx="6"/><circle cx="34" cy="48" r="9"/><circle cx="66" cy="48" r="9"/><path d="M28 76 L34 64 H66 L72 76"/>',
    "split": '<rect x="12" y="18" width="76" height="64" rx="6"/><path d="M50 12 V88 M30 50 H44 M38 42 L44 50 L38 58 M56 50 H70 M62 42 L56 50 L62 58"/>',
}
CURSOR = '<svg viewBox="0 0 60 78" width="78" height="101"><path d="M3 3 L3 62 L18 48 L29 74 L40 69 L29 44 L49 44 Z"/></svg>'
STAR = lambda n, ro, ri: " ".join(f"{100 + (ro if i % 2 == 0 else ri) * np.sin(np.pi * i / n):.1f},{100 - (ro if i % 2 == 0 else ri) * np.cos(np.pi * i / n):.1f}" for i in range(2 * n))


def wiggle(rnd, x0, y0, x1, y1, n=5, amp=170):
    """a hand-drawn line from (x0,y0) to (x1,y1): n cubic segments with loose loops"""
    pts = [(x0, y0)]
    for i in range(1, n):
        f = i / n
        pts.append((x0 + (x1 - x0) * f + rnd.uniform(-amp, amp), y0 + (y1 - y0) * f + rnd.uniform(-amp * 0.4, amp * 0.4)))
    pts.append((x1, y1))
    d = f"M{pts[0][0]:.0f} {pts[0][1]:.0f}"
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        c1 = (ax + rnd.uniform(-200, 200), ay + rnd.uniform(40, 220)); c2 = (bx + rnd.uniform(-200, 200), by - rnd.uniform(40, 220))
        d += f" C{c1[0]:.0f} {c1[1]:.0f} {c2[0]:.0f} {c2[1]:.0f} {bx:.0f} {by:.0f}"
    return d


def main():
    vpath = sys.argv[1] if len(sys.argv) > 1 else A("assets", "voiceover.wav")
    wjson = sys.argv[2] if len(sys.argv) > 2 else A("vo_words.json")
    if os.path.abspath(vpath) != A("assets", "voiceover.wav"): B.write_wav(A("assets", "voiceover.wav"), B.read_audio(vpath))
    W = B.align(B.SCRIPT["segments"], wjson, 0.0, A("assets", "voiceover.wav"))
    by = {}
    for w in W: by.setdefault(w["seg"], []).append(w)
    t = lambda ref: round(B.word_time(by, ref), 3)
    voice = B.read_audio(A("assets", "voiceover.wav")); vo_dur = len(voice) / SR
    last = W[-1]["e"]; total = round(last + 2.2, 2)

    # ---------------------------------------------------------------- shot boundaries (on the words)
    S = {
        "hook": (0.0, t("s1:فقط") - 0.06), "pick": (t("s1:فقط") - 0.06, t("s2:من") - 0.06),
        "torch": (t("s2:من") - 0.06, t("s2:سبک") - 0.08), "brand": (t("s2:سبک") - 0.08, t("s3:یک:") - 0.22),
        "map": (t("s3:یک:") - 0.22, t("s8:کلمه‌ی") - 0.08), "word": (t("s8:کلمه‌ی") - 0.08, t("s8:تنظیمات") - 0.12),
        "folder": (t("s8:تنظیمات") - 0.12, t("s9:حالا") - 0.12), "end": (t("s9:حالا") - 0.12, total),
    }
    S = {k: (round(a, 3), round(b, 3)) for k, (a, b) in S.items()}
    stops = [t("s3:یک:"), t("s4:دو:"), t("s5:سه:"), t("s6:چهار:"), t("s7:و")]
    K = {"panj": t("s1:پنج"), "faqat": t("s1:فقط"), "mal": t("s1:مال"), "count": t("s2:۵۰۰"), "proj": t("s2:پروژه"),
         "kardam": t("s2:کردم؛"), "salighe": t("s2:سلیقه."), "khaam": t("s7:خام"), "edited": t("s7:ادیت‌شده؛"),
         "befroosh": t("s7:کار"), "sabk": t("s8:«سبک»"), "befrestam": t("s8:برات"), "endType2": t("s9:بگو")}
    fl = [S["pick"][0] - 0.02, S["brand"][0] + 0.02, S["word"][0] - 0.02, S["end"][0] - 0.06]   # negative flashes

    # ---------------------------------------------------------------- the hook: cards on a pedestal
    span = lambda k: (S[k][0], S[k][1] - S[k][0])
    h0, hd = span("hook")
    styles4 = [("cinematic.mp4", "سینمایی"), ("hype.mp4", "پرانرژی"), ("kinetic.mp4", "تایپوگرافی"), ("retro.mp4", "رترو")]
    fan = [(-250, -22), (-135, -11), (135, 11), (250, 22)]
    cards = ""
    for i, ((src, name), (dx, rot)) in enumerate(zip(styles4, fan)):
        cards += (f'<div class="pcard side" data-dx="{dx}" data-rot="{rot}" style="z-index:{1 + (i in (1, 2))}"><div class="ph">{vid(src, h0, hd)}</div>'
                  f'<div class="pr"><b>{esc(name)}</b><i>★★★★★</i></div><div class="pb">ادیت {["۱", "۲", "۳", "۴"][i]}</div></div>')
    cards += (f'<div class="pcard front" style="z-index:5"><div class="ph">{vid("raw.mp4", h0, hd)}</div>'
              '<div class="pr"><b>کلیپ خام</b><i>۰۰:۱۲</i></div><div class="pb">۱ کلیپ خام</div></div>')
    receipt = ("<b>EDIT STYLES</b>" + "".join(f"<p><span>{a}</span><span>1</span></p>" for a in ("01 CINEMATIC", "02 HYPE", "03 KINETIC", "04 RETRO", "05 BEFORE/AFTER"))
               + "<hr><p><span>RAW CLIPS</span><span>1</span></p><p><span>EDITS</span><span>5</span></p><hr><p class='tot'><span>TOTAL</span><span>5</span></p>")
    hook = (f'<div class="L" id="L-hook" data-s="{S["hook"][0]}" data-e="{S["hook"][1]}"><div class="camA">'
            f'<svg class="star" viewBox="0 0 200 200"><polygon points="{STAR(16, 96, 58)}"/></svg>'
            '<div class="ped"><i class="top"></i><img src="assets/img/concrete.png" alt=""></div>'
            f'<div class="rcpt">{receipt}</div><div class="fan">{cards}</div></div>'
            '<div class="head h-hook">' + words([("یه", t("s1:یه") + 0.06, 0), ("کلیپ", t("s1:کلیپ"), 0), ("خـام،", t("s1:خام،"), 0)])
            + "<br>" + words([("پنج", K["panj"], 0), ("جــور", t("s1:جور"), 0), ("ادیت", t("s1:ادیت؛"), 0)]) + "</div>"
            '<div class="torchfly"><svg viewBox="0 0 300 90" width="360" height="108"><use href="#torch"/></svg></div></div>')

    # ---------------------------------------------------------------- pick: three tall cards, the cursor picks one
    p0, pd = span("pick")
    tall = "".join(f'<div class="tall t{i}"{" data-pick=1" if i == 1 else ""}>{vid(src, p0, pd)}<i class="dsat"></i>'
                   + ('<span class="pill">مال تو؟</span>' if i == 1 else "") + "</div>"
                   for i, src in enumerate(("cinematic.mp4", "retro.mp4", "hype.mp4")))
    pick = (f'<div class="L" id="L-pick" data-s="{S["pick"][0]}" data-e="{S["pick"][1]}"><div class="camF">'
            '<div class="head h-pick">' + words([("فقط", K["faqat"], 0), ("یکیـش", t("s1:یکیش"), 1), ("مال", K["mal"], 0), ("پیج", t("s1:پیج"), 0), ("توئه", t("s1:توئه."), 0)])
            + f"</div>{tall}</div></div>")

    # ---------------------------------------------------------------- torch: the red cone reveals earlier reels
    t0_, td = span("torch")
    th = sorted(f for f in os.listdir(A("assets", "video", "thumbs")) if f.endswith(".jpg"))
    pos = [(700, 520, -8), (890, 610, 6), (690, 1290, 5), (880, 1250, -6)]
    thumbs = "".join(f'<img class="th" src="assets/video/thumbs/{f}" alt="" style="left:{x}px;top:{y}px;transform:rotate({r}deg)">' for f, (x, y, r) in zip(th, pos))
    torch = (f'<div class="L" id="L-torch" data-s="{S["torch"][0]}" data-e="{S["torch"][1]}">'
             '<i class="cone"></i><div class="lit">' + thumbs
             + '<div class="ct"><span class="c1">بیش از</span><span class="c2"><span class="num">۰</span>+</span>'
             f'<span class="c3" data-t="{K["proj"]:.3f}">پروژه‌ی ادیت</span></div></div>'
             '<div class="torch"><svg viewBox="0 0 300 90" width="360" height="108"><use href="#torch"/></svg></div></div>')

    # ---------------------------------------------------------------- brand: text only
    brand = (f'<div class="L" id="L-brand" data-s="{S["brand"][0]}" data-e="{S["brand"][1]}"><div class="tx tx-brand">'
             '<div class="l1">' + words([("سبک", t("s2:سبک"), 0), ("ادیت", t("s2:ادیت#2"), 0), ("رو", t("s2:رو"), 0)]) + "</div>"
             '<div class="l2">' + words([("بـرنـد", t("s2:برند"), 1), ("تعیین", t("s2:تعیین"), 0), ("می‌کنه", t("s2:می‌کنه،"), 0)]) + "</div>"
             '<div class="l3">' + words([("نه", t("s2:نه"), 0), ("سلیـقه", K["salighe"], 0)]) + '<svg class="strike" viewBox="0 0 300 60" width="300" height="60"><path d="M6 38 C60 20 110 44 160 28 S250 18 294 30"/></svg></div>'
             "</div></div>")

    # ---------------------------------------------------------------- map: the camera flies from tile to tile
    rnd = random.Random(8)
    FR = [(0, 0), (-160, 1920), (140, 3840), (-120, 5760), (100, 7680)]
    TILE = (630, 330, 370)
    icons = ["film", "bolt", "type", "tape", "split"]
    names = ["سینمایی", "پرانرژی", "تایپوگرافی", "رترو", "قبل و بعد"]
    nums = ["۱", "۲", "۳", "۴", "۵"]
    chips = [[("نوار سیاه", t("s3:نوار")), ("رنگ گرم و سرد", t("s3:رنگ")), ("اسلوموشن", t("s3:اسلوموشن."))],
             [("کات روی هر بیت", t("s4:کات")), ("زوم روی ضرب", t("s4:زوم"))],
             [("کلمه‌به‌کلمه", t("s5:کلمه")), ("هم‌زمان با صدا", t("s5:گفته"))],
             [("گرین", t("s6:گرین،")), ("لرزش رنگ", t("s6:لرزش")), ("تاریخ گوشه‌ی تصویر", t("s6:تاریخ"))]]
    aud = [("s3", "برند لوکس", "s3:برند"), ("s4", "ورزش و رستوران", "s4:ورزش"), ("s5", "آموزش و پادکست", "s5:آموزش"), ("s6", "کافه و مد", "s6:کافه")]
    srcs = ["cinematic.mp4", "hype.mp4", "kinetic.mp4", "retro.mp4"]
    m0, m1 = S["map"]
    world, lines = "", ""
    for k in range(5):
        ox, oy = FR[k]; a = stops[k]; b = stops[k + 1] if k < 4 else m1
        tx, ty, ts = TILE
        world += (f'<div class="tile" data-k="{k}" style="left:{ox + tx}px;top:{oy + ty}px;width:{ts}px;height:{ts}px">'
                  f'<svg viewBox="0 0 100 100">{ICON[icons[k]]}</svg></div>'
                  f'<svg class="burst" data-k="{k}" viewBox="0 0 200 200" style="left:{ox + tx - 70}px;top:{oy + ty - 70}px"><polygon points="{STAR(14, 96, 52)}"/></svg>'
                  f'<div class="hd" data-k="{k}" style="left:{ox}px;top:{oy + 150}px"><span class="w r" data-t="{a:.3f}">{nums[k]}</span> '
                  f'<span class="w" data-t="{(t("s3:سینمایی.") if k == 0 else t("s4:پرانرژی.") if k == 1 else t("s5:تایپوگرافی.") if k == 2 else t("s6:رترو.") if k == 3 else t("s7:قبل")):.3f}">{esc(names[k])}</span></div>')
        if k < 4:
            sx = ox + tx + ts / 2; sy = oy + ty + ts - 10; ex = FR[k + 1][0] + tx + ts / 2; ey = FR[k + 1][1] + ty + 10
            lines += f'<path class="ln" data-k="{k}" d="{wiggle(rnd, sx, sy, ex, ey)}"/>'
            seg, aw, aword = aud[k]
            nm = t(["s3:سینمایی.", "s4:پرانرژی.", "s5:تایپوگرافی.", "s6:رترو."][k])
            world += (f'<div class="tall big" data-k="{k}" data-t="{nm - 0.12:.3f}" style="left:{ox + 90}px;top:{oy + 430}px">{vid(srcs[k], a - 0.3, b - a + 0.3)}'
                      + (''.join(f'<b class="kt" data-t="{t(r):.3f}">{w}</b>' for w, r in (("هر", "s5:هر"), ("کلمه", "s5:کلمه"), ("همون", "s5:همون"), ("لحظه", "s5:لحظه‌ای"))) if k == 2 else "")
                      + (f'<span class="vhs v1" data-t="{t("s6:تاریخ"):.3f}">▶ PLAY</span><span class="vhs v2" data-t="{t("s6:تاریخ"):.3f}">NOV 29 2026</span>' if k == 3 else "")
                      + f'<span class="pill">{esc(names[k])}</span></div>')
            for j, (ctext, ct) in enumerate(chips[k]):
                cy = oy + 760 + j * 150
                world += (f'<svg class="dots" data-t="{ct:.3f}" style="left:{ox + 520}px;top:{oy + 640}px" width="100" height="{cy - oy - 600}" viewBox="0 0 100 {cy - oy - 600}">'
                          f'<path d="M4 4 C60 10 30 {cy - oy - 640} 96 {cy - oy - 640 + 55}"/></svg>'
                          f'<div class="chip" data-t="{ct:.3f}" style="left:{ox + 600}px;top:{cy}px"><i></i>{esc(ctext)}</div>')
            world += (f'<div class="aud" style="left:{ox}px;top:{oy + 1330}px">' + words([("برای", t(f"{seg}:برای"), 0)])
                      + f' <span class="w r" data-t="{t(aword):.3f}">{esc(aw)}</span></div>')
        else:
            world += (f'<div class="rc small" style="left:{ox + 80}px;top:{oy + 760}px" data-t="{K["khaam"] - 0.05:.3f}">{vid("raw.mp4", a - 0.3, m1 - a + 0.3)}'
                      f'<div class="lb"><small>قبل</small><b>خام</b></div></div>'
                      f'<div class="rc large" style="left:{ox + 440}px;top:{oy + 680}px" data-t="{K["edited"] - 0.05:.3f}">{vid("edited.mp4", a - 0.3, m1 - a + 0.3)}'
                      f'<div class="lb"><small>بعد</small><b>ادیت‌شده</b></div><span class="ok" data-t="{K["edited"] + 0.25:.3f}"><svg viewBox="0 0 64 64"><path d="M15 33 L27 45 L49 20"/></svg></span></div>'
                      f'<div class="aud a5" style="left:{ox}px;top:{oy + 1560}px">' + words([("کار", K["befroosh"], 0), ("خودت", t("s7:خودت"), 0), ("رو", t("s7:رو"), 0), ("بفروش", t("s7:بفروشی."), 1)]) + "</div>")
    world = (f'<div class="L" id="L-map" data-s="{m0}" data-e="{m1}"><div class="world">'
             f'<svg class="lines" width="1600" height="9800" viewBox="-300 0 1600 9800" style="left:-300px">{lines}</svg>{world}</div></div>')

    # ---------------------------------------------------------------- the keyword, the folder, the typed ending
    word = (f'<div class="L" id="L-word" data-s="{S["word"][0]}" data-e="{S["word"][1]}"><div class="tx tx-word">'
            '<div class="l1">' + words([("کلمه‌ی", t("s8:کلمه‌ی"), 0)]) + "</div>"
            f'<div class="l2"><span class="w r big" data-t="{K["sabk"]:.3f}">«سبک»</span></div>'
            '<div class="l3">' + words([("رو", t("s8:رو"), 0), ("کامنـت", t("s8:کامنت"), 0), ("کن", t("s8:کن"), 0)]) + "</div></div></div>")
    folder = (f'<div class="L" id="L-folder" data-s="{S["folder"][0]}" data-e="{S["folder"][1]}"><div class="fold">'
              '<i class="paper p1"></i><i class="paper p2"></i><div class="body"><i class="clip"></i><i class="binder"></i>'
              '<b class="f1">تنظیمات</b><b class="f2">هر ۵ سبک</b></div>'
              f'<div class="stamp" data-t="{K["befrestam"]:.3f}">توی دایرکت</div></div></div>')
    e0 = S["end"][0]
    end = (f'<div class="L" id="L-end" data-s="{e0}" data-e="{total}"><div class="tx tx-end">'
           f'<div class="b1"><div class="ty l1" data-t="{t("s9:حالا"):.3f}" data-d="{t("s9:و") - t("s9:حالا"):.3f}">حالا برگرد اول</div>'
           f'<div class="ty l2" data-t="{K["endType2"]:.3f}" data-d="{last - K["endType2"] + 0.05:.3f}">بگو کدومش مال پیج توئه؟</div></div>'
           f'<div class="b2" data-t="{last + 0.28:.3f}"><div class="l1">سبک ادیت پیجت با</div><div class="wm">@SHAHCUTT</div>'
           '<div class="l3">تدوین ریلز · موشن گرافیک</div></div></div></div>')

    T = {"total": total, "S": S, "stops": stops, "fr": FR, "k": K, "fl": fl, "last": last}
    tpl = open(A("src", "styles.html"), encoding="utf-8").read()
    html = (tpl.replace("__TOTAL__", f"{total:.3f}").replace("__VO_DUR__", f"{min(vo_dur, total):.3f}")
            .replace("<!--__LAYERS__-->", "\n      ".join([hook, pick, torch, brand, world, word, folder, end]))
            .replace("/*__TIMING__*/null", json.dumps(T, ensure_ascii=False)).replace("__CURSOR__", CURSOR))
    open(A("index.html"), "w", encoding="utf-8").write(html)
    make_audio(total, S, stops, K, fl, last, voice)
    json.dump(dict(T, words=W), open(A("timing.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"total={total:.2f}s voice={vo_dur:.2f}s")
    for k, (a, b) in S.items(): print(f"  {a:6.2f}-{b:6.2f} {k}")
    print("  stops", stops, "flashes", fl)


# ---------------------------------------------------------------- sound: a 132 BPM percussive bed (as in the reference) and paper-and-click sound design
def clap(d=0.18):
    x = B.xs(d); n = B.rng.uniform(-1, 1, len(x)); env = np.exp(-x * 28) + 0.6 * np.exp(-((x - 0.012) * 300) ** 2)
    return n * env * 0.8


def shutter():
    x = B.xs(0.12); n = B.rng.uniform(-1, 1, len(x))
    return n * (np.exp(-x * 80) + 0.8 * np.exp(-((x - 0.06) * 120) ** 2)) * 0.9


def drop(d=0.5):
    x = B.xs(d); return np.sin(2 * np.pi * (90 * np.exp(-x * 5) + 35) * x) * np.exp(-x * 5)


def printer(d=0.8):
    x = B.xs(d); return np.sign(np.sin(2 * np.pi * 37 * x)) * B.rng.uniform(-1, 1, len(x)) * 0.25 * np.minimum(1, x / 0.02) * np.minimum(1, (d - x) / 0.05)


def make_audio(total, S, stops, K, fl, last, voice):
    n = int(total * SR); mus, sfx = np.zeros(n), np.zeros(n)
    def add(buf, sig, t, g=1.0):
        s = int(t * SR); e = min(n, s + len(sig))
        if e > s >= 0: buf[s:e] += g * sig[: e - s]
    bpm = 132; b = 60 / bpm
    bass = [55.0, 55.0, 65.41, 49.0]                                       # A A C G (one per bar)
    chords = [[220.0, 261.63, 329.63], [220.0, 261.63, 329.63], [261.63, 329.63, 392.0], [196.0, 246.94, 293.66]]
    t0 = 0.0; k = 0
    while t0 < total - 0.5:
        for j in range(4):
            tb = t0 + j * b
            add(mus, B.kick(), tb, 0.32 if j in (0, 2) else 0.0)
            if j in (1, 3): add(mus, clap(), tb, 0.16)
            for h in range(4): add(mus, B.hat(), tb + h * b / 4, 0.05 if h % 2 else 0.08)
            add(mus, B.pluck(bass[k % 4] * 2, 0.22, 0.25), tb + b / 2, 0.16)
        for j, f in enumerate([0, 2, 1, 2]): add(mus, B.pluck(chords[k % 4][f] * 2, 0.3, 0.5), t0 + j * b + b * 0.75, 0.05)
        add(mus, np.sin(2 * np.pi * bass[k % 4] * B.xs(4 * b)) * np.minimum(1, B.xs(4 * b) / 0.02) * np.exp(-B.xs(4 * b) * 0.6), t0, 0.2)
        t0 += 4 * b; k += 1
    fo = int(1.5 * SR); mus[-fo:] *= np.linspace(1, 0, fo)
    for f in fl: add(mus, np.zeros(1), f)
    # sound design
    add(sfx, printer(0.9), 0.1, 0.5); add(sfx, B.whoosh(0.35, 6, 20), K["panj"] - 0.15, 0.4); add(sfx, B.impact(), K["panj"], 0.35)
    add(sfx, B.whoosh(0.4, 5, 18), S["hook"][1] - 0.55, 0.3)                                   # the torch tumbling across
    for f in fl: add(sfx, shutter(), f, 0.5); add(sfx, drop(), f, 0.35)
    add(sfx, B.whoosh(0.3, 6, 22), S["pick"][0] + 0.05, 0.35)
    add(sfx, B.click(2600), K["mal"], 0.55); add(sfx, B.pop(820), K["mal"] + 0.05, 0.35)
    add(sfx, B.whoosh(0.35, 5, 18), S["torch"][0], 0.35); add(sfx, B.click(1800), S["torch"][0] + 0.42, 0.6)   # the torch clicks on
    for i in range(12): add(sfx, B.tick(1500 + 50 * i), K["count"] + i * 0.06, 0.18)
    add(sfx, B.whoosh(0.3, 6, 22), S["map"][0] + 0.02, 0.4)
    for i, s in enumerate(stops):
        if i: add(sfx, B.whoosh(0.32, 7, 26), s - 0.32, 0.45)
        add(sfx, B.impact(), s + 0.08, 0.3); add(sfx, B.pop(700), s + 0.12, 0.3)
    add(sfx, B.whoosh(0.3, 6, 22), S["word"][0], 0.3)
    add(sfx, B.whoosh(0.45, 4, 14), S["folder"][0], 0.45); add(sfx, B.impact(), K["befrestam"] + 0.02, 0.3)
    r = np.random.default_rng(5)
    for a, d in ((S["end"][0] + 0.1, 0.75), (K["endType2"], last - K["endType2"])):
        tt = a
        while tt < a + d: add(sfx, B.click(r.uniform(2400, 3400)), tt, 0.12); tt += r.uniform(0.07, 0.1)
    add(sfx, B.impact(), last + 0.3, 0.3); add(sfx, B.chime(1318.5, 1.2), last + 0.35, 0.15)
    mus *= 0.30 / max(1e-6, np.abs(mus).max())
    v = np.pad(voice[:n], (0, max(0, n - len(voice)))); hop = int(0.01 * SR); kk = n // hop
    e = np.sqrt((v[: kk * hop].reshape(kk, hop) ** 2).mean(1)); on = np.convolve((e > e.max() * 10 ** (-30 / 20)).astype(float), np.ones(35) / 35, "same")
    mus[: kk * hop] *= np.repeat(1 - 0.5 * np.clip(on * 1.5, 0, 1), hop)
    sfx *= 10 ** (-15 / 20) / max(1e-6, np.abs(sfx).max())
    B.write_wav(A("assets", "music.wav"), mus); B.write_wav(A("assets", "sfx.wav"), sfx)


if __name__ == "__main__":
    main()
