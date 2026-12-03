# Build the Mental Offload product image (link preview 1200x630 + square 1080x1080) from the page's own styles and phone mock.
import os, re, subprocess
site = r'C:\Users\olgad\mental-offload-site'
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build')
os.makedirs(here, exist_ok=True)
out_dir = os.path.join(site, 'brand')
os.makedirs(out_dir, exist_ok=True)
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'

page = open(os.path.join(site, 'get', 'index.html'), encoding='utf-8').read()
fonts = re.search(r'<link rel="stylesheet" href="https://fonts.googleapis.com[^>]+>', page).group(0)
style = re.search(r'<style>(.*?)</style>', page, re.S).group(1)
style = style.split('/* phone width */')[0]  # drop the phone-width rules
i = page.index('<div class="phone hero-media"')
# find the matching end of the phone div by indentation
lines = page[i:].split('\n')
phone = []
for ln in lines:
    phone.append(ln)
    if ln.startswith('  </div>') and len(phone) > 1:
        break
phone = '\n'.join(phone).replace('phone hero-media', 'phone').replace('Swimming lessons', 'Swimming&nbsp;lessons')

TITLE = '<h1 class="t">Mental <span class="nw"><span class="offsw" aria-hidden="true"><span class="knob"></span><span class="w">ff</span></span>load</span> system</h1>'

def doc(w, h, body, extra):
    return f'''<!doctype html><html><head><meta charset="utf-8">{fonts}<style>{style}
html,body{{margin:0;width:{w}px;height:{h}px;overflow:hidden;background:var(--bg)}}
.canvas{{position:relative;width:{w}px;height:{h}px;overflow:hidden;background:var(--bg)}}
.blob{{position:absolute;border-radius:50%;filter:blur(2px)}}
.t{{font-family:var(--display);font-weight:400;margin:0;letter-spacing:-1.5px;line-height:1.02}}
.tag{{font-family:var(--display);font-weight:400;margin:0;letter-spacing:-.4px;line-height:1.15}}
.tag i{{font-style:italic}}
.p-next .t{{word-spacing:.22em}}
.badge{{display:inline-flex;align-items:center;gap:8px;height:40px;padding:0 18px;border-radius:20px;background:var(--green);color:#fff;font-size:17px;font-weight:600}}
{extra}</style></head><body><div class="canvas">{body}</div></body></html>'''

# 1200 x 630 link preview
og_body = f'''
<div class="blob" style="width:520px;height:520px;right:-60px;top:-40px;background:var(--butter);opacity:.7"></div>
<div class="blob" style="width:300px;height:300px;right:300px;bottom:-170px;background:var(--you);opacity:.6"></div>
<div style="position:absolute;left:72px;top:0;bottom:0;width:620px;display:flex;flex-direction:column;justify-content:center;gap:22px">
  <div class="eb" style="font-size:15px">For mums running out of mental space</div>
  {TITLE.replace('class="t"', 'class="t" style="font-size:86px"')}
  <p class="tag" style="font-size:38px">Don’t keep anything in your head <i>anymore.</i></p>
  <div><span class="badge">Runs inside Claude</span></div>
</div>
<div style="position:absolute;right:70px;top:70px;transform:rotate(3deg);transform-origin:top center">{phone}</div>
'''
# square 1080 x 1080 for checkout
sq_body = f'''
<div class="blob" style="width:760px;height:760px;left:50%;margin-left:-380px;bottom:-330px;background:var(--butter);opacity:.75"></div>
<div style="position:absolute;left:0;right:0;top:78px;display:flex;flex-direction:column;align-items:center;text-align:center;gap:18px">
  <div class="eb" style="font-size:15px">For mums running out of mental space</div>
  {TITLE.replace('class="t"', 'class="t" style="font-size:92px"')}
  <p class="tag" style="font-size:38px">Don’t keep anything in your head <i>anymore.</i></p>
</div>
<div style="position:absolute;left:50%;top:330px;transform:translateX(-50%) scale(1.14);transform-origin:top center">{phone}</div>
'''
jobs = [('og.png', 1200, 630, og_body, ''), ('product-square.png', 1080, 1080, sq_body, '')]
for name, w, h, body, extra in jobs:
    html = os.path.join(here, name.replace('.png', '.html'))
    open(html, 'w', encoding='utf-8').write(doc(w, h, body, extra))
    out = os.path.join(out_dir, name)
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                    f'--window-size={w},{h}', '--virtual-time-budget=10000', '--screenshot=' + out,
                    'file:///' + html.replace('\\', '/')], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    print(out, os.path.getsize(out))
