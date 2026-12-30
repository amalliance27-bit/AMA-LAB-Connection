import re,html,pathlib,shutil,collections
root=pathlib.Path.home()/'workspace/ama-free-tools-bin'
lines=(root/'TOOLS.md').read_text().splitlines()
cats=collections.OrderedDict()
for l in lines:
 m=re.match(r'- ([^:]+): (.+?) (https?://\S+)(?: \[.*\])?$',l)
 if not m: continue
 cat,name_desc,url=m.groups()
 cat={'Ai':'AI','Pdf':'PDF'}.get(cat.strip(),cat.strip())
 if ' replaces ' in name_desc:
  name,rep=name_desc.split(' replaces ',1); desc='replaces '+rep
 else:
  name,desc=name_desc,'free tool'
 cats.setdefault(cat,[]).append(dict(name=name.strip(),desc=desc.strip(),url=url))
total=sum(len(v) for v in cats.values())
print([(k,len(v)) for k,v in cats.items()],total)
# update title
t=(root/'TOOLS.md').read_text(); t=re.sub(r'^# .*',f'# AMA-OS Free Tools Bin {total}',t,count=1); (root/'TOOLS.md').write_text(t)
for src,dst in [('pu-logo.jpg','pu-logo.jpg'),('sfc-logo.jpg','sfc-logo.jpg')]:
 s=pathlib.Path.home()/'workspace/sponsor-logos'/src
 if s.exists(): shutil.copy(s,root/dst)
CSS=open(root/'index.html').read().split('<style>')[1].split('</style>')[0] if '<style>' in open(root/'index.html').read() else ''
JS="""const q=document.getElementById('q'),cards=[...document.querySelectorAll('[data-name]')],count=document.getElementById('count');let letter='',paused=false,track=document.getElementById('track'),x=0;
function apply(){let v=q.value.trim().toLowerCase(),n=0;cards.forEach(c=>{let ok=(!v||c.dataset.name.includes(v))&&(!letter||c.dataset.name.startsWith(letter));c.classList.toggle('hidden',!ok);if(ok)n++});count.textContent=(track?Math.round(n/3):n)+' shown';paused=!!v||!!letter;let g=document.getElementById('gridwrap'),c=document.getElementById('carwrap');if(track){g.classList.toggle('hidden',!paused);c.classList.toggle('hidden',paused)}document.querySelectorAll('.az button').forEach(b=>b.classList.toggle('on',b.dataset.l===letter));}
q.addEventListener('input',apply);document.querySelectorAll('.az button').forEach(b=>b.onclick=()=>{letter=letter===b.dataset.l?'':b.dataset.l;apply();window.scrollTo({top:0,behavior:'smooth'})});document.getElementById('clear').onclick=()=>{q.value='';letter='';apply()};
if(track){let hold=false;['pointerdown','touchstart','mouseenter'].forEach(e=>track.addEventListener(e,()=>hold=true));['pointerup','touchend','mouseleave'].forEach(e=>track.addEventListener(e,()=>hold=false));(function tick(){if(!paused&&!hold){x-=0.7;let half=track.scrollWidth/2;if(-x>=half)x=0;track.style.transform='translateX('+x+'px)'}requestAnimationFrame(tick)})();}apply();"""
def slug(s): return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
def header():
 az=''.join(f'<button data-l="{c.lower()}">{c}</button>' for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ')
 return f'<header><div class=brand><b>AMA-OS</b> FREE TOOLS BIN</div><div class=searchrow><input id=q type=search placeholder="Enter A to Z or search tools"><button id=clear>ALL</button></div><nav class=az>{az}</nav></header>'
def page(title,body):
 return f"<!doctype html><html lang=en><head><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><title>{title}</title><style>{CSS}</style></head><body>{header()}<main>{body}</main><footer>EDUCATE • ENLIGHTEN • EMPOWER • ENTERTAIN</footer><script>{JS}</script></body></html>"
def card(c): return f'<a class=card data-name="{html.escape(c["name"].lower())}" href="{html.escape(c["url"])}" target=_blank rel=noopener><b>{html.escape(c["name"])}</b><span>{html.escape(c["desc"])}</span></a>'
nav='<nav class=nav><a href="../">⌂ All Rooms</a>'+''.join(f'<a href="../{slug(k)}/">{k}</a>' for k in cats)+'<a href="../jarvis-room/">Jarvis Room</a><a href="../muse-ads-room/">Muse Ads Room</a><a href="../sponsors/">Sponsors</a></nav>'
roomcards=''
for k,v in cats.items():
 names=' '.join(x['name'].lower() for x in v)
 roomcards+=f'<a class=room data-name="{html.escape(k.lower()+" "+names)}" href="{slug(k)}/"><b>{k} Room</b><span>{len(v)} free tools →</span><p>Enter room • auto-scroll • A–Z find</p></a>'
hub=f'<p class=gold><b>AMA</b></p><h1>AMA-OS Free Tools <span class=gold>{total}</span></h1><p class=sub><b>Ask Morpheus Anything Open Source</b> — Stop paying subscriptions. Each section is its own room. Fixed A–Z header, auto-scroll, touch to pause.</p><p class=count id=count></p><div id=carwrap></div><section class=rooms id=gridwrap>{roomcards}</section><nav class=nav><a href="jarvis-room/">Jarvis Room</a><a href="muse-ads-room/">Muse Ads Room</a><a href="sponsors/">Sponsors</a></nav><p>Licence check before selling. Free/open verified Dec 29, 2026.</p>'
(root/'index.html').write_text(page('AMA-OS Free Tools Bin — Rooms',hub))
for k,v in cats.items():
 d=root/slug(k); d.mkdir(exist_ok=True); cards=''.join(card(x) for x in v)
 body=f'<p class=gold><b>AMA-OS</b> • FREE TOOLS BIN</p><h1>{k} <span class=gold>Room</span></h1><p class=sub>{len(v)} free solutions. Auto-scrolls — touch or hover to pause. Fixed A–Z header finds fast.</p><p class=count id=count></p><div class=carousel id=carwrap><div class=track id=track>{cards}{cards}</div></div><section class="grid hidden" id=gridwrap>{cards}</section>{nav}'
 (d/'index.html').write_text(page(f'AMA-OS {k} Room',body))
extra={'jarvis-room':'<h1>Jarvis <span class=gold>Room</span></h1><p class=sub>Jarvis-27, builder-director for Master Paul and AMA.</p>','muse-ads-room':'<h1>Muse Ads <span class=gold>Room</span></h1><p class=sub>We promote Muse. Build, create, pass it on.</p>','sponsors':'<h1>Sponsors</h1><section class=sponsor><img src="../pu-logo.jpg" alt="Prophete Universal"><h2>Prophete Universal</h2><p>Tax • Home • Auto • Life Insurance</p></section><section class=sponsor><img src="../sfc-logo.jpg" alt="Shelby Fine Cuisine"><h2>Shelby\'s Fine Cuisine</h2><p>Serving South Florida</p></section>'}
for s,body in extra.items():
 d=root/s; d.mkdir(exist_ok=True); (d/'index.html').write_text(page('AMA-OS '+s,body+'<p class=count id=count></p><div id=carwrap></div><div id=gridwrap></div>'+nav))
print('built',total)
