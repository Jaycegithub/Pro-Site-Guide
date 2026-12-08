# Reel toolkit (used for the ChatGPT reel, Dec 8)

Rebuild a reel on a fresh machine:

1. `pip install piper-tts pedalboard scipy faster-whisper`
2. Download the voice (Jayce's choice: HFC US male) from
   https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/hfc_male/medium/en_US-hfc_male-medium.onnx (+ `.onnx.json`)
3. Work in a scratch folder. Copy these files there, plus:
   - `fonts/*.ttf` (rename to sg1.ttf = SemiBold, sg2.ttf = Bold, or edit base.css) and `content/tools/fonts/Inter-*.ttf`
   - `brand/05-guide-compass/logo-horizontal-white.svg` as `logo.svg`, `icon.svg`
   - character poses from `my-videos/reels/pov-phone-check/poses-sharp/`
   - the article's featured image as `feat.webp`
4. Write `lines.txt` (one sentence per scene, 10 scenes), then:
   - `python3 tts.py en_US-hfc_male-medium.onnx 1.0`
   - `ffmpeg -i voice_raw.wav -af aresample=48000:resampler=soxr st1.wav && python3 studio.py`
   - `ffmpeg -i st2.wav -af "deesser=i=0.4,loudnorm=I=-16:TP=-1.5:LRA=9" -ar 48000 voice.wav && python3 words.py`
5. Edit `tpl.html` scenes, inject timing into `build.html`, preview with `node prev.js 1.0 5.0 ...`
6. `python3 music.py && python3 sfx.py && python3 mixall.py`, loudnorm to -14 LUFS, `node render.js` in 4 parallel chunks, then ffmpeg (crf 17, aac 256k).
