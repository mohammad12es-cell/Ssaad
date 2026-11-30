# 2026-11-28 reel, v2 with a new hook and new sound («این ویدیو افقی بود؛ ولی عمودیش رو من نساختم»)

**Video:** `output/shahcutt-2026-11-28-reframe-hook2.mp4` (39.8 s, 1080×1920). Cover: frame 0, `output/shahcutt-2026-11-28-reframe-hook2-cover.png`.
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

Caption, keyword («پریمیر») and DM are the same as `../2026-11-28-reframe/POST.md`. Change the caption's first line to the new hook:
«این ویدیو افقی بود؛ ولی عمودیش رو من نساختم 👀»

Build: `python3 build_ref.py assets/vo/final.wav vo_words.json`. Not published.
