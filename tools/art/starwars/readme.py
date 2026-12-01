import os, json
from PIL import Image
ROOT='/workspace/smugglerwars/art/starwars'
P={
 'map/coruscant-map-160x146.png':'Coruscant cross-section map with level labels: six stacked city levels (ref 02 layout), each with its own skyline (spires; Senate rotunda, colonnade and landing pad; Uscru neon marquees and holo-sign; Works factories, smokestacks and gantry crane; Southern Underground pipes and low habs; Level 1313 ruins and lone lights), deck slabs with lit strips, support pillars, speeder traffic lanes and hanging structures in the gaps. Show at 2x (320x292). Background transparent.',
 'map/coruscant-map-nolabels-160x146.png':'Same map without level labels (travel screen, or if you render labels in code).',
 'map/areas.json':'Area ids, names, bbox, label position, marker anchor (top-left of an 8x8 marker), home/shop flags.',
}
D={
 'map/masks/':'Tap hit-test mask for one level: opaque pixel = inside. Same 160x146 frame as the map; masks never overlap or touch.',
 'map/highlight/':'Selected-level overlay (2px bright outline). Composite over the map when the level is tapped.',
 'markers/marker-you-are-here':'Marker: current location (pin). Place at areas.json marker_xy.',
 'markers/marker-home':'Marker: home level (lender + credit union). Southern Underground.',
 'markers/marker-shop':'Marker: gear shop. The Works.',
 'icons/items/':'Item icon (price rows, buy/sell dialog). Tier order: stimshots, bacta, deathsticks, ryll, medchips, glitterstim.',
 'icons/gear/':'Gear icon: boots = anti-gravity boots, speeder = hovering speeder bike, droid = battle droid bodyguard, blaster = laser gun.',
 'icons/packs/':'Carry-upgrade icon: belt pouch 100, cargo pack 150, smuggler satchel 220, repulsor crate 300.',
 'icons/settings/icon-coffee':'Buy me a Coffee button icon.',
 'icons/settings/icon-burger':'Buy me Lunch button icon.',
 'icons/settings/icon-music':'Music toggle icon (on/off state).',
 'icons/settings/icon-sfx':'SFX toggle icon (on/off state).',
 'sprites/kade/kade-idle':'Kade Voss (ex-TK-4417 deserter), idle: buzz cut, open jacket over a dark undersuit, knee plates. Shaded with all five world blues (top-left key light).',
 'sprites/kade/kade-hurt':'Kade Voss, hurt: knocked to one knee clutching his shot shoulder, bolt impact (a clearly different pose). Same lighting as idle.',
 'sprites/kade/kade-portrait':'Kade Voss portrait (choose-world bio, game over). Opaque background. Uses all five world blues for shading (luminance bands + a hand-painted brow scar).',
 'sprites/enemy/trooper-idle':'Patrol trooper (original armoured-trooper design), idle, rifle held upright. Helmet, chest ridges and limbs shaded with a top-left key light.',
 'sprites/enemy/trooper-attack':'Patrol trooper, attack: rifle shouldered and aimed RIGHT, muzzle flash at the right edge. Same lighting as idle. Troopers stand on the left of the encounter screen.',
 'sprites/enemy/trooper-squad-idle':'Extra: darker squad trooper (idle recolour, one shade down) for the 1-4 enemy groups.',
 'ui/panel-9slice':'9-slice panel: 3x3 tiles of 8x8 (border-image slice 8). Corner brackets + line, bg fill.',
 'ui/button-9slice':'9-slice button, normal (rounded, 2px mid border, bg fill, ink text).',
 'ui/button-primary':'9-slice button, primary/selected (bright border, mid fill, bg-colour text).',
 'ui/button-pressed':'9-slice button, pressed (bright border, ink fill, bg-colour text).',
 'ui/button-disabled':'9-slice button, disabled (dim border, dim text).',
 'icons/alerts/icon-warning':'ACCENT: orange warning triangle (debt/lender warnings, low health).',
 'icons/alerts/icon-danger':'ACCENT: red skull (encounter danger, died marker).',
 'ui/button-danger':'ACCENT: 9-slice destructive button (red border, plum-red fill, red text), e.g. RESET LEADERBOARD.',
 'ui/header-bar-alert':'ACCENT: red header bar for the encounter screen.',
 'ui/header-bar':'Header bar: left cap | middle (stretch/repeat) | right cap with // slashes. 8 tall, bg-colour text.',
 'title/title-card':'Choose-world title typography: STAR WARS / CORUSCANT in original pixel lettering (not the film logo). No frame, no // or number marks.',
 'title/wordmark-smugglerwars.png':'SMUGGLERWARS wordmark recoloured to the blue palette, single line.',
 'title/wordmark-smugglerwars-stacked':'Wordmark, stacked SMUGGLER / WARS variant, blue palette.',
 'mockups/':'Screen mockup (1x = 360x640 logical; 3x = 1080x1920 nearest-neighbour).',
 'preview-starwars.png':'Overview: all 11 mockups at 1x plus enlarged asset sheet.',
}

ITEMS=[('stimshots','Stimshots'),('bacta','Bacta Patches'),('deathsticks','Death Sticks'),('ryll','Ryll'),('medchips','Med-Droid Chips'),('glitterstim','Glitterstim')]
GEAR=[('boots','Anti-gravity boots'),('speeder','Hovering speeder bike'),('droid','Battle droid bodyguard'),('blaster','Laser gun')]
PACKS=[('belt-pouch','Belt pouch',100),('cargo-pack','Cargo pack',150),('satchel','Smuggler satchel',220),('repulsor-crate','Repulsor crate',300)]
manifest={'world':'starwars','label':'Star Wars','city':'Coruscant','currency_symbol':'\u20a1',
 'items':[{'tier':i+1,'id':k,'name':n,'icon':f'icons/items/item-{k}.png'} for i,(k,n) in enumerate(ITEMS)],
 'gear':[{'slot':i,'id':k,'name':n,'icon':f'icons/gear/gear-{k}.png'} for i,(k,n) in enumerate(GEAR)],
 'packs':[{'tier':i,'id':k,'name':n,'capacity':c,'icon':f'icons/packs/pack-{k}.png'} for i,(k,n,c) in enumerate(PACKS)],
 'hero':{'name':'Kade Voss','idle':'sprites/kade/kade-idle-32.png','hurt':'sprites/kade/kade-hurt-32.png','portrait':'sprites/kade/kade-portrait-48.png'},
 'enemy':{'name':'Patrol troopers','idle':'sprites/enemy/trooper-idle-32.png','attack':'sprites/enemy/trooper-attack-32.png','extra':['sprites/enemy/trooper-squad-idle-32.png']},
 'map':{'image':'map/coruscant-map-160x146.png','nolabels':'map/coruscant-map-nolabels-160x146.png','areas':'map/areas.json'},
 'title_card':'title/title-card-starwars-128x32.png'}
json.dump(manifest,open(os.path.join(ROOT,'manifest.json'),'w'),indent=1,ensure_ascii=False)

lines=[]
for d,_,fs in os.walk(ROOT):
    for f in fs:
        rel=os.path.relpath(os.path.join(d,f),ROOT)
        if rel=='README.md': continue
        lines.append(rel)
lines.sort()
out=['# SmugglerWars art: Star Wars world, Coruscant (Phase 2)','',
'Art by futuristicvlad. Original designs; no franchise logos, film stills or traced art. "Star Wars" appears only as the world name, set in original pixel lettering.','',
'## Licences','',
'- Game code: MIT (c) 2026 futuristicvlad.',
'- All art in this folder (sprites, icons, maps, UI, wordmark, mockups): CC BY 4.0, credit "futuristicvlad".',
'- Fonts used in mockups: Press Start 2P and VT323, SIL OFL 1.1 (bundle their licence files). Credits (\u20a1) are set in VT323 because Press Start 2P lacks the glyph.','',
'## Palette','',
'| Role | Hex | Use |','|---|---|---|',
'| bg | `#0D1B6E` | background, outlines |','| dim | `#2B44B8` | deck slabs, fills, dim text, grid lines |',
'| mid | `#7F93E0` | lines, secondary text, primary-button fill, shading |','| ink | `#E6ECFF` | main text and art |','| hi | `#FFFFFF` | highlights, values, selected |',
'| **red** (accent) | `#FF5C6C` | danger: encounter header/text, damage, low HP, deaths, losses, destructive buttons |',
'| **orange** (accent) | `#FFA94D` | warning: high BUY/SELL prices (top 20% of the item tier range, plus a small up-arrow next to the item name), debt and lender warnings, low-health hints |',
'| **plum-red** (accent) | `#5C123E` | fills behind red: empty part of an HP bar, danger-button fill, alert header shade |','',
'The accents are a warm coral red and amber chosen to stand out against the navy without clashing with it; the plum-red fill sits close to the bg in value so red text and bars on it stay readable. Accent rules: everything stays blue unless it is an alert, a warning or a high price. Use accents for a single word, value or bar at a time, never for big areas, and never in maps, sprites or ordinary icons. `validate.py` fails any PNG that uses an accent outside `mockups/`, `preview-starwars.png`, `icons/alerts/`, `ui/button-danger-*` and `ui/header-bar-alert-*`.','',
'## Buttons','',
'Button 9-slices (normal, primary, pressed, disabled, danger) have the same ~4px rounded corner as Classic, inside 8x8 corner tiles, so the slice is **8px** (CSS `border-image-slice: 8`; at 2x use `border-image-width: 16px`). Panels keep square bracket corners.','',
'## Gear shop layout','',
'`07-gear-shop` follows ref 08 (mod shop): blueprint grid background, diamond icon badges, name, segmented level bar (filled = owned capacity step), capacity, and \u20a1 price on the right.','',
'## Rules all files follow','',
'- Palette only (see Palette), plus fully transparent (alpha 0). No anti-aliasing, no partial alpha.',
'- Scale by whole numbers only with `image-rendering: pixelated` (2x in the mockups; 3x export = 1080x1920).',
'- Mockup text uses Press Start 2P 8/16px (titles, labels) and VT323 20px (body).',
'- Drop-in path for the game: copy this folder to `static/art/starwars/`.',
'- Sources live in `/workspace/smugglerwars/art-src/starwars/`; `rebuild.sh` there regenerates everything and runs its own `validate.py` (Classic sources are untouched).','',
'## Map hit-testing','',
'`map/masks/mask-<area>.png` are 160x146 like the map (levels never overlap or touch; each level including its slab is one tappable area). On tap, convert to map pixel coords `(floor(x/scale), floor(y/scale))` and test alpha in each mask. Draw `map/highlight/highlight-<area>.png` over the map for the selected level, and place 8x8 markers at `marker_xy` from `map/areas.json`. Area ids, top to bottom: spires (Upper Spires), senate (Senate District), uscru (Uscru Entertainment), works (The Works, shop), southern (Southern Underground, home), l1313 (Level 1313).','',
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
