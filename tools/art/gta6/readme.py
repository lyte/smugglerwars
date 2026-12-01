import os, json
from PIL import Image
from common import ROOT
P={
 'map/vice-map-160x146.png':'Vice City map with area labels: Little Havana street grid with Calle Ocho, palms and a domino park; Downtown towers, arena and bayfront boulevard; Starfish Island mansions with pools; Vice Port container yards, warehouses, gantry cranes and cruise ships; Vice Beach city strip, Ocean Drive deco hotels, palms, lifeguard huts, sand and surf. Three causeways plus river/canal bridges. Water texture (plum dashes, teal glints, teal ocean swell). Show at 2x (320x292). Water/background transparent.',
 'map/vice-map-nolabels-160x146.png':'Same map without labels (travel screen, or if you render labels in code).',
 'map/areas.json':'Area ids, names, bbox, label position, marker anchor (top-left of an 8x8 marker), home/shop flags.',
 'manifest.json':'Machine-readable list: tier order of items, gear and packs with their file names and in-game names.',
}
D={
 'map/masks/':'Tap hit-test mask for one area: opaque pixel = inside area. Same 160x146 frame as the map; masks never overlap or touch.',
 'map/highlight/':'Selected-area overlay (cream outer + teal inner outline). Composite over the map when the area is tapped.',
 'markers/marker-you-are-here':'Marker: current location (teal pin with night outline). Place at areas.json marker_xy.',
 'markers/marker-home':'Marker: home area (Tio Beto + Leonida Savings). Little Havana.',
 'markers/marker-shop':'Marker: gear shop (mansion garage). Starfish Island.',
 'icons/items/':'Item icon (price rows, buy/sell dialog). Tier order: bars, weed, ket, molly, lean, coke.',
 'icons/gear/':'Gear icon (shop, inventory, encounter weapon line): e-bike, smoke bomb, pistol, machine gun.',
 'icons/packs/':'Carry-upgrade icon: fanny pack 100 (pack-pockets), backpack 150, gym duffel 220, rolling cooler 300.',
 'icons/settings/icon-coffee':'Buy me a Coffee button icon.',
 'icons/settings/icon-burger':'Buy me Lunch button icon.',
 'icons/settings/icon-music':'Music toggle icon (on/off state).',
 'icons/settings/icon-sfx':'SFX toggle icon (on/off state).',
 'icons/alerts/icon-warning':'ACCENT: orange warning triangle (debt/loan-shark warnings, low health).',
 'icons/alerts/icon-danger':'ACCENT: red skull (encounter danger, died marker).',
 'sprites/miguel/miguel-idle':'Miguel Caminos (Lucia\'s cousin), idle: tank top, gold chain, board shorts. Portrait lighting: peach key from the left, plum midtones, teal cool rim on the right, pink only as a minor hair bounce.',
 'sprites/miguel/miguel-hurt':'Miguel hurt: recoils, eyes shut, hand to head, other arm clutching side, knee buckled, impact burst. Same lighting as idle; silhouette clearly different.',
 'sprites/miguel/miguel-portrait':'Miguel 48x48 portrait (choose-world bio, game over). Opaque night background. Peach key light, plum midtones, teal cool fill on the shadow side, pink only as a minor bounce.',
 'sprites/enemy/vcpd-idle':'VCPD officer, idle (peaked cap, mirrored aviators, teal short-sleeve shirt, hand by holster). Same portrait lighting as Miguel: peach key, plum folds, teal rim, no pink outlines.',
 'sprites/enemy/vcpd-attack':'VCPD officer, attack (pistol aimed right toward the player, muzzle flash at the right edge). Same lighting as idle.',
 'sprites/enemy/vcpd-partner':'Extra: partner officer (cream shirt) for 1-4 enemy groups. Cream key, peach folds, 1px teal rim.',
 'ui/panel-9slice':'9-slice panel: 3x3 tiles of 8x8 (border-image slice 8). Teal neon line + plum inner line, small rounded corner, cream corner tick.',
 'ui/button-9slice':'9-slice button, normal (2px teal border, night fill, peach text).',
 'ui/button-primary':'9-slice button, primary/selected (cream border, teal fill with peach shine row, night text).',
 'ui/button-pressed':'9-slice button, pressed (cream border, peach fill, night text).',
 'ui/button-disabled':'9-slice button, disabled (plum border, plum text).',
 'ui/button-danger':'ACCENT: 9-slice destructive button (red border, dark-red fill, red text), e.g. RESET LEADERBOARD.',
 'ui/header-bar-alert':'ACCENT: red header bar for the encounter screen.',
 'ui/header-bar':'Header bar: left cap | middle (stretch/repeat) | right cap with speed slashes. Cream into teal bands, night text.',
 'title/title-card':'Choose-world logo: VICE CITY lettering (cream > peach > pink, the one place pink still leads) over a small sun, two palms and a short teal horizon. No enclosing box. LEONIDA subtitle. Original lettering (no Rockstar logo or title-card lettering).',
 'title/wordmark-smugglerwars.png':'SMUGGLERWARS wordmark, single line, cream > peach > teal fill with teal/plum extrusion. Original lettering.',
 'title/wordmark-smugglerwars-stacked':'Wordmark, stacked SMUGGLER / WARS variant.',
 'mockups/':'Screen mockup (1x = 360x640 logical; 3x = 1080x1920 nearest-neighbour).',
 'preview-gta6.png':'Overview: all 11 mockups at 1x plus enlarged asset sheet.',
}

ITEMS=[('bars','Bars'),('weed','Weed'),('ket','Ket'),('molly','Molly'),('lean','Lean'),('coke','Coke')]
GEAR=[('ebike','E-bike'),('smokebomb','Smoke bomb'),('pistol','Pistol'),('mgun','Machine gun')]
PACKS=[('pockets','Fanny pack',100),('backpack','Backpack',150),('duffel','Gym duffel',220),('cooler','Rolling cooler',300)]
manifest={'world':'gta6','label':'Vice City','city':'Vice City, Leonida','currency_symbol':'$',
 'items':[{'tier':i+1,'id':k,'name':n,'icon':f'icons/items/item-{k}.png'} for i,(k,n) in enumerate(ITEMS)],
 'gear':[{'slot':i,'id':k,'name':n,'icon':f'icons/gear/gear-{k}.png'} for i,(k,n) in enumerate(GEAR)],
 'packs':[{'tier':i,'id':k,'name':n,'capacity':c,'icon':f'icons/packs/pack-{k}.png'} for i,(k,n,c) in enumerate(PACKS)],
 'hero':{'name':'Miguel Caminos','idle':'sprites/miguel/miguel-idle-32.png','hurt':'sprites/miguel/miguel-hurt-32.png','portrait':'sprites/miguel/miguel-portrait-48.png'},
 'enemy':{'name':'VCPD patrols','idle':'sprites/enemy/vcpd-idle-32.png','attack':'sprites/enemy/vcpd-attack-32.png','extra':['sprites/enemy/vcpd-partner-idle-32.png']},
 'map':{'image':'map/vice-map-160x146.png','nolabels':'map/vice-map-nolabels-160x146.png','areas':'map/areas.json'},
 'title_card':'title/title-card-gta6-128x32.png'}
json.dump(manifest,open(os.path.join(ROOT,'manifest.json'),'w'),indent=1,ensure_ascii=False)

lines=sorted(os.path.relpath(os.path.join(d,f),ROOT) for d,_,fs in os.walk(ROOT) for f in fs if f!='README.md')
out=['# SmugglerWars art: GTA6 world, Vice City (Phase 2)','',
'By Oracle for futuristicvlad. Same structure, sizes and naming as `art/classic/`, so it drops into `static/art/gta6/`. Tier order and in-game names are in `manifest.json`.','',
'## Licences','',
'- Game code: MIT (c) 2026 futuristicvlad.',
'- All art in this folder (sprites, icons, maps, UI, wordmark, mockups): CC BY 4.0, credit "futuristicvlad".',
'- Fonts used in mockups: Press Start 2P and VT323, SIL OFL 1.1 (bundle their licence files).',
'- All art is original. No Rockstar/GTA logos, title-card lettering, traced sprites or maps. Names (Vice City, Leonida, Lucia, VCPD) are placeholders per the brief\'s rename plan.','',
'## Palette (Vice sunrise)','',
'| Role | Code | Hex | Use |','|---|---|---|---|',
'| bg | k | `#1B0B2E` | night purple background, outlines, text on bright fills |',
'| dim | d | `#5B1F5E` | plum: land fill, water dashes, disabled, dotted rules |',
'| mid | m | `#FF5FA2` | sunrise pink, **minor accent only**: Vice City logo lettering, a little neon and bounce light. Not used for panels, buttons, headers, map outlines or body text |',
'| ink | g | `#FFB36B` | peach: main text and art, skin |',
'| hi | h | `#FFE3A3` | cream/gold: highlights, values, selected borders, sand |',
'| teal | t | `#3FD6C6` | dominant UI chrome: panel and button borders, primary-button fill, header bar, map coastlines and bridges, secondary text, neon, water |',
'| **red** (alert accent) | r | `#F01E2C` | danger: encounter header/text, damage, low HP, deaths, losses, destructive buttons, police light |',
'| **orange** (alert accent) | o | `#FF7610` | warning: high BUY/SELL prices (top 20% of the item tier range, plus a small up-arrow), debt and loan-shark warnings, low-health hints, price spikes in news |',
'| **dark red** (alert accent) | x | `#5C0814` | fills behind red: empty part of an HP bar, danger-button fill, alert header shade |','',
'Colour balance: teal carries the frames, buttons, headers, map outlines and secondary text. Pink is a minor accent and is kept on the Vice City logo. Palette hex values are unchanged. Alert reds and oranges stay alerts-only.','',
'Why these alert accents: the world palette already has a hot pink (#FF5FA2, hue ~335) and a peach (#FFB36B, light, low saturation). The alert red is a pure, fully saturated red (hue ~356) and the orange is a deep saturated orange (hue ~26, much darker than peach), so neither can be mistaken for the ordinary UI colours. Dark red is redder and darker than plum.','',
'Accent rules: everything uses the six world colours unless it is an alert, a warning or a high price. High prices also get a small orange up-arrow (same behaviour as the Star Trek/Orion set; there is no down-arrow). Use accents for a single word, value or bar at a time, never for big areas, and never in maps, sprites or ordinary icons. `art-src/gta6/validate.py` fails any PNG that uses an accent outside `mockups/`, `preview-gta6.png`, `icons/alerts/`, `ui/button-danger-*` and `ui/header-bar-alert-*`.','',
'## Buttons','',
'All button 9-slices (normal, primary, pressed, disabled, danger) have a ~4px rounded corner with a 2px stroke inside the 8x8 corner tiles, same as Classic: CSS `border-image-slice: 8`; at 2x use `border-image-width: 16px`. Primary and pressed add a 1px shine row under the top edge.','',
'## Rules all files follow','',
'- Palette only (see Palette), plus fully transparent (alpha 0). No anti-aliasing, no partial alpha.',
'- Scale by whole numbers only with `image-rendering: pixelated` (2x in the mockups; 3x export = 1080x1920).',
'- Mockup text uses Press Start 2P 8/16px and VT323 20px, both SIL OFL 1.1, rendered without anti-aliasing.',
'- Sources (Python/PIL, hand-authored pixel grids) live in `/workspace/smugglerwars/art-src/gta6/`; `rebuild.sh` regenerates everything and runs `validate.py`. The portrait starts from `concepts/miguel-portrait-concept.jpg` (generated concept), box-downscaled, mapped to the palette (mid skin as peach, pink only for real magenta light), despeckled and hand-shaded (eyes, brows, nose, mouth, ear, chain, teal cool fill).','',
'- A half-size contact sheet is written to `/workspace/smugglerwars/previews-small/preview-gta6-half.png` (nearest-neighbour 1/2). Tier order and in-game names are in `manifest.json`.','',
'## Map hit-testing','',
'`map/masks/mask-<area>.png` are 160x146 like the map (areas never overlap or touch; causeways and bridges belong to no area). On tap, convert to map pixel coords `(floor(x/scale), floor(y/scale))` and test alpha in each mask. Draw `map/highlight/highlight-<area>.png` over the map for the selected area, and place 8x8 markers at `marker_xy` from `map/areas.json`. Area ids: havana (home), downtown, starfish (shop), port, beach. The brief lists exactly these 5 areas for Vice City.','',
'## Files','','| File | Size (px) | Purpose |','|---|---|---|']
for rel in lines:
    p=os.path.join(ROOT,rel)
    size=('%dx%d'%Image.open(p).size) if rel.endswith('.png') else '-'
    purpose=P.get(rel)
    if purpose is None:
        for k,v in D.items():
            if rel.startswith(k): purpose=v; break
    out.append(f'| `{rel}` | {size} | {purpose or ""} |')
open(os.path.join(ROOT,'README.md'),'w').write('\n'.join(out)+'\n')
print('README rows',len(lines))
