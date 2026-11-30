#!/usr/bin/env python3
"""One new line in the reel's voice (Gemini TTS, Charon), to replace a single sentence of an existing voiceover.

usage: GEMINI_API_KEY=... python3 tools/gen_line.py OUT.wav "line" [--model gemini-3.8-flash-tts] [--voice Charon]
The key is read from the environment only; it is never written anywhere.
"""
import base64, json, os, sys, urllib.request, wave

out, line = sys.argv[1], sys.argv[2]
model = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "gemini-3.8-flash-tts"
voice = sys.argv[sys.argv.index("--voice") + 1] if "--voice" in sys.argv else "Charon"
style = ("Read the following line aloud in natural, conversational Tehrani Persian (Farsi), as a confident young Iranian video editor "
         "opening an Instagram Reel with an intriguing, slightly cheeky reveal. Fast, energetic Reels pace, one breath, no long pauses. "
         "Never read punctuation marks aloud. Say only the line.")
body = {"contents": [{"parts": [{"text": f"{style}\n\n{line}"}]}],
        "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent", data=json.dumps(body).encode(),
                             headers={"x-goog-api-key": os.environ["GEMINI_API_KEY"], "Content-Type": "application/json"}, method="POST")
res = json.load(urllib.request.urlopen(req, timeout=300))
part = res["candidates"][0]["content"]["parts"][0]["inlineData"]
rate = 24000
for tok in part.get("mimeType", "").split(";"):
    if tok.strip().startswith("rate="): rate = int(tok.split("=")[1])
pcm = base64.b64decode(part["data"])
with wave.open(out, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(pcm)
print(f"{len(pcm) / 2 / rate:.2f}s -> {out}")
