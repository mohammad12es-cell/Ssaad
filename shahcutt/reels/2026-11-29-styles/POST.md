# 2026-11-29 · «یه کلیپ خام، پنج جور ادیت» (new P13 «one item, many ways» + P1 result first)

**Video:** `output/shahcutt-2026-11-29-styles.mp4`
- 41.4 s, 1080×1920.
- Cover: the frame at 1.7 s (the five cards fanned on the pedestal, the red starburst, the hook text), `output/shahcutt-2026-11-29-styles-cover.png`.

**Voice:** Gemini 3.8 Flash TTS, Charon. 2 takes; take 1 kept, sped up 7%, 39.2 s.
- Take 2 said «بفرستن» instead of «بفرستم».
- Whisper confirms every sentence of take 1.

**Look:** Shahin's third reference, an Arabic agency ad for "ROAR", rebuilt with the reanimate method.
- Read frame by frame at 10 fps; the motion spec is in `.reanimate/roar/spec.md` (not committed).
- What carries over:
  - warm paper (rgb 229,219,204), deep red, black;
  - cards on a concrete pedestal, with a receipt printing «EDIT STYLES» and a red starburst;
  - negative flashes;
  - three tall cards picked by a black cursor, with a red outline and a pill label;
  - a flashlight whose red cone reveals thumbnails of earlier @shahcutt reels and «۵۰۰+ پروژه‌ی ادیت»;
  - text-only blur-ins with kashida;
  - a camera flying along a hand-drawn line from one red tile to the next (black starburst on each), with each style card sliding up and its ingredient chips on dotted lines;
  - result cards (raw vs edited, with a check);
  - a grey folder «تنظیمات / هر ۵ سبک» with a «توی دایرکت» stamp;
  - a typed ending and the @SHAHCUTT wordmark.
- Move timings were measured on the reference's frame-difference curves and matched:
  - word blur-in 0.1 s;
  - card slide-up: a one-frame jump, then a 0.3 s expo settle;
  - camera swipe 0.3 s;
  - negative flash 0.1–0.13 s;
  - fan-out and starburst settle 0.6 s;
  - the camera keeps drifting slowly between swipes.

**Footage:**
- One raw clip in five edits: the free Mixkit breakdance clip 452 (Mixkit Stock Video Free License).
- Graded and cut by `tools/styles_footage.py`: cinematic, hype, kinetic type, retro, before/after.
- The tracked reframe comes from the 11-28 build.
- The thumbnails are frames of earlier @shahcutt reels.

**Why no AI images or Veo:**
- The Gemini key's free tier has no image quota and no Veo.
- Shahin's Google AI Pro plan covers the Gemini app and Flow, not the API.
- This cloud session cannot reach his Chrome.
- Generated plates can replace the cards' photos later.

**Build:**
- `python3 tools/prep_styles.py`
- `python3 tools/styles_footage.py`
- `python3 build_styles.py assets/vo/final.wav vo_words.json`

## Pattern and sources (Volume measured 2026-11-28; Virlo 2026-11-29; Later 2026-11-27; InMagic 2026-11-23)

**P13 «one item, many ways».**
- New this week. It appears in two niches:
  - Fashion «One hero piece, many outfits fast»: 12 accounts, 9x. Formula «1 [item], [number] ways».
  - Fitness «One move. [N] muscles worked» (a labelled overlay on one move): 15 accounts, 6x.
- Supported by Later's «5 stages of being…» (five clips, one theme) and «Outfit transition» (fixed camera, swap the look).

| Reel | Lift | What it is | Link |
|---|---|---|---|
| @diegosotoo_ | 21x | one hero piece, many outfits | https://www.tiktok.com/@diegosotoo_/video/7704397543987252510 |
| @emoshynal | 20x | one hero piece, many outfits | https://www.tiktok.com/@emoshynal/video/7700933880135617805 |
| @homegainlab | 283x | one move, the muscles it works labelled on screen | https://www.tiktok.com/@homegainlab/video/7698679886491225358 |

**P1 result first** is now #1 in beauty (34 accounts, 12x), fitness (16, 13x) and tech (9, 28x). That is why frame 0 shows all five finished edits at once.

Yesterday's main pattern was P12, so today's main pattern is different, as the rule asks.

## Script (Charon, about 32 s with the tail)
- **Hook (frame 0):** a 5-way grid of the same clip, already edited five ways, and «۱ کلیپ خام / ۵ جور ادیت».
  - Voice: «یه کلیپ خام، پنج جور ادیت؛ فقط یکیش مال پیج توئه.»
- **Proof:** «۵۰۰+ پروژه» (CV: 500+ projects across three studios), then «سبک ادیت رو برند تعیین می‌کنه، نه سلیقه.»
- **Body, a counter from 1 to 5, about 3.5 s each.** Each style names its three ingredients and who it suits:
  1. Cinematic: black bars, warm/cool colour, slow motion. For a luxury brand.
  2. Hype: cut on every beat, zoom on the hit. For sport and restaurants.
  3. Kinetic type: each word appears as it is spoken. For tutorials and podcasts.
  4. Retro: grain, colour shift, VHS date. For cafés and fashion.
  5. Before/after (held to last): raw next to edited, for selling your own work.
- **CTA:** «سبک» → the settings for all five styles, in the DM.
- **Loop:** «حالا برگرد اول و بگو کدومش مال پیج توئه.»

## Checklist (PLAYBOOK §7): 9 / 10
| Item | Score | Why |
|---|---|---|
| Hook | 1 | Frame 0 shows the finished grid, and the first words say the same thing. |
| Proof by 4 s | 1 | The grid itself, then 500+. |
| Promise by 5 s | 1 | "Five ways; only one fits you." |
| Re-hooks | 1 | A counter every ~3.5 s. |
| Open loop | 1 | «و پنج» is held for last. |
| Value | 1 | Three ingredients and a fit for each style. |
| Proof | ½ | The 500+ is real. The five edits are only fully Shahin's proof if he edits them himself. |
| CTA | 1 | Keyword and concrete gift. |
| Pace | ½ | To confirm once the voice exists. |
| Loop | 1 | "Go back and pick." |
| Trend fit | — | P13 plus P1. |

## Keyword
«سبک» → the settings for the five styles, delivered in the DM itself.

## Caption
یه کلیپ خام، پنج جور ادیت 🎬 کدومش مال پیج توئه؟
۱. سینمایی: نوار سیاه، رنگ گرم و سرد، اسلوموشن (برند لوکس)
۲. پرانرژی: کات روی بیت، زوم روی ضرب (ورزش و رستوران)
۳. تایپوگرافی: کلمه‌به‌کلمه، هم‌زمان با صدا (آموزش و پادکست)
۴. رترو: گرین، لرزش رنگ، تاریخ VHS (کافه و مد)
۵. قبل و بعد: خام کنار ادیت‌شده (فروش کار خودت)
«سبک» رو کامنت کن تا تنظیمات هر پنج سبک رو برات بفرستم 👇
#تدوین #ادیت_ویدیو #ریلز #موشن_گرافیک #تولید_محتوا

## DM (sent by Shahin or his ManyChat keyword automation)
Shahin should check the menu names in his own Premiere version before the DM goes out.

سلام! ممنون که «سبک» رو کامنت کردی 🙏
تنظیمات پنج سبک (توی پریمیر):
۱. سینمایی: نوار سیاه بالا و پایین (توی کادر ۱۶:۹ برای نسبت ۲.۳۹:۱ هرکدوم حدود ۱۳٪؛ Effects ← Crop ← Top و Bottom). توی Lumetri Color ← Color Wheels سایه‌ها کمی آبی، هایلایت‌ها کمی نارنجی. اسلوموشن: اگه با ۶۰ فریم فیلم گرفتی، توی سکانس ۳۰ فریم راست‌کلیک ← Speed/Duration ← ۵۰٪.
۲. پرانرژی: موقع پخش موزیک روی هر ضرب M بزن تا مارکر بخوره، کات‌ها رو روی مارکرها بذار. روی ضرب‌های قوی Scale رو توی ۴ تا ۶ فریم از ۱۰۰ به ۱۱۰ ببر. روی هر کات یه ووش کوتاه.
۳. تایپوگرافی: پنل Text ← Transcript ← Transcribe، بعد Create captions و طول کپشن رو کوتاه بذار تا هر بار یکی دو کلمه بیاد. فونت ضخیم، وسط کادر، کلمه‌ی مهم رنگی.
۴. رترو: Effects ← Noise & Grain ← Noise حدود ۸ تا ۱۰٪. لرزش رنگ با افکت VR Chromatic Aberrations. تاریخ گوشه‌ی پایین با فونت VCR OSD Mono به رنگ نارنجی.
۵. قبل و بعد: کلیپ خام رو با Transform کوچیک کن و کنار بذار، نسخه‌ی ادیت‌شده بزرگ‌تر جلوش، هر دو هم‌زمان پخش بشن. بالای کادر بنویس «قبل / بعد».
اگه خواستی ریلزهای پیجت رو با یکی از این سبک‌ها تدوین کنم، همین‌جا پیام بده.
شاهین | @shahcutt

## Publishing
Not published. That needs Shahin's approval of this exact video and caption.
