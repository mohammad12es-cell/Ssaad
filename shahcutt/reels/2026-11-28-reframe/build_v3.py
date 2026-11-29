#!/usr/bin/env python3
"""2026-11-28 reel, v3: the same voice and script in the look of Shahin's second reference, a dark-gold
"raw to reel-ready" before/after frame.

  title «از افقی تا آماده‌ی ریلز» (gold Nastaliq), قبل/بعد pills joined by a gold line,
  the BEFORE card (the raw 16:9 footage, letterboxed, ungraded) behind the AFTER card (gold glow) that plays the
  edited reel: the reframed, graded footage with glass captions, and black-and-white editorial B-roll cut on the words,
  and the comment card under both for the whole reel.

usage: python3 build_v3.py [VOICE.wav] [WHISPER.json]   -> index.html, assets/music.wav, assets/sfx.wav, timing.json
Plates: python3 tools/prep_v3.py (from the three.js plates in assets/img).
"""
import json, os, random, sys
import numpy as np
import build as B

A = B.A; esc = B.esc; SR = B.SR
FA = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


def kw(text, cls, at=None, tag="div"):
    """a line of kinetic type; [x] marks the gold word; rises in out of a blur at `at`"""
    d = f' data-in="{at:.3f}"' if at is not None else ""
    return f'<{tag} class="{cls}"{d}>{B.rich(text)}</{tag}>'


def cap(sc, small, big, latin=False):
    """the reference's glass caption: a small sans line, then a big Nastaliq line; each word appears as it is spoken"""
    def ws(items):
        return " ".join(f'<span class="cw{" g" if g else ""}" data-t="{t:.3f}">{esc(w)}</span>' for w, t, g in items)
    return (f'<div class="gcap" data-sc="{sc}"><div class="sm">{ws(small)}</div>'
            f'<div class="bgl{" lat" if latin else ""}"{" dir=ltr" if latin else ""}>{ws(big)}</div></div>')


def callout(text, at, latin=False):
    return (f'<div class="call" data-at="{at:.3f}"><svg class="lead" width="600" height="1066" viewBox="0 0 600 1066">'
            '<path d="M322 128 H 522 V 698" /><circle cx="522" cy="698" r="6" /></svg>'
            f'<div class="lab{" lat" if latin else ""}"{" dir=ltr" if latin else ""} style="width:282px;text-align:center">{esc(text)}</div></div>')


def vid(src, start, dur, ms=0.0, extra=""):
    global VN; VN += 1
    return (f'<video id="v{VN}" class="clip" muted playsinline src="assets/video/{src}" data-start="{start:.3f}" data-duration="{dur:.3f}" '
            f'data-media-start="{ms:.3f}" data-track-index="3"{extra}></video>')


VN = 0


HAND = '<svg class="hand" width="54" height="70" viewBox="0 0 60 78"><path d="M3 3 L3 62 L18 48 L29 74 L40 69 L29 44 L49 44 Z" /></svg>'
ICON = '<svg width="40" height="52" viewBox="0 0 92 120"><rect x="22" y="8" width="48" height="104" rx="9" /><path d="M6 30 V8 H22 M86 30 V8 H70 M6 90 V112 H22 M86 90 V112 H70" /></svg>'


def main():
    vpath = sys.argv[1] if len(sys.argv) > 1 else A("assets", "voiceover.wav")
    wjson = sys.argv[2] if len(sys.argv) > 2 else A("vo_words.json")
    if os.path.abspath(vpath) != A("assets", "voiceover.wav"): B.write_wav(A("assets", "voiceover.wav"), B.read_audio(vpath))
    words = B.align(B.SCRIPT["segments"], wjson, 0.0, A("assets", "voiceover.wav"))
    lines, beats, last = B.timing(words)
    by = {}
    for w in words: by.setdefault(w["seg"], []).append(w)
    t = lambda ref: round(B.word_time(by, ref), 3)
    voice = B.read_audio(A("assets", "voiceover.wav")); vo_dur = len(voice) / SR
    total = round(last + 2.7, 2)
    end_at = round(words[-1]["e"] + 0.55, 3)
    ui = {b["at"].split(":")[0]: b for b in beats if b["kind"] == "ui" and b["view"] in ("menu", "dialog")}
    # the AFTER card's shots, cut on the spoken words, in the reference's grammar:
    # footage with glass captions, a paper collage, a turn to vertical, B&W plates with kinetic type, the app card on white,
    # white type slides, a TV with a white bar, embers, a grey dissolve, and the footage again to close
    cut = [("foot1", 0.0, ""), ("collage", t("s2:پریمیر") - 0.05, "cut"), ("rotate", t("s2:خودش") - 0.05, "cut"),
           ("foot2", t("s2:سوژه") - 0.05, "whipL"), ("proof", t("s3:من") - 0.05, "whipL"), ("time", t("s3:این") - 0.05, "whipL"),
           ("step1", t("s4:یک:") - 0.05, "whipU"), ("step2", t("s5:دو:") - 0.05, "whipU"), ("step3", t("s6:سه:") - 0.05, "whipU"),
           ("fast", t("s7:اگه") - 0.05, "whipL"), ("typo1", t("s8:پریمیر") - 0.05, "zoomText"), ("typo2", t("s8:و") - 0.05, "cut"),
           ("comment", t("s9:کلمه‌ی") - 0.05, "whipU"), ("embers", t("s9:تا") - 0.05, "cut"), ("path", t("s9:با") - 0.05, "grey"),
           ("foot3", t("s10:دیگه") - 0.05, "whipL"), ("foot4", end_at, "")]
    K = {"dokme": t("s2:دکمه"), "press": t("s2:داره"), "morph": t("s2:عمودیش"), "hold": t("s2:نگه"), "count": t("s3:۵۰۰"),
         "click3": t("s3:سه"), "kli": t("s3:کلی"), "faster": t("s7:فستر"), "amudi": t("s8:عمودی"), "dast": t("s8:دست"),
         "kamentBar": t("s9:رو"), "tools": t("s9:۷"), "word": t("s9:«پریمیر»"), "masir": t("s9:مسیر"), "dasti": t("s10:دستی")}
    scenes = []
    for i, (name, st, tr) in enumerate(cut):
        en = cut[i + 1][1] if i + 1 < len(cut) else total
        scenes.append({"name": name, "start": round(st, 3), "end": round(en, 3), "tr": tr})
    S = {s["name"]: s for s in scenes}; IX = {s["name"]: i for i, s in enumerate(scenes)}
    for k, seg in (("step1", "s4"), ("step2", "s5"), ("step3", "s6")): S[k]["acts"] = ui[seg]["acts"]
    sp = lambda k, d=0.15: S[k]["start"] + d
    span = lambda k: (S[k]["start"], S[k]["end"] - S[k]["start"])
    W = lambda k, ref, g=0: (ref.split(":", 1)[1].strip("«».،؛:"), t(ref), g)
    TAG = '<span class="tagp" dir="ltr">@shahcutt</span>'; TAGD = TAG.replace("tagp", "tagp dk")
    under, over = {}, {}
    def media(k, src, ms=0.0, push=True):                     # an untimed wrapper under the scene clip holds its timed video
        under[k] = f'<div class="vw{" media" if push else ""}" data-vw="{IX[k]}" data-sc="{IX[k]}">' + vid(src, *span(k), ms) + "</div>"
        return ""

    rnd = random.Random(5)
    embers = "".join(
        f'<i class="em" data-sc="{IX["embers"]}" data-x="{rnd.uniform(20, 580):.0f}" data-y="{rnd.uniform(620, 1100):.0f}" data-dx="{rnd.uniform(-60, 60):.0f}" '
        f'data-r="{rnd.uniform(380, 820):.0f}" data-d="{rnd.uniform(1.6, 3.0):.2f}" data-o="{rnd.uniform(0, 1.6):.2f}" '
        f'style="width:{(z := rnd.uniform(3, 9)):.1f}px;height:{z:.1f}px;background:{rnd.choice(["#ffb347", "#ff8a3d", "#ffd27a", "#ff6a2a"])}"></i>'
        for _ in range(54))
    f1, f2, f3, f4 = span("foot1"), span("foot2"), span("foot3"), span("foot4")
    inner = {
        "foot1": media("foot1", "dancer_after.mp4", f1[0], False)
                 + cap(IX["foot1"], [W(0, "s1:ویدیوی"), W(0, "s1:افقی"), W(0, "s1:رو"), W(0, "s1:برای"), W(0, "s1:ریلز")],
                       [W(0, "s1:دستی", 1), W(0, "s1:کراپ"), W(0, "s1:نکن.")])
                 + callout("Auto Reframe", t("s1:کراپ"), latin=True),
        "collage": ('<img class="tex" src="assets/img/paper.png" alt="">' + TAGD
                    + '<div class="col-t">' + f'<span class="kw k1" data-in="{t("s2:پریمیر") - 0.02:.3f}">پریمیر یه</span>'
                    + f'<span class="kw k2" data-in="{K["dokme"] - 0.02:.3f}">دکمه داره</span></div>'
                    '<div class="torn"><img src="assets/video/screen_bw.jpg" alt=""></div>'
                    f'<i class="rrip"></i><div class="rbtn">{ICON}<span>Auto Reframe</span></div>' + HAND + '<i class="dot"></i>'),
        "rotate": ('<i class="night"></i>' + TAG + '<div class="rot-t">'
                   + f'<span class="kw r1" data-in="{t("s2:خودش") - 0.02:.3f}">خودش</span>'
                   + f'<span class="kw r2" data-in="{K["morph"] - 0.02:.3f}"><em>عمودیش</em> می‌کنه</span></div>'
                   '<div class="f169"><img src="assets/video/dancer_bw.jpg" alt=""></div>'),
        "foot2": media("foot2", "dancer_after.mp4", f2[0], False) + f'<div class="brk" data-sc="{IX["foot2"]}"><i class="c1"></i><i class="c2"></i><i class="c3"></i><i class="c4"></i></div>'
                 + cap(IX["foot2"], [W(0, "s2:سوژه"), W(0, "s2:رو")], [W(0, "s2:وسط", 1), W(0, "s2:کادر"), W(0, "s2:نگه"), W(0, "s2:می‌داره.")])
                 + callout("ترکینگ خودکار", K["hold"]),
        "proof": (media("proof", "film.mp4") + '<i class="pr-fade"></i>' + TAGD
                  + '<div class="pr-t">' + f'<span class="kw p1" data-in="{t("s3:بیش") - 0.02:.3f}">بیش از</span>'
                  + f'<div class="pn" data-in="{K["count"] - 0.04:.3f}"><span class="num">۰</span>+</div>'
                  + f'<span class="kw p2" data-in="{t("s3:پروژه") - 0.02:.3f}"><em>پروژه‌ی ادیت</em></span>'
                  + f'<span class="kw p3" data-in="{t("s3:کردم؛") - 0.02:.3f}">توی سه تا استودیو</span></div>'),
        "time": (media("time", "hourglass.mp4") + '<i class="wedge"></i>' + TAGD
                 + '<div class="tm-t">' + f'<span class="kw t1" data-in="{t("s3:این") + 0.05:.3f}">فقط</span>'
                 + f'<span class="kw t2" data-in="{K["click3"] - 0.03:.3f}"><span class="n">۳</span> کلیک</span></div>'
                 + f'<div class="tm-b" data-in="{K["kli"] - 0.02:.3f}">کلی <em>وقتت</em> رو نجات می‌ده</div>'),
        "fast": media("fast", "dancer_fast.mp4", 0.0, False)
                + cap(IX["fast"], [W(0, "s7:اگه"), W(0, "s7:سوژه‌ت")], [W(0, "s7:تند", 1), W(0, "s7:حرکت"), ("می‌کنه؟", t("s7:می‌کنه،"), 0)])
                + callout("Faster Motion", K["faster"] - 0.05, latin=True),
        "typo1": ('<i class="white"></i>' + TAGD + '<svg class="o916" viewBox="0 0 220 391" width="220" height="391"><rect x="3" y="3" width="214" height="385" rx="22" /></svg>'
                  + '<div class="ty ty1"><span class="kw">سکانس</span><span class="kw big"><span class="g">عمودی</span></span>'
                  + f'<span class="kw" data-in="{t("s8:جدید") - 0.02:.3f}">جدید</span></div>'),
        "typo2": ('<i class="white"></i>' + TAGD + f'<div class="ty ty2a" data-in="{sp("typo2", 0.05):.3f}">سکانس اصلی · ۱۶:۹</div>'
                  '<div class="old"><img src="assets/video/dancer_bw.jpg" alt=""><span class="r">۱۶:۹</span></div>'
                  + f'<div class="ty ty2b" data-in="{t("s8:اصلیت") - 0.02:.3f}">سکانس اصلیت</div>'
                  + f'<div class="ty ty2c" data-in="{K["dast"] - 0.02:.3f}">دست نمی‌خوره</div>'
                  '<div class="ok"><svg viewBox="0 0 64 64" width="40" height="40"><path d="M15 33 L27 45 L49 20" /></svg></div>'),
        "comment": (media("comment", "tv.mp4") + '<i class="shade2"></i>' + TAG
                    + '<div class="cm-t">' + f'<span class="kw c1" data-in="{t("s9:کلمه‌ی") - 0.02:.3f}">کلمه‌ی</span>'
                    + f'<span class="kw c2" data-in="{K["word"] - 0.02:.3f}"><span class="g">«پریمیر»</span></span></div>'
                    '<div class="wbar"><span style="display:inline-block">رو کامنت کن</span></div>'),
        "embers": ('<i class="night"></i><div class="embers">' + embers + "</div>" + TAG
                   + '<div class="emb-t">' + f'<span class="kw e1" data-in="{t("s9:لیست") - 0.02:.3f}">لیست</span>'
                   + f'<span class="kw e2" data-in="{K["tools"] - 0.03:.3f}">۷ ابزار</span>'
                   + f'<span class="kw e3" data-in="{t("s9:خودکار") - 0.02:.3f}">خودکار پریمیر</span></div>'),
        "path": (media("path", "editor.mp4") + '<i class="shade2"></i>' + TAG
                 + '<div class="ps-t">' + f'<span class="kw q1" data-in="{t("s9:با") - 0.02:.3f}">با</span>'
                 + f'<span class="kw q2" data-in="{K["masir"] - 0.03:.3f}">مسیر دقیق</span>'
                 + f'<span class="kw q3" data-in="{t("s9:برات") - 0.02:.3f}">برات می‌فرستم</span></div><i class="gry"></i>'),
        "foot3": media("foot3", "dancer_after.mp4", f3[0], False)
                 + cap(IX["foot3"], [W(0, "s10:دیگه")], [W(0, "s10:دستی", 1), W(0, "s10:کراپ"), W(0, "s10:نکن.")]),
        "foot4": media("foot4", "dancer_after.mp4", f4[0], False)
                 + cap(IX["foot4"], [("تدوین ریلز", end_at - 0.05, 0), ("·", end_at + 0.02, 0), ("موشن گرافیک", end_at + 0.1, 0)],
                       [("@shahcutt", end_at + 0.25, 1)], latin=True),
    }
    over["rotate"] = f'<div class="f916" data-vw="{IX["rotate"]}">' + vid("dancer_after.mp4", *span("rotate"), S["rotate"]["start"]) + "</div>"
    steps = {"step1": ("۱", "راست‌کلیک روی [سکانس]", "Project › Auto Reframe Sequence…", "s4"),
             "step2": ("۲", "نسبت تصویر: [۹:۱۶ عمودی]", "Target Aspect Ratio › Vertical 9:16", "s5"),
             "step3": ("۳", "دیفالت، بعد [کریت]", "Motion Tracking › Default › Create", "s6")}
    for k, (n, h, path, seg) in steps.items():
        b = ui[seg]
        inner[k] = ('<i class="white"></i>' + TAGD + f'<div class="bign">{n}</div>'
                    f'<div class="stp"><span class="spill">مرحله {n}</span>' + kw(h, "kw sh", sp(k, 0.1)) + "</div>"
                    f'<div class="uiw"><div class="ui v-{b["view"]}">{B.ui_html(b)}</div></div>'
                    + f'<div class="path" dir="ltr" data-in="{b["acts"][-1]["t"] + 0.1:.3f}">{esc(path)}</div>')
    sh, flt = [], []
    for i, s in enumerate(scenes):
        sh.append(under.get(s["name"], "") + f'<div id="sc{i}" class="clip scene sc-{s["name"]}" data-start="{s["start"]:.3f}" data-duration="{s["end"] - s["start"]:.3f}" '
                  f'data-track-index="2"><div class="si">{inner[s["name"]]}</div></div>' + over.get(s["name"], ""))
        for io in ("i", "o"):
            flt.append(f'<filter id="mb{io}{i}" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur id="gb{io}{i}" stdDeviation="0 0" /></filter>')
    T = {"total": total, "scenes": scenes, "k": K, "end": end_at}
    tpl = open(A("src", "v3.html"), encoding="utf-8").read()
    html = (tpl.replace("__TOTAL__", f"{total:.3f}").replace("__VO_DUR__", f"{min(vo_dur, total):.3f}")
            .replace("<!--__SCENES__-->", "\n          ".join(sh)).replace("<!--__FILTERS__-->", "\n          ".join(flt))
            .replace("/*__TIMING__*/null", json.dumps(T, ensure_ascii=False)))
    open(A("index.html"), "w", encoding="utf-8").write(html)
    make_audio(total, scenes, K, end_at, voice)
    json.dump(dict(T, words=words), open(A("timing.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"total={total:.2f}s voice={vo_dur:.2f}s scenes={len(scenes)} end card at {end_at:.2f}s")
    for s in scenes: print(f"  {s['start']:6.2f}-{s['end']:6.2f} {s['name']} {s['tr']}")


# ---------------------------------------------------------------- sound: a slow, warm bed and soft, expensive-sounding cues
def shimmer(d=1.4):
    x = B.xs(d); env = np.exp(-x * 2.6) * np.minimum(1, x / 0.03)
    return sum(np.sin(2 * np.pi * f * x + 0.3 * np.sin(2 * np.pi * 5 * x)) * g for f, g in ((1760, 1), (2637, 0.6), (3520, 0.35))) * env


def crackle(d, rate=26, seed=4):
    out = np.zeros(int(d * SR)); r = np.random.default_rng(seed)
    for _ in range(int(d * rate)):
        s = int(r.uniform(0, d - 0.01) * SR); n = int(r.uniform(0.002, 0.008) * SR)
        out[s:s + n] += r.uniform(-1, 1, n) * np.exp(-np.arange(n) / SR * 600) * r.uniform(0.3, 1)
    return out


def make_audio(total, scenes, K, end_at, voice):
    n = int(total * SR); mus, sfx = np.zeros(n), np.zeros(n)
    def add(buf, sig, t, g=1.0):
        s = int(t * SR); e = min(n, s + len(sig))
        if e > s >= 0: buf[s:e] += g * sig[: e - s]
    S = {s["name"]: s for s in scenes}
    bpm = 84; b = 60 / bpm
    chords = [[220.0, 261.63, 329.63], [174.61, 220.0, 261.63], [261.63, 329.63, 392.0], [196.0, 246.94, 293.66]]   # Am F C G
    t0 = 0.0; k = 0; drums_from = S["collage"]["start"]
    while t0 < total:
        ch = chords[k % 4]
        add(mus, B.pad([c / 2 for c in ch], 4 * b + 0.8), t0, 0.2)
        x = B.xs(4 * b); add(mus, np.sin(2 * np.pi * ch[0] / 4 * x) * np.minimum(1, x / 0.05) * np.exp(-x * 0.5), t0, 0.22)   # sub
        arp = [0, 2, 1, 2, 0, 2, 1, 2]
        for j in range(8):
            add(mus, B.pluck(ch[arp[j]] * (2 if j in (3, 7) else 1), 0.5, 0.35), t0 + j * b / 2, 0.06)
        if drums_from - 0.1 <= t0 < end_at - 0.2:
            add(mus, B.kick(), t0, 0.24); add(mus, B.kick(), t0 + 2 * b, 0.2)
            for j in range(4): add(mus, B.hat(), t0 + j * b + b / 2, 0.045)
        t0 += 4 * b; k += 1
    fi = int(0.25 * SR); mus[:fi] *= np.linspace(0, 1, fi); fo = int(1.6 * SR); mus[-fo:] *= np.linspace(1, 0, fo)

    add(sfx, B.whoosh(0.5, 4, 16), 0.02, 0.4); add(sfx, B.impact(), 0.3, 0.2)                     # the cards fly in
    r = np.random.default_rng(9)
    for a, b in ((0.5, 1.25), (1.35, 2.25)):                                                       # the title, then the comment card, type on
        tt = a
        while tt < b: add(sfx, B.click(r.uniform(2600, 3600)), tt, 0.12); tt += r.uniform(0.045, 0.075)
    for i in range(6): add(sfx, B.tick(2400 + 90 * i), 0.68 + i * 0.07, 0.08)                          # the gold line draws
    add(sfx, shimmer(), 1.05, 0.16); add(sfx, shimmer(1.0), 2.3, 0.12)
    for s in scenes[1:]:
        if s["tr"] in ("whipL", "whipU"): add(sfx, B.whoosh(0.3, 6, 24), s["start"] - 0.18, 0.42)
        elif s["tr"] == "zoomText": add(sfx, B.whoosh(0.35, 5, 20), s["start"] - 0.2, 0.35); add(sfx, B.impact(), s["start"] + 0.2, 0.22)
        elif s["tr"] == "grey": add(sfx, B.whoosh(0.7, 3, 10), s["start"] - 0.1, 0.28)
        elif s["tr"] == "cut": add(sfx, B.impact(), s["start"], 0.14)
    add(sfx, B.whoosh(0.45, 4, 14), S["rotate"]["start"] - 0.4, 0.35)                                  # the dark circle wipe
    add(sfx, B.click(2400), K["press"], 0.55); add(sfx, B.pop(480), K["press"] + 0.02, 0.4)            # the button
    add(sfx, B.whoosh(0.35, 6, 20), K["morph"] - 0.05, 0.35); add(sfx, B.pop(860), K["morph"] + 0.4, 0.3)
    add(sfx, shimmer(0.9), K["hold"], 0.12)                                                            # the tracking call-out
    for i in range(14): add(sfx, B.tick(1200 + 40 * i), K["count"] + i * 0.06, 0.18)                   # 0 -> 500
    add(sfx, B.impact(), K["click3"] - 0.02, 0.28)
    add(sfx, B.whoosh(0.45, 3, 12), S["time"]["start"] + 0.1, 0.2)                                  # the light wedge
    for name in ("step1", "step2", "step3"):
        for x in S[name]["acts"]:
            add(sfx, B.whoosh(0.3, 6, 22), x["t"] - 0.42, 0.08); add(sfx, B.click(2800 if x["a"] != "rc" else 2300), x["t"], 0.45)
            if x["a"] in ("rc", "open"): add(sfx, B.pop(700), x["t"] + 0.05, 0.2)
            if x["a"] == "pick": add(sfx, B.pop(940), x["t"] + 0.06, 0.22)
            if x["a"] == "btn": add(sfx, B.chime(1568.0, 0.9), x["t"] + 0.06, 0.2)
    for i in range(5): add(sfx, B.whoosh(0.22, 8, 26), S["fast"]["start"] + 0.25 + i * 0.45, 0.12)
    add(sfx, shimmer(1.0), K["faster"], 0.16)
    add(sfx, B.riser(0.6), K["amudi"] - 0.55, 0.22); add(sfx, B.pop(880), K["amudi"], 0.32); add(sfx, B.chime(1318.5, 0.8), K["dast"] + 0.05, 0.16)
    add(sfx, crackle(S["embers"]["end"] - S["embers"]["start"]), S["embers"]["start"], 0.1)            # embers
    add(sfx, B.whoosh(0.3, 8, 26), K["kamentBar"] - 0.15, 0.25)                                       # the white bar
    add(sfx, B.impact(), K["tools"] - 0.02, 0.22)
    add(sfx, B.chime(1568.0, 1.0), K["word"] + 0.05, 0.2); add(sfx, shimmer(1.2), K["word"] + 0.1, 0.16)
    add(sfx, B.impact(), K["dasti"] - 0.02, 0.26)
    add(sfx, shimmer(1.6), end_at + 0.4, 0.2)
    mus *= 0.30 / max(1e-6, np.abs(mus).max())
    v = np.pad(voice[:n], (0, max(0, n - len(voice)))); hop = int(0.01 * SR); kk = n // hop
    e = np.sqrt((v[: kk * hop].reshape(kk, hop) ** 2).mean(1)); on = np.convolve((e > e.max() * 10 ** (-30 / 20)).astype(float), np.ones(35) / 35, "same")
    mus[: kk * hop] *= np.repeat(1 - 0.55 * np.clip(on * 1.5, 0, 1), hop)
    sfx *= 10 ** (-15 / 20) / max(1e-6, np.abs(sfx).max())
    B.write_wav(A("assets", "music.wav"), mus); B.write_wav(A("assets", "sfx.wav"), sfx)


if __name__ == "__main__":
    main()
