# SmugglerWars art: GTA6 world, Vice City (Phase 2)

By Oracle for futuristicvlad. Same structure, sizes and naming as `art/classic/`, so it drops into `static/art/gta6/`. Tier order and in-game names are in `manifest.json`.

## Licences

- Game code: MIT (c) 2026 futuristicvlad.
- All art in this folder (sprites, icons, maps, UI, wordmark, mockups): CC BY 4.0, credit "futuristicvlad".
- Fonts used in mockups: Press Start 2P and VT323, SIL OFL 1.1 (bundle their licence files).
- All art is original. No Rockstar/GTA logos, title-card lettering, traced sprites or maps. Names (Vice City, Leonida, Lucia, VCPD) are placeholders per the brief's rename plan.

## Palette (Vice sunrise)

| Role | Code | Hex | Use |
|---|---|---|---|
| bg | k | `#1B0B2E` | night purple background, outlines, text on bright fills |
| dim | d | `#5B1F5E` | plum: land fill, water dashes, disabled, dotted rules |
| mid | m | `#FF5FA2` | sunrise pink, **minor accent only**: Vice City logo lettering, a little neon and bounce light. Not used for panels, buttons, headers, map outlines or body text |
| ink | g | `#FFB36B` | peach: main text and art, skin |
| hi | h | `#FFE3A3` | cream/gold: highlights, values, selected borders, sand |
| teal | t | `#3FD6C6` | dominant UI chrome: panel and button borders, primary-button fill, header bar, map coastlines and bridges, secondary text, neon, water |
| **red** (alert accent) | r | `#F01E2C` | danger: encounter header/text, damage, low HP, deaths, losses, destructive buttons, police light |
| **orange** (alert accent) | o | `#FF7610` | warning: high BUY/SELL prices (top 20% of the item tier range, plus a small up-arrow), debt and loan-shark warnings, low-health hints, price spikes in news |
| **dark red** (alert accent) | x | `#5C0814` | fills behind red: empty part of an HP bar, danger-button fill, alert header shade |

Colour balance: teal carries the frames, buttons, headers, map outlines and secondary text. Pink is a minor accent and is kept on the Vice City logo. Palette hex values are unchanged. Alert reds and oranges stay alerts-only.

Why these alert accents: the world palette already has a hot pink (#FF5FA2, hue ~335) and a peach (#FFB36B, light, low saturation). The alert red is a pure, fully saturated red (hue ~356) and the orange is a deep saturated orange (hue ~26, much darker than peach), so neither can be mistaken for the ordinary UI colours. Dark red is redder and darker than plum.

Accent rules: everything uses the six world colours unless it is an alert, a warning or a high price. High prices also get a small orange up-arrow (same behaviour as the Star Trek/Orion set; there is no down-arrow). Use accents for a single word, value or bar at a time, never for big areas, and never in maps, sprites or ordinary icons. `art-src/gta6/validate.py` fails any PNG that uses an accent outside `mockups/`, `preview-gta6.png`, `icons/alerts/`, `ui/button-danger-*` and `ui/header-bar-alert-*`.

## Buttons

All button 9-slices (normal, primary, pressed, disabled, danger) have a ~4px rounded corner with a 2px stroke inside the 8x8 corner tiles, same as Classic: CSS `border-image-slice: 8`; at 2x use `border-image-width: 16px`. Primary and pressed add a 1px shine row under the top edge.

## Rules all files follow

- Palette only (see Palette), plus fully transparent (alpha 0). No anti-aliasing, no partial alpha.
- Scale by whole numbers only with `image-rendering: pixelated` (2x in the mockups; 3x export = 1080x1920).
- Mockup text uses Press Start 2P 8/16px and VT323 20px, both SIL OFL 1.1, rendered without anti-aliasing.
- Sources (Python/PIL, hand-authored pixel grids) live in `/workspace/smugglerwars/art-src/gta6/`; `rebuild.sh` regenerates everything and runs `validate.py`. Miguel's 48px portrait and 32px idle/hurt faces keep the first Phase 2 facial structure (eyes, nose, mouth, jaw). The exact 48px original was recovered from the 8x preview `/tmp/gta6_portrait_d.png` and is stored as `concepts/miguel-portrait-phase2-original-48.png`. Extra shading is applied on top of those locked pixels: peach key light, plum midtones, a 1px teal cool rim on the right silhouette, and pink only as a minor bounce on the left shoulder and hair. The 32px head is the original `miguel_head` with the same lighting on top (brows and eyes are never overwritten). The earlier generated concept `concepts/miguel-portrait-concept.jpg` is the source the first Phase 2 portrait was quantised from.

- A half-size contact sheet is written to `/workspace/smugglerwars/previews-small/preview-gta6-half.png` (nearest-neighbour 1/2). Tier order and in-game names are in `manifest.json`.

## Map hit-testing

`map/masks/mask-<area>.png` are 160x146 like the map (areas never overlap or touch; causeways and bridges belong to no area). On tap, convert to map pixel coords `(floor(x/scale), floor(y/scale))` and test alpha in each mask. Draw `map/highlight/highlight-<area>.png` over the map for the selected area, and place 8x8 markers at `marker_xy` from `map/areas.json`. Area ids: havana (home), downtown, starfish (shop), port, beach. The brief lists exactly these 5 areas for Vice City.

## Files

| File | Size (px) | Purpose |
|---|---|---|
| `icons/alerts/icon-danger.png` | 16x16 | ACCENT: red skull (encounter danger, died marker). |
| `icons/alerts/icon-warning.png` | 16x16 | ACCENT: orange warning triangle (debt/loan-shark warnings, low health). |
| `icons/gear/gear-ebike.png` | 16x16 | Gear icon (shop, inventory, encounter weapon line): e-bike, smoke bomb, pistol, machine gun. |
| `icons/gear/gear-mgun.png` | 16x16 | Gear icon (shop, inventory, encounter weapon line): e-bike, smoke bomb, pistol, machine gun. |
| `icons/gear/gear-pistol.png` | 16x16 | Gear icon (shop, inventory, encounter weapon line): e-bike, smoke bomb, pistol, machine gun. |
| `icons/gear/gear-smokebomb.png` | 16x16 | Gear icon (shop, inventory, encounter weapon line): e-bike, smoke bomb, pistol, machine gun. |
| `icons/items/item-bars.png` | 16x16 | Item icon (price rows, buy/sell dialog). Tier order: bars, weed, ket, molly, lean, coke. |
| `icons/items/item-coke.png` | 16x16 | Item icon (price rows, buy/sell dialog). Tier order: bars, weed, ket, molly, lean, coke. |
| `icons/items/item-ket.png` | 16x16 | Item icon (price rows, buy/sell dialog). Tier order: bars, weed, ket, molly, lean, coke. |
| `icons/items/item-lean.png` | 16x16 | Item icon (price rows, buy/sell dialog). Tier order: bars, weed, ket, molly, lean, coke. |
| `icons/items/item-molly.png` | 16x16 | Item icon (price rows, buy/sell dialog). Tier order: bars, weed, ket, molly, lean, coke. |
| `icons/items/item-weed.png` | 16x16 | Item icon (price rows, buy/sell dialog). Tier order: bars, weed, ket, molly, lean, coke. |
| `icons/packs/pack-backpack.png` | 16x16 | Carry-upgrade icon: fanny pack 100 (pack-pockets), backpack 150, gym duffel 220, rolling cooler 300. |
| `icons/packs/pack-cooler.png` | 16x16 | Carry-upgrade icon: fanny pack 100 (pack-pockets), backpack 150, gym duffel 220, rolling cooler 300. |
| `icons/packs/pack-duffel.png` | 16x16 | Carry-upgrade icon: fanny pack 100 (pack-pockets), backpack 150, gym duffel 220, rolling cooler 300. |
| `icons/packs/pack-pockets.png` | 16x16 | Carry-upgrade icon: fanny pack 100 (pack-pockets), backpack 150, gym duffel 220, rolling cooler 300. |
| `icons/settings/icon-burger.png` | 16x16 | Buy me Lunch button icon. |
| `icons/settings/icon-coffee.png` | 16x16 | Buy me a Coffee button icon. |
| `icons/settings/icon-music-off.png` | 16x16 | Music toggle icon (on/off state). |
| `icons/settings/icon-music-on.png` | 16x16 | Music toggle icon (on/off state). |
| `icons/settings/icon-sfx-off.png` | 16x16 | SFX toggle icon (on/off state). |
| `icons/settings/icon-sfx-on.png` | 16x16 | SFX toggle icon (on/off state). |
| `manifest.json` | - | Machine-readable list: tier order of items, gear and packs with their file names and in-game names. |
| `map/areas.json` | - | Area ids, names, bbox, label position, marker anchor (top-left of an 8x8 marker), home/shop flags. |
| `map/highlight/highlight-beach.png` | 160x146 | Selected-area overlay (cream outer + teal inner outline). Composite over the map when the area is tapped. |
| `map/highlight/highlight-downtown.png` | 160x146 | Selected-area overlay (cream outer + teal inner outline). Composite over the map when the area is tapped. |
| `map/highlight/highlight-havana.png` | 160x146 | Selected-area overlay (cream outer + teal inner outline). Composite over the map when the area is tapped. |
| `map/highlight/highlight-port.png` | 160x146 | Selected-area overlay (cream outer + teal inner outline). Composite over the map when the area is tapped. |
| `map/highlight/highlight-starfish.png` | 160x146 | Selected-area overlay (cream outer + teal inner outline). Composite over the map when the area is tapped. |
| `map/masks/mask-beach.png` | 160x146 | Tap hit-test mask for one area: opaque pixel = inside area. Same 160x146 frame as the map; masks never overlap or touch. |
| `map/masks/mask-downtown.png` | 160x146 | Tap hit-test mask for one area: opaque pixel = inside area. Same 160x146 frame as the map; masks never overlap or touch. |
| `map/masks/mask-havana.png` | 160x146 | Tap hit-test mask for one area: opaque pixel = inside area. Same 160x146 frame as the map; masks never overlap or touch. |
| `map/masks/mask-port.png` | 160x146 | Tap hit-test mask for one area: opaque pixel = inside area. Same 160x146 frame as the map; masks never overlap or touch. |
| `map/masks/mask-starfish.png` | 160x146 | Tap hit-test mask for one area: opaque pixel = inside area. Same 160x146 frame as the map; masks never overlap or touch. |
| `map/vice-map-160x146.png` | 160x146 | Vice City map with area labels: Little Havana street grid with Calle Ocho, palms and a domino park; Downtown towers, arena and bayfront boulevard; Starfish Island mansions with pools; Vice Port container yards, warehouses, gantry cranes and cruise ships; Vice Beach city strip, Ocean Drive deco hotels, palms, lifeguard huts, sand and surf. Three causeways plus river/canal bridges. Water texture (plum dashes, teal glints, teal ocean swell). Show at 2x (320x292). Water/background transparent. |
| `map/vice-map-nolabels-160x146.png` | 160x146 | Same map without labels (travel screen, or if you render labels in code). |
| `markers/marker-home.png` | 8x8 | Marker: home area (Tio Beto + Leonida Savings). Little Havana. |
| `markers/marker-shop.png` | 8x8 | Marker: gear shop (mansion garage). Starfish Island. |
| `markers/marker-you-are-here.png` | 8x8 | Marker: current location (teal pin with night outline). Place at areas.json marker_xy. |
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
| `preview-gta6.png` | 2328x3344 | Overview: all 11 mockups at 1x plus enlarged asset sheet. |
| `sprites/enemy/vcpd-attack-32.png` | 32x32 | VCPD officer, attack (pistol aimed right toward the player, muzzle flash at the right edge). Same lighting as idle. |
| `sprites/enemy/vcpd-idle-32.png` | 32x32 | VCPD officer, idle (peaked cap, mirrored aviators, teal short-sleeve shirt, hand by holster). Same portrait lighting as Miguel: peach key, plum folds, teal rim, no pink outlines. |
| `sprites/enemy/vcpd-partner-idle-32.png` | 32x32 | Extra: partner officer (cream shirt) for 1-4 enemy groups. Cream key, peach folds, 1px teal rim. |
| `sprites/miguel/miguel-hurt-32.png` | 32x32 | Miguel hurt: recoils, eyes shut, hand to head, other arm clutching side, knee buckled, impact burst. Same lighting as idle; silhouette clearly different. |
| `sprites/miguel/miguel-idle-32.png` | 32x32 | Miguel Caminos (Lucia's cousin), idle: tank top, gold chain, board shorts. Portrait lighting: peach key from the left, plum midtones, teal cool rim on the right, pink only as a minor hair bounce. |
| `sprites/miguel/miguel-portrait-48.png` | 48x48 | Miguel 48x48 portrait (choose-world bio, game over). First Phase 2 facial structure (eyes, nose, mouth, jaw) with peach key, plum midtones, teal cool rim, and pink only as a minor bounce. Opaque night background. |
| `title/title-card-gta6-128x32.png` | 128x32 | Choose-world logo: VICE CITY lettering (cream > peach > pink, the one place pink still leads) over a small sun, two palms and a short teal horizon. No enclosing box. LEONIDA subtitle. Original lettering (no Rockstar logo or title-card lettering). |
| `title/wordmark-smugglerwars-stacked.png` | 116x38 | Wordmark, stacked SMUGGLER / WARS variant. |
| `title/wordmark-smugglerwars.png` | 174x18 | SMUGGLERWARS wordmark, single line, cream > peach > teal fill with teal/plum extrusion. Original lettering. |
| `ui/button-9slice-24.png` | 24x24 | 9-slice button, normal (2px teal border, night fill, peach text). |
| `ui/button-danger-9slice-24.png` | 24x24 | ACCENT: 9-slice destructive button (red border, dark-red fill, red text), e.g. RESET LEADERBOARD. |
| `ui/button-disabled-9slice-24.png` | 24x24 | 9-slice button, disabled (plum border, plum text). |
| `ui/button-pressed-9slice-24.png` | 24x24 | 9-slice button, pressed (cream border, peach fill, night text). |
| `ui/button-primary-9slice-24.png` | 24x24 | 9-slice button, primary/selected (cream border, teal fill with peach shine row, night text). |
| `ui/header-bar-24x8.png` | 24x8 | Header bar: left cap | middle (stretch/repeat) | right cap with speed slashes. Cream into teal bands, night text. |
| `ui/header-bar-alert-24x8.png` | 24x8 | ACCENT: red header bar for the encounter screen. |
| `ui/panel-9slice-24.png` | 24x24 | 9-slice panel: 3x3 tiles of 8x8 (border-image slice 8). Teal neon line + plum inner line, small rounded corner, cream corner tick. |
