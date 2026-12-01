import os, json
from PIL import Image
ROOT='/workspace/smugglerwars/art/classic'
P={
 'map/nyc-map-160x146.png':'City map with area labels: street grid, building blocks, parks (Central, Prospect, Flushing Meadows, Van Cortlandt, Greenbelt), bridges (Brooklyn, Williamsburg, Queensboro, RFK, GWB, Verrazzano), water texture. Show at 2x (320x292). Water/background transparent.',
 'map/nyc-map-nolabels-160x146.png':'Same map without labels (travel screen, or if you render labels in code).',
 'map/areas.json':'Area ids, names, bbox, label position, marker anchor (top-left of an 8x8 marker), home/shop flags.',
}
D={
 'map/masks/':'Tap hit-test mask for one area: opaque pixel = inside area. Same 160x110 frame as the map; masks never overlap.',
 'map/highlight/':'Selected-area overlay (2px bright outline). Composite over the map when the area is tapped.',
 'markers/marker-you-are-here':'Marker: current location (pin). Place at areas.json marker_xy.',
 'markers/marker-home':'Marker: home area (bank + loan shark). The Bronx.',
 'markers/marker-shop':'Marker: gear shop. Queens.',
 'icons/items/':'Item icon (price rows, buy/sell dialog). Tier order: ludes, speed, weed, acid, heroin, cocaine.',
 'icons/gear/':'Gear icon (shop, inventory, encounter weapon line).',
 'icons/packs/':'Carry-upgrade icon: pockets 100, backpack 150, duffel 220, cart 300.',
 'icons/settings/icon-coffee':'Buy me a Coffee button icon.',
 'icons/settings/icon-burger':'Buy me Lunch button icon.',
 'icons/settings/icon-music':'Music toggle icon (on/off state).',
 'icons/settings/icon-sfx':'SFX toggle icon (on/off state).',
 'sprites/dez/dez-idle':'Dez Mercer, idle pose (encounter panel, day screen). Shaded with all five world greens (top-left key light).',
 'sprites/dez/dez-hurt':'Dez Mercer, hurt pose (when hit): doubled over, clutching his gut. Same lighting as idle, clearly different silhouette.',
 'sprites/dez/dez-portrait':'Dez Mercer noir portrait (choose-world bio, game over). Opaque black background. Uses all five world greens for shading (luminance bands + hand-tuned eyes and mouth).',
 'sprites/enemy/kowalski-idle':'Detective Kowalski (NYPD/DEA), idle. Coat, hat and trousers shaded with a top-left key light.',
 'sprites/enemy/kowalski-attack':'Detective Kowalski, attack: gun drawn and aimed RIGHT, muzzle flash at the right edge. Same lighting as idle.',
 'sprites/enemy/deputy-idle':'Extra: darker deputy (Kowalski recolour, one shade down) for the 1-4 enemy groups.',
 'ui/panel-9slice':'9-slice panel: 3x3 tiles of 8x8 (border-image slice 8). Corner brackets + line, black fill.',
 'ui/button-9slice':'9-slice button, normal (2px mid border, black fill, ink text).',
 'ui/button-primary':'9-slice button, primary/selected (bright border, mid fill, black text).',
 'ui/button-pressed':'9-slice button, pressed (bright border, ink fill, black text).',
 'ui/button-disabled':'9-slice button, disabled (dim border, dim text).',
 'icons/alerts/icon-warning':'ACCENT: orange warning triangle (debt/loan-shark warnings, low health).',
 'icons/alerts/icon-danger':'ACCENT: red skull (encounter danger, died marker).',
 'ui/button-danger':'ACCENT: 9-slice destructive button (red border, dark-red fill, red text), e.g. RESET LEADERBOARD.',
 'ui/header-bar-alert':'ACCENT: red header bar for the encounter screen.',
 'ui/header-bar':'Header bar: left cap | middle (stretch/repeat) | right cap with // slashes. 8 tall, black text.',
 'title/title-card':'Choose-world title typography: CLASSIC / NEW YORK CITY. No frame, no // or number marks.',
 'title/wordmark-smugglerwars.png':'SMUGGLERWARS wordmark, single line (title/name-entry screen). Original lettering.',
 'title/wordmark-smugglerwars-stacked':'Wordmark, stacked SMUGGLER / WARS variant.',
 'mockups/':'Screen mockup (1x = 360x640 logical; 3x = 1080x1920 nearest-neighbour).',
 'preview-classic.png':'Overview: all 11 mockups at 1x plus enlarged asset sheet.',
}

ITEMS=[('ludes','Ludes'),('speed','Speed'),('weed','Weed'),('acid','Acid'),('heroin','Heroin'),('cocaine','Cocaine')]
GEAR=[('sneakers','Sneakers'),('skateboard','Skateboard'),('pistol','6-shooter'),('mgun','Machine gun')]
PACKS=[('pockets','Coat pockets',100),('backpack','Backpack',150),('duffel','Duffel bag',220),('cart','Shopping cart',300)]
manifest={'world':'classic','label':'Classic','city':'New York','currency_symbol':'$',
 'items':[{'tier':i+1,'id':k,'name':n,'icon':f'icons/items/item-{k}.png'} for i,(k,n) in enumerate(ITEMS)],
 'gear':[{'slot':i,'id':k,'name':n,'icon':f'icons/gear/gear-{k}.png'} for i,(k,n) in enumerate(GEAR)],
 'packs':[{'tier':i,'id':k,'name':n,'capacity':c,'icon':f'icons/packs/pack-{k}.png'} for i,(k,n,c) in enumerate(PACKS)],
 'hero':{'name':'Dez Mercer','idle':'sprites/dez/dez-idle-32.png','hurt':'sprites/dez/dez-hurt-32.png','portrait':'sprites/dez/dez-portrait-48.png'},
 'enemy':{'name':'Detective Kowalski','idle':'sprites/enemy/kowalski-idle-32.png','attack':'sprites/enemy/kowalski-attack-32.png','extra':['sprites/enemy/deputy-idle-32.png']},
 'map':{'image':'map/nyc-map-160x146.png','nolabels':'map/nyc-map-nolabels-160x146.png','areas':'map/areas.json'},
 'title_card':'title/title-card-classic-128x32.png'}
json.dump(manifest,open(os.path.join(ROOT,'manifest.json'),'w'),indent=1)

lines=[]
for d,_,fs in os.walk(ROOT):
    for f in fs:
        rel=os.path.relpath(os.path.join(d,f),ROOT)
        if rel=='README.md': continue
        lines.append(rel)
lines.sort()
out=['# SmugglerWars art: Classic world (Phase 1)','',
'By Oracle for futuristicvlad.','',
'## Licences','',
'- Game code: MIT (c) 2026 futuristicvlad.',
'- All art in this folder (sprites, icons, maps, UI, wordmark, mockups): CC BY 4.0, credit "futuristicvlad".',
'- Fonts used in mockups: Press Start 2P and VT323, SIL OFL 1.1 (bundle their licence files).','',
'## Palette','',
'| Role | Hex | Use |','|---|---|---|',
'| bg | `#000000` | background, black outlines |','| dim | `#0A3A0A` | water ticks, land fill, dim text |',
'| mid | `#1A8C1A` | lines, secondary text, primary-button fill |','| ink | `#33FF33` | main text and art |','| hi | `#B6FFB6` | highlights, values, selected |',
'| **red** (accent) | `#E04E3C` | danger: encounter header/text, damage, low HP, deaths, losses, destructive buttons |',
'| **orange** (accent) | `#E8963A` | warning: high BUY/SELL prices (top 20% of the item tier range, plus a small up-arrow next to the item name), debt and loan-shark warnings, low-health hints |',
'| **dark red** (accent) | `#4A1610` | fills behind red: empty part of an HP bar, danger-button fill, alert header shade |','',
'Accent rules: everything stays monochrome green unless it is an alert, a warning or a high price. Use accents for a single word, value or bar at a time, never for big areas, and never in maps, sprites or ordinary icons. `validate.py` fails any PNG that uses an accent outside `mockups/`, `preview-classic.png`, `icons/alerts/`, `ui/button-danger-*` and `ui/header-bar-alert-*`.','',
'## Buttons','',
'All button 9-slices (normal, primary, pressed, disabled, danger) now have a ~4px rounded corner with a 2px stroke, drawn inside the same 8x8 corner tiles, so the slice is still **8px** (CSS `border-image-slice: 8`; at 2x use `border-image-width: 16px`). No slice change was needed. Panels keep their square bracket corners.','',
'## Rules all files follow','',
'- Palette only (see Palette), plus fully transparent (alpha 0). No anti-aliasing, no partial alpha.',
'- Scale by whole numbers only with `image-rendering: pixelated` (2x in the mockups; 3x export = 1080x1920).',
'- Mockup text uses Press Start 2P 8/16px (titles, labels) and VT323 20px (body), both SIL OFL 1.1, self-host them in the game.',
'- Drop-in path for the game: copy this folder to `static/art/classic/`.',
'- Sources (Python/PIL, hand-authored pixel grids) live in `/workspace/smugglerwars/art-src/`; `rebuild.sh` regenerates everything and runs `validate.py`.','',
'## Map hit-testing','',
'`map/masks/mask-<area>.png` are 160x146 like the map (areas never overlap or touch). On tap, convert to map pixel coords `(floor(x/scale), floor(y/scale))` and test alpha in each mask. Draw `map/highlight/highlight-<area>.png` over the map for the selected area, and place 8x8 markers at `marker_xy` from `map/areas.json`. Area ids: bronx (home), harlem, manhattan, queens (shop), brooklyn, staten.','',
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
