# Product image, collage version: dashboard views as floating cards (no phone frame).
import os, re, subprocess
site = r'C:\Users\olgad\mental-offload-site'
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build')
os.makedirs(here, exist_ok=True)
out_dir = os.path.join(site, 'brand')
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
page = open(os.path.join(site, 'get', 'index.html'), encoding='utf-8').read()
fonts = re.search(r'<link rel="stylesheet" href="https://fonts.googleapis.com[^>]+>', page).group(0)
style = re.search(r'<style>(.*?)</style>', page, re.S).group(1).split('/* phone width */')[0]
img = lambda n: 'file:///' + os.path.join(site, 'waitlist', 'img', n).replace('\\', '/')

# Widget cards lifted from the phone mock, drawn at full size
p_due = page[page.index('<div class="p-card">'):]
p_due = p_due[:p_due.index('</div>\n        <div class="p-card p-mail">')] + '</div>'
p_mail = page[page.index('<div class="p-card p-mail">'):]
p_mail = p_mail[:p_mail.index('</div>\n        <div class="p-eb">Coming up</div>')] + '</div>'
p_coming = page[page.index('<div class="p-3">'):]
p_coming = p_coming[:p_coming.index('</div>\n        </div>') + len('</div>\n        </div>')]

TITLE = '<h1 class="t">Mental <span class="nw"><span class="offsw" aria-hidden="true"><span class="knob"></span><span class="w">ff</span></span>load</span> system</h1>'

def shot(name, w, h, crop_h):
    return (f'<div class="shotcard {name}" style="width:{w}px;height:{h}px">'
            f'<img src="{img(name + ".png")}" style="width:100%;height:{crop_h}px;object-fit:cover;object-position:top"></div>')

def widget(cls, inner, w):
    return f'<div class="wcard {cls}" style="width:{w}px"><div class="wz">{inner}</div></div>'

def doc(w, h, body):
    return f'''<!doctype html><html><head><meta charset="utf-8">{fonts}<style>{style}
html,body{{margin:0;width:{w}px;height:{h}px;overflow:hidden;background:var(--bg)}}
.canvas{{position:relative;width:{w}px;height:{h}px;overflow:hidden;background:var(--bg)}}
.blob{{position:absolute;border-radius:50%}}
.t{{font-family:var(--display);font-weight:400;margin:0;letter-spacing:-1.5px;line-height:1.02}}
.tag{{font-family:var(--display);font-weight:400;margin:0;letter-spacing:-.4px;line-height:1.15}}
.tag i{{font-style:italic}}
.badge{{display:inline-flex;align-items:center;height:40px;padding:0 18px;border-radius:20px;background:var(--green);color:#fff;font-size:17px;font-weight:600}}
.shotcard{{position:absolute;border-radius:20px;overflow:hidden;background:var(--bg);box-shadow:0 0 0 1px rgba(35,32,29,.07),0 24px 48px -22px rgba(35,32,29,.45)}}
.shotcard img{{display:block}}
.wcard{{position:absolute;border-radius:18px;box-shadow:0 22px 40px -22px rgba(35,32,29,.5)}}
.wz{{zoom:1.3}}
.wz .p-card,.wz .p-3>div{{background:var(--card)}}
.p-next .t{{word-spacing:.22em}}
</style></head><body><div class="canvas">{body}</div></body></html>'''

og = f'''
<div class="blob" style="width:560px;height:560px;right:-40px;top:-70px;background:var(--butter);opacity:.75"></div>
<div class="blob" style="width:320px;height:320px;right:420px;bottom:-200px;background:var(--you);opacity:.65"></div>
<div style="position:absolute;left:68px;top:0;bottom:0;width:520px;display:flex;flex-direction:column;justify-content:center;gap:20px">
  <div class="eb" style="font-size:14px">For mums running out of mental space</div>
  {TITLE.replace('class="t"', 'class="t" style="font-size:78px"')}
  <p class="tag" style="font-size:34px">Don’t keep anything in your head <i>anymore.</i></p>
  <div><span class="badge">Runs inside Claude</span></div>
</div>
<div style="position:absolute;left:830px;top:40px;transform:rotate(5deg)">{shot("week", 300, 330, 362)}</div>
<div style="position:absolute;left:640px;top:70px;transform:rotate(-4deg)">{shot("brief", 300, 300, 362)}</div>
<div style="position:absolute;left:880px;top:340px;transform:rotate(-3deg)">{shot("goal", 270, 260, 326)}</div>
<div style="position:absolute;left:596px;top:418px;transform:rotate(2deg)">{shot("focus", 360, 152, 152)}</div>
'''
sq = f'''
<div class="blob" style="width:820px;height:820px;left:130px;top:420px;background:var(--butter);opacity:.75"></div>
<div class="blob" style="width:360px;height:360px;left:-120px;top:360px;background:var(--you);opacity:.6"></div>
<div style="position:absolute;left:0;right:0;top:72px;display:flex;flex-direction:column;align-items:center;text-align:center;gap:16px">
  <div class="eb" style="font-size:15px">For mums running out of mental space</div>
  {TITLE.replace('class="t"', 'class="t" style="font-size:88px"')}
  <p class="tag" style="font-size:36px">Don’t keep anything in your head <i>anymore.</i></p>
</div>
<div style="position:absolute;left:590px;top:330px;transform:rotate(5deg)">{shot("week", 360, 420, 434)}</div>
<div style="position:absolute;left:150px;top:350px;transform:rotate(-4deg)">{shot("brief", 360, 380, 434)}</div>
<div style="position:absolute;left:560px;top:690px;transform:rotate(-3deg)">{shot("goal", 330, 330, 398)}</div>
<div style="position:absolute;left:70px;top:770px;transform:rotate(2deg)">{shot("focus", 470, 198, 198)}</div>
<div style="position:absolute;left:170px;top:990px;transform:rotate(-1.5deg)">{widget("mail", p_mail, 360)}</div>
'''
for name, w, h, body in [('og-collage.png', 1200, 630, og), ('product-square-collage.png', 1080, 1080, sq)]:
    html = os.path.join(here, name.replace('.png', '.html'))
    open(html, 'w', encoding='utf-8').write(doc(w, h, body))
    out = os.path.join(out_dir, name)
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                    '--allow-file-access-from-files', f'--window-size={w},{h}', '--virtual-time-budget=10000',
                    '--screenshot=' + out, 'file:///' + html.replace('\\', '/')], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    print(out, os.path.getsize(out))
