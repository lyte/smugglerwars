![SmugglerWars](docs/images/banner-classic.png)

# SmugglerWars Classic

A standalone, mobile-first trading game in the spirit of the old 30-day buy-low sell-high (DopeWars) classics. This build is locked to Classic New York. Open the splash screen, press Start, enter your name, and hustle.

Credit: futuristicvlad.

### Classic — New York City

![Classic title card, New York City](docs/images/title-card-classic.png)

Monochrome green on black. You work the Bronx, Harlem, Manhattan, Queens, Brooklyn and Staten Island, trading ludes, speed, weed, acid, heroin and cocaine.

## Play

1. Open the game. The splash screen shows the share art, a Start button, and a short typed story.
2. Press Start, then enter a 4-character name (`A–Z` and `0–9`). The last name stays on this device.
3. You begin in the Bronx with $2,000 cash, $5,500 debt and a 100-slot coat.
4. Tap a borough on the map. Prices for that borough show underneath. An orange up-arrow means the buy price is in the top 20% of that item's range.
5. Travel (or wait) to spend a day. Debt grows 10% a night. Money in the bank grows 3%. Muggings never touch the bank.
6. Buy and sell where you are standing. The Queens shop sells bags (100 / 150 / 220 / 300) and gear. The Bronx has Big Sal and the bank.
7. Cops can stop you. Run, fight (you need a gun) or pay 15% of the cash in your pocket.
8. On day 30, FINISH cashes you out where you stand. Traveling on the last day still plays out the night, then sells whatever is left. A score of 0 health still posts, marked as a death.
9. The server replays your whole game from the secret seed. A score that does not match the replay is rejected.

## Run

Source: https://github.com/lyte/smugglerwars-classic

Node.js 22 or newer.

```bash
npm install
npm run build
PORT=3000 DATA_DIR=./data npm start
```

Open `http://localhost:3000`.

The leaderboard lives in `./data/game.db`. `DATA_DIR` defaults to `./data` if you leave it unset. `HOST` defaults to `0.0.0.0`.

Leave `ORIGIN` unset for local play. Set `ORIGIN` only to lock one public URL, for example `https://games.example.com`. For HTTPS, the proxy should send `X-Forwarded-Proto: https` and the original `Host`.

## Develop

```bash
npm install
npm test
npm run dev
```

`npm test` checks prices, interest, encounters and the server-style score replay. `npm run dev` starts the Vite dev server.

## Donate

The Settings screen links to Buy me a Coffee and Buy me Lunch. Both open in a new tab. The URLs live in `src/lib/config.ts`.

- Buy me a coffee: https://www.paypal.com/paypalme/vladhernandez/5
- Buy me lunch: https://www.paypal.com/paypalme/vladhernandez/20

## License

- Code: MIT, © 2026 futuristicvlad. See `LICENSE`.
- Art: CC BY 4.0, credit futuristicvlad. See `ART-LICENSE.md`.
- Music: CC BY 4.0, credit futuristicvlad. Generated with ElevenLabs. Classic is `static/audio/classic/music.mp3`. See `ART-LICENSE.md`.
- Sound effects: CC BY 4.0, credit futuristicvlad. Classic plays all six clips in `static/audio/classic/`. See `ART-LICENSE.md`.
- Fonts: Press Start 2P and VT323, SIL OFL 1.1.
- Settings icon: Settings by Idwar from the Noun Project, CC BY. https://thenounproject.com/icon/settings-6383213/

Not affiliated with or endorsed by the makers of Drug Wars or Dope Wars. All trademarks belong to their owners. Fictional game, mature themes.
