# SmugglerWars art: Classic world (Phase 1)

By Oracle for futuristicvlad.

## Licences

- Game code: MIT (c) 2026 futuristicvlad.
- All art in this folder (sprites, icons, maps, UI, wordmark, mockups): CC BY 4.0, credit "futuristicvlad".
- Fonts used in mockups: Press Start 2P and VT323, SIL OFL 1.1 (bundle their licence files).

## Palette

| Role | Hex | Use |
|---|---|---|
| bg | `#000000` | background, black outlines |
| dim | `#0A3A0A` | water ticks, land fill, dim text |
| mid | `#1A8C1A` | lines, secondary text, primary-button fill |
| ink | `#33FF33` | main text and art |
| hi | `#B6FFB6` | highlights, values, selected |
| **red** (accent) | `#E04E3C` | danger: encounter header/text, damage, low HP, deaths, losses, destructive buttons |
| **orange** (accent) | `#E8963A` | warning: high BUY/SELL prices (top 20% of the item tier range, plus a small up-arrow next to the item name), debt and loan-shark warnings, low-health hints |
| **dark red** (accent) | `#4A1610` | fills behind red: empty part of an HP bar, danger-button fill, alert header shade |

Accent rules: everything stays monochrome green unless it is an alert, a warning or a high price. Use accents for a single word, value or bar at a time, never for big areas, and never in maps, sprites or ordinary icons. `validate.py` fails any PNG that uses an accent outside `mockups/`, `preview-classic.png`, `icons/alerts/`, `ui/button-danger-*` and `ui/header-bar-alert-*`.

## Buttons

All button 9-slices (normal, primary, pressed, disabled, danger) now have a ~4px rounded corner with a 2px stroke, drawn inside the same 8x8 corner tiles, so the slice is still **8px** (CSS `border-image-slice: 8`; at 2x use `border-image-width: 16px`). No slice change was needed. Panels keep their square bracket corners.

## Rules all files follow

- Palette only (see Palette), plus fully transparent (alpha 0). No anti-aliasing, no partial alpha.
- Scale by whole numbers only with `image-rendering: pixelated` (2x in the mockups; 3x export = 1080x1920).
- Mockup text uses Press Start 2P 8/16px (titles, labels) and VT323 20px (body), both SIL OFL 1.1, self-host them in the game.
- Drop-in path for the game: copy this folder to `static/art/classic/`.
- Sources (Python/PIL, hand-authored pixel grids) live in `/workspace/smugglerwars/art-src/`; `rebuild.sh` regenerates everything and runs `validate.py`.

## Map hit-testing

`map/masks/mask-<area>.png` are 160x146 like the map (areas never overlap or touch). On tap, convert to map pixel coords `(floor(x/scale), floor(y/scale))` and test alpha in each mask. Draw `map/highlight/highlight-<area>.png` over the map for the selected area, and place 8x8 markers at `marker_xy` from `map/areas.json`. Area ids: bronx (home), harlem, manhattan, queens (shop), brooklyn, staten.

## Files

| File | Size (px) | Purpose |
|---|---|---|
| `icons/alerts/icon-danger.png` | 16x16 | ACCENT: red skull (encounter danger, died marker). |
| `icons/alerts/icon-warning.png` | 16x16 | ACCENT: orange warning triangle (debt/loan-shark warnings, low health). |
| `icons/gear/gear-mgun.png` | 16x16 | Gear icon (shop, inventory, encounter weapon line). |
| `icons/gear/gear-pistol.png` | 16x16 | Gear icon (shop, inventory, encounter weapon line). |
| `icons/gear/gear-skateboard.png` | 16x16 | Gear icon (shop, inventory, encounter weapon line). |
| `icons/gear/gear-sneakers.png` | 16x16 | Gear icon (shop, inventory, encounter weapon line). |
| `icons/items/item-acid.png` | 16x16 | Item icon (price rows, buy/sell dialog). Tier order: ludes, speed, weed, acid, heroin, cocaine. |
| `icons/items/item-cocaine.png` | 16x16 | Item icon (price rows, buy/sell dialog). Tier order: ludes, speed, weed, acid, heroin, cocaine. |
| `icons/items/item-heroin.png` | 16x16 | Item icon (price rows, buy/sell dialog). Tier order: ludes, speed, weed, acid, heroin, cocaine. |
| `icons/items/item-ludes.png` | 16x16 | Item icon (price rows, buy/sell dialog). Tier order: ludes, speed, weed, acid, heroin, cocaine. |
| `icons/items/item-speed.png` | 16x16 | Item icon (price rows, buy/sell dialog). Tier order: ludes, speed, weed, acid, heroin, cocaine. |
| `icons/items/item-weed.png` | 16x16 | Item icon (price rows, buy/sell dialog). Tier order: ludes, speed, weed, acid, heroin, cocaine. |
| `icons/packs/pack-backpack.png` | 16x16 | Carry-upgrade icon: pockets 100, backpack 150, duffel 220, cart 300. |
| `icons/packs/pack-cart.png` | 16x16 | Carry-upgrade icon: pockets 100, backpack 150, duffel 220, cart 300. |
| `icons/packs/pack-duffel.png` | 16x16 | Carry-upgrade icon: pockets 100, backpack 150, duffel 220, cart 300. |
| `icons/packs/pack-pockets.png` | 16x16 | Carry-upgrade icon: pockets 100, backpack 150, duffel 220, cart 300. |
| `icons/settings/icon-burger.png` | 16x16 | Buy me Lunch button icon. |
| `icons/settings/icon-coffee.png` | 16x16 | Buy me a Coffee button icon. |
| `icons/settings/icon-music-off.png` | 16x16 | Music toggle icon (on/off state). |
| `icons/settings/icon-music-on.png` | 16x16 | Music toggle icon (on/off state). |
| `icons/settings/icon-sfx-off.png` | 16x16 | SFX toggle icon (on/off state). |
| `icons/settings/icon-sfx-on.png` | 16x16 | SFX toggle icon (on/off state). |
| `manifest.json` | - |  |
| `map/areas.json` | - | Area ids, names, bbox, label position, marker anchor (top-left of an 8x8 marker), home/shop flags. |
| `map/highlight/highlight-bronx.png` | 160x146 | Selected-area overlay (2px bright outline). Composite over the map when the area is tapped. |
| `map/highlight/highlight-brooklyn.png` | 160x146 | Selected-area overlay (2px bright outline). Composite over the map when the area is tapped. |
| `map/highlight/highlight-harlem.png` | 160x146 | Selected-area overlay (2px bright outline). Composite over the map when the area is tapped. |
| `map/highlight/highlight-manhattan.png` | 160x146 | Selected-area overlay (2px bright outline). Composite over the map when the area is tapped. |
| `map/highlight/highlight-queens.png` | 160x146 | Selected-area overlay (2px bright outline). Composite over the map when the area is tapped. |
| `map/highlight/highlight-staten.png` | 160x146 | Selected-area overlay (2px bright outline). Composite over the map when the area is tapped. |
| `map/masks/mask-bronx.png` | 160x146 | Tap hit-test mask for one area: opaque pixel = inside area. Same 160x110 frame as the map; masks never overlap. |
| `map/masks/mask-brooklyn.png` | 160x146 | Tap hit-test mask for one area: opaque pixel = inside area. Same 160x110 frame as the map; masks never overlap. |
| `map/masks/mask-harlem.png` | 160x146 | Tap hit-test mask for one area: opaque pixel = inside area. Same 160x110 frame as the map; masks never overlap. |
| `map/masks/mask-manhattan.png` | 160x146 | Tap hit-test mask for one area: opaque pixel = inside area. Same 160x110 frame as the map; masks never overlap. |
| `map/masks/mask-queens.png` | 160x146 | Tap hit-test mask for one area: opaque pixel = inside area. Same 160x110 frame as the map; masks never overlap. |
| `map/masks/mask-staten.png` | 160x146 | Tap hit-test mask for one area: opaque pixel = inside area. Same 160x110 frame as the map; masks never overlap. |
| `map/nyc-map-160x146.png` | 160x146 | City map with area labels: street grid, building blocks, parks (Central, Prospect, Flushing Meadows, Van Cortlandt, Greenbelt), bridges (Brooklyn, Williamsburg, Queensboro, RFK, GWB, Verrazzano), water texture. Show at 2x (320x292). Water/background transparent. |
| `map/nyc-map-nolabels-160x146.png` | 160x146 | Same map without labels (travel screen, or if you render labels in code). |
| `markers/marker-home.png` | 8x8 | Marker: home area (bank + loan shark). The Bronx. |
| `markers/marker-shop.png` | 8x8 | Marker: gear shop. Queens. |
| `markers/marker-you-are-here.png` | 8x8 | Marker: current location (pin). Place at areas.json marker_xy. |
| `mockups/01-name-entry-1080x1920.png` | 1080x1920 | Screen mockup (1x = 360x640 logical; 3x = 1080x1920 nearest-neighbour). |
| `mockups/01-name-entry-360x640.png` | 360x640 | Screen mockup (1x = 360x640 logical; 3x = 1080x1920 nearest-neighbour). |
| `mockups/02-choose-world-1080x1920.png` | 1080x1920 | Screen mockup (1x = 360x640 logical; 3x = 1080x1920 nearest-neighbour). |
| `mockups/02-choose-world-360x640.png` | 360x640 | Screen mockup (1x = 360x640 logical; 3x = 1080x1920 nearest-neighbour). |
| `mockups/03-map-1080x1920.png` | 1080x1920 | Screen mockup (1x = 360x640 logical; 3x = 1080x1920 nearest-neighbour). |
| `mockups/03-map-360x640.png` | 360x640 | Screen mockup (1x = 360x640 logical; 3x = 1080x1920 nearest-neighbour). |
| `mockups/04-buy-sell-1080x1920.png` | 1080x1920 | Screen mockup (1x = 360x640 logical; 3x = 1080x1920 nearest-neighbour). |
| `mockups/04-buy-sell-360x640.png` | 360x640 | Screen mockup (1x = 360x640 logical; 3x = 1080x1920 nearest-neighbour). |
| `mockups/05-travel-1080x1920.png` | 1080x1920 | Screen mockup (1x = 360x640 logical; 3x = 1080x1920 nearest-neighbour). |
| `mockups/05-travel-360x640.png` | 360x640 | Screen mockup (1x = 360x640 logical; 3x = 1080x1920 nearest-neighbour). |
| `mockups/06-encounter-1080x1920.png` | 1080x1920 | Screen mockup (1x = 360x640 logical; 3x = 1080x1920 nearest-neighbour). |
| `mockups/06-encounter-360x640.png` | 360x640 | Screen mockup (1x = 360x640 logical; 3x = 1080x1920 nearest-neighbour). |
| `mockups/07-gear-shop-1080x1920.png` | 1080x1920 | Screen mockup (1x = 360x640 logical; 3x = 1080x1920 nearest-neighbour). |
| `mockups/07-gear-shop-360x640.png` | 360x640 | Screen mockup (1x = 360x640 logical; 3x = 1080x1920 nearest-neighbour). |
| `mockups/08-bank-loan-1080x1920.png` | 1080x1920 | Screen mockup (1x = 360x640 logical; 3x = 1080x1920 nearest-neighbour). |
| `mockups/08-bank-loan-360x640.png` | 360x640 | Screen mockup (1x = 360x640 logical; 3x = 1080x1920 nearest-neighbour). |
| `mockups/09-leaderboard-1080x1920.png` | 1080x1920 | Screen mockup (1x = 360x640 logical; 3x = 1080x1920 nearest-neighbour). |
| `mockups/09-leaderboard-360x640.png` | 360x640 | Screen mockup (1x = 360x640 logical; 3x = 1080x1920 nearest-neighbour). |
| `mockups/10-game-over-1080x1920.png` | 1080x1920 | Screen mockup (1x = 360x640 logical; 3x = 1080x1920 nearest-neighbour). |
| `mockups/10-game-over-360x640.png` | 360x640 | Screen mockup (1x = 360x640 logical; 3x = 1080x1920 nearest-neighbour). |
| `mockups/11-settings-about-1080x1920.png` | 1080x1920 | Screen mockup (1x = 360x640 logical; 3x = 1080x1920 nearest-neighbour). |
| `mockups/11-settings-about-360x640.png` | 360x640 | Screen mockup (1x = 360x640 logical; 3x = 1080x1920 nearest-neighbour). |
| `preview-classic.png` | 2328x3344 | Overview: all 11 mockups at 1x plus enlarged asset sheet. |
| `sprites/dez/dez-hurt-32.png` | 32x32 | Dez Mercer, hurt pose (when hit): doubled over, clutching his gut. Same lighting as idle, clearly different silhouette. |
| `sprites/dez/dez-idle-32.png` | 32x32 | Dez Mercer, idle pose (encounter panel, day screen). Shaded with all five world greens (top-left key light). |
| `sprites/dez/dez-portrait-48.png` | 48x48 | Dez Mercer noir portrait (choose-world bio, game over). Opaque black background. Uses all five world greens for shading (luminance bands + hand-tuned eyes and mouth). |
| `sprites/enemy/deputy-idle-32.png` | 32x32 | Extra: darker deputy (Kowalski recolour, one shade down) for the 1-4 enemy groups. |
| `sprites/enemy/kowalski-attack-32.png` | 32x32 | Detective Kowalski, attack: gun drawn and aimed RIGHT, muzzle flash at the right edge. Same lighting as idle. |
| `sprites/enemy/kowalski-idle-32.png` | 32x32 | Detective Kowalski (NYPD/DEA), idle. Coat, hat and trousers shaded with a top-left key light. |
| `title/title-card-classic-128x32.png` | 128x32 | Choose-world title typography: CLASSIC / NEW YORK CITY. No frame, no // or number marks. |
| `title/wordmark-smugglerwars-stacked.png` | 116x38 | Wordmark, stacked SMUGGLER / WARS variant. |
| `title/wordmark-smugglerwars.png` | 174x18 | SMUGGLERWARS wordmark, single line (title/name-entry screen). Original lettering. |
| `ui/button-9slice-24.png` | 24x24 | 9-slice button, normal (2px mid border, black fill, ink text). |
| `ui/button-danger-9slice-24.png` | 24x24 | ACCENT: 9-slice destructive button (red border, dark-red fill, red text), e.g. RESET LEADERBOARD. |
| `ui/button-disabled-9slice-24.png` | 24x24 | 9-slice button, disabled (dim border, dim text). |
| `ui/button-pressed-9slice-24.png` | 24x24 | 9-slice button, pressed (bright border, ink fill, black text). |
| `ui/button-primary-9slice-24.png` | 24x24 | 9-slice button, primary/selected (bright border, mid fill, black text). |
| `ui/header-bar-24x8.png` | 24x8 | Header bar: left cap | middle (stretch/repeat) | right cap with // slashes. 8 tall, black text. |
| `ui/header-bar-alert-24x8.png` | 24x8 | ACCENT: red header bar for the encounter screen. |
| `ui/panel-9slice-24.png` | 24x24 | 9-slice panel: 3x3 tiles of 8x8 (border-image slice 8). Corner brackets + line, black fill. |
