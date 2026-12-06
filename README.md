![SmugglerWars](docs/images/banner-classic.png)

# SmugglerWars

A self-hosted, mobile-first trading game in the spirit of the old 30-day buy-low sell-high (DopeWars) classics. Enter your name, pick a theme — Classic New York, Galaxy, Frontier Fleet or Sunrise City — and hustle.

### Themes

Each world is the same month-long trade in its own city. All four are playable. Settings can switch Galaxy, Frontier Fleet and Sunrise City to their original theme names. That switch is off unless you set `ORIGINAL_NAMES=1`.

#### Classic — New York City

![Classic title card, New York City](docs/images/title-card-classic.png)

Monochrome green on black. You work the Bronx, Harlem, Manhattan, Queens, Brooklyn and Staten Island, trading ludes, speed, weed, acid, heroin and cocaine.

#### Galaxy — Corvanis Prime

White on blue, a cross-section of the city-planet. You trade stims, heal-gel, dream sticks, ryth, medchips and glimmer between the Upper Spires and Tier 1919.

#### Frontier Fleet — Vel'Shara

Rounded orange panel bars on black, over the canals of Vel'Shara on Veyra. The goods are neural stims, med spray, nebula ale, dermal regen, cordexin and vita-white.

#### Sunrise City — Sol City

Teal frames and a little sunrise pink on a night-purple coast. Little Havana, Downtown, Pelican Island, Sol Port and Sol Beach trade bars, weed, ket, molly, lean and coke.

## Play

1. Enter a 4-character name (`A–Z` and `0–9`). The last name stays on this device.
2. Start Classic. You begin in the Bronx with $2,000 cash, $5,500 debt and a 100-slot coat.
3. Tap a borough on the map. Prices for that borough show underneath. An orange up-arrow means the buy price is in the top 20% of that item's range.
4. Travel (or wait) to spend a day. Debt grows 10% a night. Money in the bank grows 3%. Muggings never touch the bank.
5. Buy and sell where you are standing. The Queens shop sells bags (100 / 150 / 220 / 300) and gear. The Bronx has Big Sal and the bank.
6. Cops can stop you. Run, fight (you need a gun) or pay 15% of the cash in your pocket.
7. On day 30, FINISH cashes you out where you stand. Traveling on the last day still plays out the night, then sells whatever is left. A score of 0 health still posts, marked as a death.
8. The server replays your whole game from the secret seed. A score that does not match the replay is rejected. One board for every world.

## Docker

You need Docker 24 or newer (Docker Compose v2 is included).

```bash
mkdir smugglerwars && cd smugglerwars
curl -O https://raw.githubusercontent.com/lyte/smugglerwars/main/docker-compose.yml
docker compose up -d
```

Open `http://<this-computer>:7747` on this computer or any other device on the network.

If the GitHub image is private, log in once on the server:

```bash
docker login ghcr.io
```

Use a GitHub token that can read packages. Then `docker compose up -d` again.

Update later:

```bash
docker compose pull && docker compose up -d
```

The leaderboard lives in `./data` and survives updates. A root-owned data folder is fine. The container gives that folder to the app on startup.

Leave `ORIGIN` unset. The game uses the address you opened, so other devices on the network work. Set `ORIGIN` only to lock one public URL, for example `https://games.example.com`. For HTTPS, the proxy should send `X-Forwarded-Proto: https` and the original `Host`.

`ORIGINAL_NAMES` defaults the three themed worlds to their original names. Leave it unset for the public names (Galaxy, Frontier Fleet, Sunrise City). Set `ORIGINAL_NAMES=1` on a private install. A player can still flip the same switch in Settings.

### Synology and Raspberry Pi

The image is built for both `linux/amd64` and `linux/arm64`, so a Raspberry Pi 4/5 and most Synology models can pull the same tag.

On a Synology NAS, install Container Manager, create a folder such as `docker/smugglerwars`, put `docker-compose.yml` in it, and start the project from the Container Manager project screen. Map port 7747 if the UI asks. The `./data` folder next to the compose file holds `game.db`.

On a Pi, the same commands as the Docker section work. A 64-bit Raspberry Pi OS is the one that matches `arm64`.

### CasaOS

1. Open the App Store.
2. Choose Custom Install, then Import.
3. Paste the contents of `docker-compose.casaos.yml` and install.

Data is stored at `/DATA/AppData/smugglerwars`. The Web UI is port 7747. Paste the file as it is. The icon is loaded from the public repo.

## Develop

Node.js 22 or newer.

```bash
npm install
npm test
npm run dev
```

`npm test` checks prices, interest, encounters and the server-style score replay. `npm run dev` is the Vite dev server (not port 7747). The compose file is what binds 7747.

A production build:

```bash
npm run build
PORT=7757 DATA_DIR=./data node build/index.js
```

## Donate

The Settings screen links to Buy me a Coffee and Buy me Lunch. Both open in a new tab. The URLs live in `src/lib/config.ts`.

- Buy me a coffee: https://www.paypal.com/paypalme/vladhernandez/5
- Buy me lunch: https://www.paypal.com/paypalme/vladhernandez/20

## License

- Code: MIT, © 2026 futuristicvlad. See `LICENSE`.
- Art: CC BY 4.0, credit futuristicvlad. See `ART-LICENSE.md`.
- Music: CC BY 4.0, credit futuristicvlad. Generated with ElevenLabs. Classic is `static/audio/classic/music.mp3`. Sunrise City is `static/audio/gta6/music.mp3`. Galaxy and Frontier Fleet use the built-in synth loop until a file is added. See `ART-LICENSE.md`.
- Sound effects: CC BY 4.0, credit futuristicvlad. Classic plays all six clips in `static/audio/classic/`. Frontier Fleet plays blip, step, siren, and gun from `static/audio/startrek/`. Sunrise City plays all six clips in `static/audio/gta6/` (WAV). Galaxy and any missing clip use the built-in synth. See `ART-LICENSE.md`.
- Fonts: Press Start 2P and VT323, SIL OFL 1.1.
- Settings icon: Settings by Idwar from the Noun Project, CC BY. https://thenounproject.com/icon/settings-6383213/

Not affiliated with or endorsed by the makers of Drug Wars or Dope Wars, Lucasfilm/Disney, Paramount or Rockstar Games/Take-Two. All trademarks belong to their owners. Fictional game, mature themes.
