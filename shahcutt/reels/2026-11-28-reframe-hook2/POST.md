# 2026-11-28 reel, v2 with a new hook and new sound («این ویدیو افقی بود؛ ولی عمودیش رو من نساختم»)

**Video:** `output/shahcutt-2026-11-28-reframe-hook2.mp4` (39.8 s, 1080×1920). Cover: frame 0 with the hook text moved down 190 px (`.hk` top 150 → 340 px), so the text and the 16:9 card sit inside the 4:5 and 3:4 grid crops: `output/shahcutt-2026-11-28-reframe-hook2-cover.png`. The video itself is unchanged.
- Same as v2 (`../2026-11-28-reframe`, the light ice-blue look): same scenes, motion and voice from the second sentence on. Shahin asked to keep the motion style and change only the hook, the music and the sound effects.
- **New hook (P1 result first plus curiosity):** «این ویدیو افقی بود؛ ولی عمودیش رو من نساختم.»
  - On screen: «این ویدیو [افقی] بود؛» / «عمودیش» in ice-blue 3D / «رو من نساختم!».
  - It answers itself in the next line: «پریمیر یه دکمه داره…».
- **Voice:** the new line is Gemini 3.8 Flash TTS, Charon, take 1 of 3 (`tools/gen_line.py`).
  - Cleaned, then ×1.06, the same as the rest.
  - Loudness matched, then spliced in front of the old voice from the second sentence on (`assets/vo/final.wav`).
  - Word times: the new line from Whisper; the rest are the old verified times shifted by +0.14 s.
- **New music:** electro-funk, 112 BPM.
  - Four-on-the-floor kick, claps on 2 and 4, open hats on the off-beats.
  - Syncopated slap bass and jazzy chord stabs (Dm7, G7, Cmaj7, Am7).
  - Ducked under the voice.
- **New sound effects** (all synthesized):

| Moment | Sound |
|---|---|
| Opening | a deep button thock and a sparkle |
| Cuts | rising zips; sparkles and bubbles on the pixel dissolves |
| The Auto Reframe button | a heavy thock |
| The 16:9 → 9:16 morph | a falling zip and a bubble |
| The 0 → 500 count | coins |
| App clicks | sharp clicks, bubbles on menus and picks, a ding on Create |
| The keyword | keyboard clacks and a notification ding |
| The end | a chord sting with a sub and a sparkle |

Keyword («پریمیر») and DM are the same as `../2026-11-28-reframe/POST.md`.

## Caption (new, 2026-11-30, at Shahin's request)
- The first line no longer repeats the voice hook; it adds a second hook for the caption preview.
- Shorter path (one line instead of three steps), the Faster Motion tip, and a save prompt before the keyword.
- 4 hashtags (Instagram allows up to 5).

سه تا کلیک، صفر کراپ دستی 👀
ویدیوی افقی رو بده به Auto Reframe پریمیر؛ خودش سوژه رو پیدا می‌کنه، کادر ۹:۱۶ رو همراهش جابه‌جا می‌کنه و یه سکانس عمودی جدید تحویلت میده. سکانس اصلیت هم دست‌نخورده می‌مونه.
مسیرش:
پنل Project ← راست‌کلیک روی سکانس ← Auto Reframe Sequence ← Vertical 9:16 ← Create
سوژه‌ت تند تکون می‌خوره؟ Motion Tracking رو بذار روی Faster Motion.
سیوش کن که دفعه‌ی بعد وقتت پای کراپ دستی نره 📌
«پریمیر» رو کامنت کن تا لیست ۷ ابزار خودکار پریمیر رو با مسیر دقیقشون برات بفرستم 👇
#پریمیر #تدوین #ادیت_ویدیو #ریلز

Build: `python3 build_ref.py assets/vo/final.wav vo_words.json`. Not published.
