# Screenshot parts of the design-canvas screens for the pages and product images.
# The design files (tools/design/project/*.dc.html) come from the Mental Offload design canvas artifact.
# Output: waitlist/img/*.png. Needs Google Chrome. Run: python tools/crops.py
import os, re, subprocess
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = os.path.join(root, 'tools', 'design', 'project')
work = os.path.join(root, 'tools', 'build')
outdir = os.path.join(root, 'waitlist', 'img')
os.makedirs(work, exist_ok=True)
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'

def plain(name):
    s = open(os.path.join(src, name + '.dc.html'), encoding='utf-8').read()
    helmet = re.search(r'<helmet>(.*?)</helmet>', s, re.S).group(1)
    body = re.search(r'</helmet>(.*?)</x-dc>', s, re.S).group(1)
    body = re.sub(r',\s*<i>Olga</i>', '', body)        # no personal name in the product shots
    assert 'Olga' not in body, name
    return ('<!doctype html><html><head><meta charset="utf-8">' + helmet +
            '<style>.sticky{position:static!important}.dock{position:static!important}</style></head><body>' + body + '</body></html>')

# (screen, .scr children to keep (0-based), output, width, height, extra css)
FOCUS = ('.scr{width:560px!important}.grid2{grid-template-columns:repeat(3,1fr)!important}'
         '.grid2>.ft:nth-child(4){display:none!important}')
CROPS = [
    ('D-Home-V2', [1, 2], 'brief.png', 390, 470, ''),
    ('D-Page-Week', [1, 3], 'week.png', 390, 470, ''),
    ('D-Life-Goal', [1, 2], 'goal.png', 390, 470, ''),
    ('D-Home-V2', [6], 'focus.png', 560, 236, FOCUS),
]
for screen, keep, fname, W, H, extra in CROPS:
    s = plain(screen)
    css = ('<style>html,body{margin:0;background:#FAF8F5;overflow:hidden}'
           '.scr{min-height:0!important;padding-top:20px!important}'
           + ''.join('.scr>*:nth-child(%d){display:none!important}' % (i + 1) for i in range(14) if i not in keep)
           + extra + '</style>')
    page = os.path.join(work, fname.replace('.png', '.html'))
    open(page, 'w', encoding='utf-8').write(s.replace('</head>', css + '</head>'))
    out = os.path.join(outdir, fname)
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2',
                    '--window-size=%d,%d' % (W, H), '--virtual-time-budget=8000',
                    '--screenshot=' + out, 'file:///' + page.replace('\\', '/')], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    print(fname, os.path.getsize(out))
