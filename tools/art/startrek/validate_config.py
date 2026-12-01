"""Validator config for the Star Trek / Orion world (art/startrek). Classic keeps its own validate.py untouched."""
WORLD='startrek'
ROOT='/workspace/smugglerwars/art/startrek'
BASE={(0x00,0x00,0x00),(0x4D,0x3B,0x66),(0x99,0x99,0xFF),(0xFF,0x99,0x00),(0xFF,0xCC,0x99),(0xCC,0x99,0xCC),(0xCC,0x66,0x66)}
ACCENTS={(0xFF,0x33,0x22),(0xFF,0x66,0x11),(0x5C,0x14,0x10)}   # red alert, warning orange, dark red
# accents only in alert assets and in screens/previews; anywhere else = FAIL
ACCENT_OK=['mockups/*','preview-startrek.png','icons/alerts/*','ui/button-danger-*','ui/*-alert-*']
RULES=[  # (glob, (w,h) or None, must_be_opaque)
 ('map/velshara-map*-160x146.png',(160,146),False),('map/masks/*.png',(160,146),False),('map/highlight/*.png',(160,146),False),
 ('markers/*.png',(8,8),False),('icons/*/*.png',(16,16),False),
 ('sprites/*/*-32.png',(32,32),False),('sprites/jorin/jorin-portrait-48.png',(48,48),True),
 ('ui/*-9slice-24.png',(24,24),False),('ui/header-bar*-24x8.png',(24,8),False),('ui/elbow*-16x16.png',(16,16),False),
 ('title/title-card-startrek-128x32.png',(128,32),False),('title/wordmark-*.png',None,False),
 ('mockups/*-360x640.png',(360,640),True),('mockups/*-1080x1920.png',(1080,1920),True),
 ('preview-startrek.png',None,True),
]
EXPECT={  # files that must exist
 'map/areas.json':None,'manifest.json':None,
 'markers/marker-you-are-here.png':None,'markers/marker-home.png':None,'markers/marker-shop.png':None,
 'sprites/jorin/jorin-idle-32.png':None,'sprites/jorin/jorin-hurt-32.png':None,
 'sprites/enemy/enforcer-idle-32.png':None,'sprites/enemy/enforcer-attack-32.png':None,
}
COUNTS={'icons/items':6,'icons/gear':4,'icons/packs':4,'icons/settings':6,'map/masks':6,'map/highlight':6,'mockups':22}
