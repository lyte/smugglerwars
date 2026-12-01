"""Writes art/startrek/README.md and manifest.json."""
import os, json
from PIL import Image
from common import ROOT
P={
 'map/velshara-map-160x146.png':"Vel'Shara city map with area labels: six districts split by the Grand, West and East canals, the sea to the east; bridges, skiffs, freighters and one landmark per district (bazaar dome, Syndicate spire, cranes and piers, canopy trees and glow-path, fountain plaza, bathhouse and pools). Show at 2x (320x292). Water/background transparent.",
 'map/velshara-map-nolabels-160x146.png':'Same map without labels (travel screen, or if you render labels in code).',
 'map/areas.json':'Area ids, names, bbox, label position, marker anchor (top-left of an 8x8 marker), home/shop flags.',
 'manifest.json':'Machine-readable list: tier order of items, gear and packs with their file names and in-game names.',
 'preview-startrek.png':'Overview: all 11 mockups at 1x plus enlarged asset sheet.',
}
D={
 'map/masks/':'Tap hit-test mask for one area: opaque pixel = inside area. Same 160x146 frame as the map; masks never overlap or touch.',
 'map/highlight/':'Selected-area overlay (peach outer edge + orange inner edge). Composite over the map when the area is tapped.',
 'markers/marker-you-are-here':'Marker: current location (pin). Place at areas.json marker_xy.',
 'markers/marker-home':'Marker: home area (bank + moneylender). Old Quarter.',
 'markers/marker-shop':'Marker: gear shop. Jade Bazaar.',
 'icons/items/':'Item icon (price rows, buy/sell dialog). See tier order below.',
 'icons/gear/':'Gear icon (shop, inventory, encounter weapon line).',
 'icons/packs/':'Carry-upgrade icon. See tier order below.',
 'icons/settings/icon-coffee':'Buy me a Coffee button icon.',
 'icons/settings/icon-burger':'Buy me Lunch button icon.',
 'icons/settings/icon-music':'Music toggle icon (on/off state).',
 'icons/settings/icon-sfx':'SFX toggle icon (on/off state).',
 'icons/alerts/icon-warning':'ACCENT: orange warning triangle (debt/lender warnings, low health).',
 'icons/alerts/icon-danger':'ACCENT: red skull (encounter danger, died marker on the leaderboard).',
 'icons/alerts/icon-red-alert':'ACCENT: red-alert klaxon (optional encounter/ambush banner icon).',
 'sprites/jorin/jorin-idle':'Jorin Kesh, idle, 3/4 view facing left (encounter panel, day screen). Torn tunic, insignia ripped off. Shaded like the portrait: peach highlights, orange midtones, salmon stubble, lilac rim light.',
 'sprites/jorin/jorin-hurt':'Jorin Kesh, hurt: knocked to one knee, doubled over, eyes shut, sparks from the hit. Same shading as idle, clearly different silhouette.',
 'sprites/jorin/jorin-portrait':'Jorin Kesh noir portrait (choose-world bio, game over). Opaque black background.',
 'sprites/enemy/enforcer-idle':'Orion Syndicate enforcer, idle (faces right, toward the player). Lilac skin with peach highlights and salmon form-shadow.',
 'sprites/enemy/enforcer-attack':'Orion Syndicate enforcer, attack (disruptor raised, flash at the right edge). Same shading as idle, wider stance.',
 'sprites/enemy/enforcer2-idle':'Extra: second enforcer for 1-4 enemy groups. Hand-shaded salmon skin (not a flat recolour) with periwinkle trims, so all seven palette shades stay in play.',
 'ui/panel-9slice':'9-slice LCARS panel: rounded corners, 4px lilac side bar on the left, 2px lines elsewhere, black fill. Slice 8.',
 'ui/panel-alt-9slice':'Same panel in salmon (#CC6666) for the moneylender. Salmon is a normal LCARS frame colour here, not an alert colour.',
 'ui/button-9slice':'Pill button, normal: solid periwinkle, black text.',
 'ui/button-primary':'Pill button, primary/selected: solid orange, black text.',
 'ui/button-pressed':'Pill button, pressed: peach fill with orange rim, black text.',
 'ui/button-disabled':'Pill button, disabled: violet outline, black fill, violet text.',
 'ui/button-danger':'ACCENT: pill button, destructive (red rim, dark-red fill, red text), e.g. RESET LEADERBOARD.',
 'ui/header-bar-alert':'ACCENT: red header bar (encounter / red alert screen).',
 'ui/header-bar':'Header bar: rounded left cap | middle (stretch) | rounded right cap. Mockups use the right cap after the title.',
 'ui/elbow-alert':'ACCENT: red elbow for the red-alert screen.',
 'ui/elbow':'LCARS-style elbow (top-left): 8px top arm joins the header bar, 9px side arm becomes the left rail. Rounded outside, concave inside.',
 'title/title-card':"Choose-world title typography only (no enclosing box): STAR TREK over ORION - VEL'SHARA in original condensed lettering, transparent background.",
 'title/wordmark-smugglerwars.png':'SMUGGLERWARS wordmark, single line, recoloured to this palette. Original lettering (same shapes as Classic).',
 'title/wordmark-smugglerwars-stacked':'Wordmark, stacked SMUGGLER / WARS with LCARS segment rules (name-entry screen).',
 'mockups/':'Screen mockup (1x = 360x640 logical; 3x = 1080x1920 nearest-neighbour).',
}
ITEMS=[('neural-stims','Neural Stims'),('hyposprays','Hyposprays'),('romulan-ale','Romulan Ale'),('dermal-regenerators','Dermal Regenerators'),('cordrazine','Cordrazine'),('ketracel-white','Ketracel-White')]
GEAR=[('uniform','Starfleet uniform (original fleet-style tunic)'),('force-field','Personal force-field'),('transport','Emergency transport'),('phaser','Phaser')]
PACKS=[('pockets','Uniform pockets',100),('away-pack','Away-team pack',150),('satchel','Pattern-buffer satchel',220),('subspace-pouch','Subspace pouch',300)]
manifest={'world':'startrek','label':'Orion','city':"Vel'Shara",'currency_symbol':'◆ (gold-pressed latinum; drawn as a 5x5 diamond glyph in the mockups because VT323 has no ◆)',
 'items':[{'tier':i+1,'id':k,'name':n,'icon':f'icons/items/item-{k}.png'} for i,(k,n) in enumerate(ITEMS)],
 'gear':[{'slot':i,'id':k,'name':n,'icon':f'icons/gear/gear-{k}.png'} for i,(k,n) in enumerate(GEAR)],
 'packs':[{'tier':i,'id':k,'name':n,'capacity':c,'icon':f'icons/packs/pack-{k}.png'} for i,(k,n,c) in enumerate(PACKS)],
 'hero':{'name':'Jorin Kesh','idle':'sprites/jorin/jorin-idle-32.png','hurt':'sprites/jorin/jorin-hurt-32.png','portrait':'sprites/jorin/jorin-portrait-48.png'},
 'enemy':{'name':'Orion Syndicate enforcers','idle':'sprites/enemy/enforcer-idle-32.png','attack':'sprites/enemy/enforcer-attack-32.png','extra':['sprites/enemy/enforcer2-idle-32.png']},
 'map':{'image':'map/velshara-map-160x146.png','nolabels':'map/velshara-map-nolabels-160x146.png','areas':'map/areas.json'},
 'title_card':'title/title-card-startrek-128x32.png'}
json.dump(manifest,open(os.path.join(ROOT,'manifest.json'),'w'),indent=1,ensure_ascii=False)
lines=[]
for d,_,fs in os.walk(ROOT):
    for f in fs:
        rel=os.path.relpath(os.path.join(d,f),ROOT)
        if rel!='README.md': lines.append(rel)
lines.sort()
out=["# SmugglerWars art: Star Trek world (Orion, Vel'Shara)",'',
'By Oracle for futuristicvlad. Phase 2, built on the approved Classic template (same folder structure, sizes and rules).','',
'## Licences','',
'- Game code: MIT (c) 2026 futuristicvlad.',
'- All art in this folder (sprites, icons, maps, UI, wordmark, mockups): CC BY 4.0, credit "futuristicvlad".',
'- Fonts used in mockups: Press Start 2P and VT323, SIL OFL 1.1 (bundle their licence files).',
'- Original art only. The LCARS-style frames (elbows, pill buttons, rails) are drawn from scratch, with no copied LCARS assets, franchise fonts, insignia or logos. The uniform icon uses a plain round pin, not a delta. Names like Orion Syndicate, Romulan Ale and latinum are trademarked; see the brief\'s public-safe rename table before going public.','',
'## Palette','',
'| Role | Hex | Use |','|---|---|---|',
'| bg | `#000000` | background, black text on LCARS bars and buttons |',
'| dim | `#4D3B66` | shadows, water ticks, district fill, disabled |',
'| mid | `#9999FF` | periwinkle: normal buttons, map outlines, secondary text, SELL prices |',
'| ink | `#FF9900` | LCARS orange: elbows, header, primary buttons, labels, main text |',
'| hi | `#FFCC99` | peach: values, BUY prices, highlights, skin |',
'| acc | `#CC99CC` | lilac: panels, rail segments, tertiary text |',
'| alt | `#CC6666` | salmon: rail segments, moneylender panel, shading. Kept as a normal frame colour (the brief uses it in LCARS frames), so it is not the alert red |',
'| **red** (accent) | `#FF3322` | danger: red-alert header and elbow, encounter text, damage, low HP, deaths, losses, destructive buttons |',
'| **orange** (accent) | `#FF6611` | warning: high BUY/SELL prices (top 20% of the tier range, plus a small up-arrow), debt and lender warnings, low-health hints. Hotter and redder than the `#FF9900` ink, so high prices are drawn against peach/periwinkle normal prices |',
'| **dark red** (accent) | `#5C1410` | fills behind red: empty part of the HP bar, danger-button fill, warning-triangle base |','',
'Accent rules: outside alerts, warnings and high prices, use only the seven world colours. Use an accent for a single word, value or bar at a time, never for big areas, and never in maps, sprites or ordinary icons. `validate.py` fails any PNG that uses an accent outside `mockups/`, `preview-startrek.png`, `icons/alerts/`, `ui/button-danger-*` and `ui/*-alert-*`.','',
'## LCARS framing','',
'- Every screen has an orange **elbow** (`ui/elbow-16x16.png` at 2x, at x=4,y=8) that runs into the **header bar**. The screen title sits in the black gap before a rounded end cap, and a short code (for example `03-D07`) is printed in black inside the bar.',
'- A **left rail** 18px wide (x=4..21) of coloured segments with 4px black gaps and two-digit codes runs down to a rounded foot. Content sits in the column x=28..352 (324px).',
'- **Buttons are pills**. Each 9-slice corner is a radius-8 quarter circle inside its 8x8 tile, so a button 32px tall at 2x is a perfect pill and taller ones get straight sides. The slice is still **8px** (CSS `border-image-slice: 8`; at 2x use `border-image-width: 16px`).',
'- **Panels** have rounded corners and a thick lilac bar on the left. The label sits in a notch in the top line.',
'- The red-alert screen (encounter) swaps the elbow and header to the red accent versions and the rail\'s orange segments to salmon.','',
'## Rules all files follow','',
'- Palette only (see Palette), plus fully transparent (alpha 0). No anti-aliasing, no partial alpha.',
'- Scale by whole numbers only with `image-rendering: pixelated` (2x in the mockups; 3x export = 1080x1920).',
'- Mockup text uses Press Start 2P 8/16px (titles, labels) and VT323 20px (body), both SIL OFL 1.1, self-host them in the game. The latinum mark ◆ is drawn as a small diamond glyph because VT323 has no ◆.',
"- Drop-in path for the game: copy this folder to `static/art/startrek/`. Tier order and in-game names are in `manifest.json`.",
'- Sources (Python/PIL, hand-authored pixel grids) live in `/workspace/smugglerwars/art-src/startrek/`. `rebuild.sh` regenerates everything and runs `validate.py`, which reads its own `validate_config.py`. The Classic validator is untouched.','',
'## Tier order','',
'| Tier | Item | File |','|---|---|---|']+[f'| T{i+1} | {n} | `icons/items/item-{k}.png` |' for i,(k,n) in enumerate(ITEMS)]+['',
'| Slot | Gear | File |','|---|---|---|']+[f'| {i} | {n} | `icons/gear/gear-{k}.png` |' for i,(k,n) in enumerate(GEAR)]+['',
'| Tier | Pack | Capacity | File |','|---|---|---|---|']+[f'| {i} | {n} | {c} | `icons/packs/pack-{k}.png` |' for i,(k,n,c) in enumerate(PACKS)]+['',
'## High-price up-arrow','',
'Not a separate PNG. An inline 5x3 glyph in art-src/startrek/mockups.py (GLYPH up: rows ..h.. / .hhh. / hhhhh). On the map screen it is drawn at 2x (10x6 px on the 360x640 mockup) in warning orange #FF6611, at x=178 (CX+150), y=row_top+12, between the item name and the BUY price. It appears only when the buy price is in the top 20% of that items tier range (p >= lo + 0.8*(hi-lo)); the BUY and SELL figures are also tinted warning orange in that case.','',
'## Map hit-testing','',
"`map/masks/mask-<area>.png` are 160x146 like the map (areas never overlap or touch; canals separate them). On tap, convert to map pixel coords `(floor(x/scale), floor(y/scale))` and test alpha in each mask. Draw `map/highlight/highlight-<area>.png` over the map for the selected area, and place 8x8 markers at `marker_xy` from `map/areas.json`. Area ids: jade-bazaar (shop), syndicate-spire, spice-docks, undergrove, old-quarter (home), emerald-baths.",'',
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
