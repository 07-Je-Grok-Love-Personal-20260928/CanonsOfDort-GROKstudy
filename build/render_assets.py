#!/usr/bin/env python3
"""Rasterize mermaid diagrams and map schematics to 2x WebP (dark + light)."""
import json, os, re, sys
from io import BytesIO
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
BUILD = Path(__file__).resolve().parent
MM_CACHE = BUILD / 'mm_cache.json'
IMG_MM = ROOT / 'img' / 'mm'
IMG_SCH = ROOT / 'img' / 'sch'
IMG_MM.mkdir(parents=True, exist_ok=True)
IMG_SCH.mkdir(parents=True, exist_ok=True)
SCH_IDS = ['sch-prov', 'sch-city', 'sch-eu', 'sch-party', 'sch-war', 'sch-world']
FONTS = '"Noto Sans SC","Noto Sans CJK SC","Noto Sans CJK TC","PingFang SC","Microsoft YaHei",system-ui,sans-serif'

def to_webp(png, dest, q=90, bg=None):
    im = Image.open(BytesIO(png))
    if im.mode in ('RGBA', 'LA') or (im.mode == 'P' and 'transparency' in im.info):
        base = Image.new('RGB', im.size, bg or (14, 11, 31))
        base.paste(im.convert('RGBA'), mask=im.convert('RGBA').split()[-1])
        im = base
    else:
        im = im.convert('RGB')
    im.save(dest, 'WEBP', quality=q, method=6)
    return im.size

def viewbox(svg):
    m = re.search(r'viewBox="([^"]+)"', svg)
    if not m:
        return 800, 200
    parts = m.group(1).split()
    return float(parts[2]), float(parts[3])

def render_mermaid(page):
    cache = json.loads(MM_CACHE.read_text())
    meta = {}
    for h, c in cache.items():
        vw, vh = viewbox(c['d'])
        css_w = min(1400, max(640, round(vw)))
        css_h = max(40, round(css_w * vh / vw))
        for theme, svg in (('d', c['d']), ('l', c['l'])):
            bg = '#0e0b1f' if theme == 'd' else '#fdf7fb'
            html = (
                '<!doctype html><html><head><meta charset="utf-8"><style>'
                f'html,body{{margin:0;padding:0;background:{bg};width:{css_w+16}px;font-family:{FONTS}}}'
                f'#box{{display:block;background:{bg};padding:8px;width:{css_w}px}}'
                f'#box svg{{display:block;width:{css_w}px!important;height:auto;max-width:none!important;font-family:{FONTS}}}'
                f'</style></head><body><div id="box">{svg}</div></body></html>'
            )
            page.set_content(html, wait_until='load')
            page.set_viewport_size({'width': css_w + 32, 'height': max(css_h + 64, 200)})
            box = page.locator('#box')
            box.wait_for()
            try:
                page.evaluate('() => document.fonts && document.fonts.ready')
            except Exception:
                pass
            page.wait_for_timeout(60)
            rect = box.bounding_box()
            png = box.screenshot(type='png')
            dest = IMG_MM / f'{h}-{theme}.webp'
            px = to_webp(png, dest)
            print(f'  mm {h}-{theme} css={round(rect["width"])}x{round(rect["height"])} px={px[0]}x{px[1]} {dest.stat().st_size}B')
        meta[h] = {'w': css_w, 'h': css_h}
    (BUILD / 'mm_meta.json').write_text(json.dumps(meta, indent=2))
    print(f'wrote {len(meta)} mermaid metas')


def render_schematics(page, origin):
    # Render from builders, not maps.html, so maps.js cannot unmount inline SVG.
    import importlib.util, os
    os.chdir(BUILD)
    spec = importlib.util.spec_from_file_location('schematics', BUILD / 'schematics.py')
    sch = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sch)
    sch._SCHMETA = {}
    builders = [
        ('sch-prov', sch.svg_provinces),
        ('sch-city', sch.svg_dordrecht),
        ('sch-eu', sch.svg_europe),
        ('sch-party', sch.svg_parties),
        ('sch-war', sch.svg_war),
        ('sch-world', sch.svg_world),
    ]
    body = '\n'.join(fn() for _, fn in builders)
    style_css = (ROOT / 'assets' / 'style.css').read_text()
    maps_css = (ROOT / 'assets' / 'maps.css').read_text()
    html = (
        '<!doctype html><html data-theme="dark" data-pal="tulip" class="js ready no-motion">'
        '<head><meta charset="utf-8">'
        f'<style>{style_css}\n{maps_css}</style>'
        '<style>'
        'html,body{margin:0;padding:0;background:var(--bg);}'
        '.stage{width:900px;padding:8px;box-sizing:border-box}'
        '.sch,.sch svg,.mapscene{max-height:none!important;content-visibility:visible!important;contain:none!important}'
        '</style></head><body><div class="stage">' + body + '</div></body></html>'
    )
    page.set_viewport_size({'width': 940, 'height': 1400})
    page.set_content(html, wait_until='load')
    try:
        page.evaluate('() => document.fonts && document.fonts.ready')
    except Exception:
        pass
    page.wait_for_timeout(250)
    meta = {}
    js_theme = '(t) => { document.documentElement.dataset.theme = t; document.documentElement.dataset.pal = "tulip"; }'
    for theme in ('dark', 'light'):
        page.evaluate(js_theme, theme)
        page.wait_for_timeout(250)
        for kid, _ in builders:
            svg = page.locator('.sch.' + kid + ' svg')
            svg.scroll_into_view_if_needed()
            page.wait_for_timeout(80)
            box = svg.bounding_box()
            print('    debug', kid, theme, box)
            if not box or box['height'] < 40:
                raise SystemExit(f'{kid}-{theme} collapsed to {box}')
            png = svg.screenshot(type='png')
            dest = IMG_SCH / f'{kid}-{theme}.webp'
            bg = (14, 11, 31) if theme == 'dark' else (253, 247, 251)
            px = to_webp(png, dest, q=86, bg=bg)
            cw, ch = round(box['width']), round(box['height'])
            meta[kid] = {'w': cw, 'h': ch}
            print(f'  {kid}-{theme} css={cw}x{ch} px={px[0]}x{px[1]} {dest.stat().st_size}B')
    (BUILD / 'sch_meta.json').write_text(json.dumps(meta, indent=2))
    print(f'wrote {len(meta)} schematic metas')

def main():
    origin = sys.argv[1] if len(sys.argv) > 1 else 'http://127.0.0.1:8103'
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path="/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None)
        ctx = browser.new_context(viewport={'width': 1600, 'height': 2000},
                                  device_scale_factor=2,
                                  reduced_motion='reduce')
        page = ctx.new_page()
        print('== mermaid ==')
        # mermaid already written; skip if SKIP_MM=1
        if os.environ.get('SKIP_MM') != '1':
            render_mermaid(page)
        else:
            print('  skip mermaid (SKIP_MM=1)')
        print('== schematics ==')
        render_schematics(page, origin)
        browser.close()

if __name__ == '__main__':
    import os
    main()
