"""Version local CSS/JS URLs so browsers fetch changed site assets."""
import hashlib
import re
from pathlib import Path
from urllib.parse import urlsplit
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / '_site'
ATTR = re.compile(r'(?P<prefix>\b(?:src|href)=\")(?P<url>[^\"]+)(?P<suffix>\")')

def optimize(page, html):
    html = re.sub(r'<script src="https://cdnjs.cloudflare.com/polyfill/v3/polyfill.min.js\?features=es6"></script>', '', html)
    loader = r'<script [^>]*src="[^"]*/mathjax/tex-svg-full\.js[^"]*"[^>]*></script>'
    if 'class="math ' not in html:
        html = re.sub(loader, '', html)
    elif page == SITE / 'problems.html' and 'startup:{typeset:false}' not in html:
        html = re.sub(loader, r'<script>window.MathJax={startup:{typeset:false}}</script>\g<0>', html)
    if page != SITE / 'log.html':
        return html

    def preview(match):
        tag, url = match[0], match[1]
        if 'srcset=' in tag:
            return tag
        original = SITE / url.lstrip('./')
        if not original.is_file():
            return tag
        thumb = original.with_name(original.name + '.webp')
        with Image.open(original) as image:
            width, height = image.size
            if image.getexif().get(274) in (5, 6, 7, 8):
                width, height = height, width
            if not thumb.exists() or thumb.stat().st_mtime < original.stat().st_mtime:
                image.thumbnail((800, 800))
                ImageOps.exif_transpose(image).save(thumb, quality=78)
        attrs = f'srcset="{url}.webp" decoding="async"'
        if 'loading=' not in tag:
            attrs += ' loading="lazy"'
        if 'width=' not in tag and 'height=' not in tag:
            attrs += f' width="{width}" height="{height}"'
        return tag.replace('<img ', f'<img {attrs} ', 1)
    return re.sub(r'<img [^>]*src="(\.?/assets/log/[^"]+\.(?:jpg|jpeg|png))"[^>]*>', preview, html, flags=re.I)

def main():
    count = 0
    for page in SITE.rglob('*.html'):
        def version(match):
            parsed = urlsplit(match['url'])
            if parsed.scheme or parsed.netloc or not parsed.path.endswith(('.css', '.js')):
                return match.group(0)
            target = (SITE / parsed.path.lstrip('/') if parsed.path.startswith('/') else page.parent / parsed.path).resolve()
            if not target.is_relative_to(SITE.resolve()) or not target.is_file():
                return match.group(0)
            relative = target.relative_to(SITE.resolve()).as_posix()
            if relative != 'styles.css' and not relative.startswith('assets/'):
                return match.group(0)
            digest = hashlib.sha256(target.read_bytes()).hexdigest()[:12]
            url = parsed.path + '?v=' + digest + ('#' + parsed.fragment if parsed.fragment else '')
            return match['prefix'] + url + match['suffix']
        old = page.read_text(encoding='utf-8')
        new = ATTR.sub(version, optimize(page, old))
        if new != old:
            page.write_text(new, encoding='utf-8')
            count += 1
    print(f'Versioned site assets in {count} pages.')

if __name__ == '__main__':
    main()
