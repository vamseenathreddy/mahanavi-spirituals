# Refilling the Mantra Sangam queue

Owner, 27 Dec 2026: animated mantra Shorts with a voice (breaths, pauses, emotion), one every six hours, posted directly; he
does not read Hindi, so nobody else checks them. Thumbnails must be readable on every screen crop. Wait if unsure of a text.

1. Keep one item waiting for each slot (morning, noon, evening, night) for the next two days at most. Posted items are in the
   `mantra_done` list of `beej_state_sangam.json`; queue folder names are never reused. Add at most 4 to 6 a day.
2. Choose well-known mantras and stotra verses that suit the slot and the weekday, using the channel's top searches
   (Vakratunda, Shantakaram, Gayatri, Sri Suktam and Aditya Hridayam opening verses, Om Sahana Vavatu, Ya Devi Sarvabhuteshu,
   Sarva Mangala Mangalye, Hanuman and Shiva verses). Do not repeat a mantra within 7 days. Never write a mantra from memory
   alone: check the Devanagari text on a reliable source. Copy no one's audio, translation or description.
3. Script per item: Hindi hook, the mantra (two lines), Hindi meaning in your own words, the invite line, the subscribe line
   (same as in existing specs). No health, money or miracle promises.
4. Voice: run `.github/workflows/voice-sample.yml` (REST dispatch with ref=main; voice Aoede, model gemini-3.8-flash-lite-tts
   or gemini-3.8-flash-tts) with text `hook <long pause> line1 <breath> line2 <long pause> meaning <long pause> invite
   <long pause> ask` and a style asking for slow melodic chanting of the Sanskrit and warm natural Hindi with breaths.
   The clip is `aoede.wav` on branch `voice-samples`; runs overwrite each other, so do one at a time. The free limit is
   shared with the Mahanavi daily videos; if it is used up, stop and say so.
5. Check the words with speech-to-text (sherpa-onnx whisper small, language hi, stream option max_tokens_per_second=20).
   Re-record a clip with a missing, added or wrong word.
6. `queue/NN-name/`: voice.flac and spec.json (same keys as existing ones: slot, cuts = start of mantra, meaning, invite, ask
   in seconds at the middle of the long pauses; line2 = start of the second line; picture, focus, head, title, cover = two
   short lines). Pictures: large ones from Images/ and assets/images/ that fit the deity.
7. Look at stills: `python3 -m channels.mantra_anim.render QUEUE_DIR --stills DIR --at 0.1,10,28` (fonts and layout), then
   commit only the queue folders and push.
8. Owner, 28 Dec 2026: "It should be in hindi, make breaths and other emotion. Don't lag". All spoken and on-screen words,
   title and description in Hindi (the mantra stays Sanskrit). Write `...` and `<breath>` tags in the script and ask for a
   deeply felt, devotional voice with audible breaths at a lively pace. Never speed the voice up; the render trims dead air.
