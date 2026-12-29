#!/bin/bash
# ges_j.sh id [f] : gestos de un jefe
cat > /tmp/ges.py <<P
import sys,asyncio
from playwright.sync_api import sync_playwright
P
python3 - "$1" "${2:-0}" <<'P'
import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=1600,height=1900));e=[];g.on('pageerror',lambda x:e.append(str(x)[:200]))
    g.goto(f'http://localhost:8131/gigs.html?id={sys.argv[1]}&f={sys.argv[2]}&g=x,ruge,furia,swing,cae&ts=.2,.5,.9,1.4,2.2');g.wait_for_function('window.OK',timeout=240000);g.locator('canvas').screenshot(path='/tmp/ges.png');print('errores',e)
P
convert /tmp/ges.png -quality 88 /tmp/ges_$1.jpg
