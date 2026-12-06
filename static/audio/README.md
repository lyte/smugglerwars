# Background music

A world plays `static/audio/<world-id>/music.mp3` when that file exists in the lookup in `src/lib/music.ts`. The game serves it at `/audio/<world-id>/music.mp3`, decodes it to an AudioBuffer, and loops that buffer so the join has no gap. Worlds that are not listed keep the synthesized bass loop.

To add a track, drop `music.mp3` in that world's folder and add its id in `src/lib/music.ts`.

## Classic

`classic/music.mp3` is an instrumental chiptune of about 87 seconds. The fade-out was removed and the tail was crossfaded into the head, then the file was loudness-normalized to about -20 LUFS so it sits behind the sound effects. Do not re-encode it.

- Credit: futuristicvlad
- Generated with ElevenLabs
- License: CC BY 4.0, the same license as the art

## Sunrise City

`gta6/music.mp3` is the Sunrise City loop (the world id in the repo is `gta6`). About 89 seconds, seamless, mastered at about -20 LUFS to match Classic. Do not re-encode it.

- Credit: futuristicvlad
- Generated with ElevenLabs
- License: CC BY 4.0, the same license as the art

https://creativecommons.org/licenses/by/4.0/

# Sound effects

A world plays `static/audio/<world-id>/<name>.mp3` when that name is listed for the world in `src/lib/sfx.ts`. The game serves it at `/audio/<world-id>/<name>.mp3`, decodes it to an AudioBuffer, and plays that buffer once. Sunrise City is the exception: it ships `<name>.wav` and the lookup serves `/audio/gta6/<name>.wav`. The names are `blip`, `cash`, `step`, `siren`, `gun`, and `no`.

A world that is not listed, or a name that world does not list, keeps the synthesized effect. If a listed file fails to load or decode, playback uses the synth as well, so a missing file does not silence the effect.

To add a clip, drop `<name>.mp3` (or `<name>.wav` for a world that ships wav) in that world's folder and add its name in `src/lib/sfx.ts`.

## Classic

`classic/blip.mp3`, `cash.mp3`, `step.mp3`, `siren.mp3`, `gun.mp3`, and `no.mp3` are the Classic effects. Each is mono, 44.1 kHz, 128 kbps, encoded with libmp3lame from the supplied 16-bit WAV. Do not re-encode them.

## Frontier Fleet

`startrek/blip.mp3`, `step.mp3`, `siren.mp3`, and `gun.mp3` are the Frontier Fleet effects. The world id in the repo is `startrek`. Same encoding as Classic. Do not re-encode them. Frontier Fleet has no `cash` or `no` clip; those two stay synthesized.

## Sunrise City

`gta6/blip.wav`, `cash.wav`, `step.wav`, `siren.wav`, `gun.wav`, and `no.wav` are the Sunrise City effects. The world id in the repo is `gta6`. Each file is the supplied 16-bit, 44.1 kHz, mono WAV. Do not re-encode them.

- `blip.wav` — short synthwave UI click
- `cash.wav` — retro coin chime
- `step.wav` — car engine start (travel)
- `siren.wav` — police megaphone: "Pull over!"
- `gun.wav` — three rapid shots
- `no.wav` — double car horn

Galaxy (`starwars`) has no clips and uses the synth for all six.

Credit: futuristicvlad. License: CC BY 4.0, the same license as the art and the music.
