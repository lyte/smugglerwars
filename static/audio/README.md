# Background music

Classic plays `static/audio/classic/music.mp3`. The game serves it at `/audio/classic/music.mp3`, decodes it to an AudioBuffer, and loops that buffer so the join has no gap.

## Classic

`classic/music.mp3` is an instrumental chiptune of about 87 seconds. The fade-out was removed and the tail was crossfaded into the head, then the file was loudness-normalized to about -20 LUFS so it sits behind the sound effects. Do not re-encode it.

- Credit: futuristicvlad
- Generated with ElevenLabs
- License: CC BY 4.0, the same license as the art

https://creativecommons.org/licenses/by/4.0/

# Sound effects

Classic plays `static/audio/classic/<name>.mp3` when that name is listed in `src/lib/sfx.ts`. The game serves it at `/audio/classic/<name>.mp3`, decodes it to an AudioBuffer, and plays that buffer once. The names are `blip`, `cash`, `step`, `siren`, `gun`, and `no`.

If a listed file fails to load or decode, playback uses the synth as well, so a missing file does not silence the effect.

## Classic

`classic/blip.mp3`, `cash.mp3`, `step.mp3`, `siren.mp3`, `gun.mp3`, and `no.mp3` are the Classic effects. Each is mono, 44.1 kHz, 128 kbps, encoded with libmp3lame from the supplied 16-bit WAV. Do not re-encode them.

Credit: futuristicvlad. License: CC BY 4.0, the same license as the art and the music.
