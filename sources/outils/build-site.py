# Assemble le site complet (accueil + tous les jeux) pour l'iPad, hors ligne.
# Usage : python3 outils/build-site.py   -> site/ + site-ipad.zip (ou, dans le dépôt GitHub, la racine du dépôt, publiée par GitHub Pages)
# Pour ajouter un jeu : ajouter son dossier dans JEUX ci-dessous ET une ligne dans JEUX de accueil/index.html.
import base64, json, os, shutil, re, zipfile, time, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import traduction_nl   # version néerlandaise (site/nl/...), textes dans outils/traduction_nl.py
from PIL import Image, ImageDraw
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
GIT=os.path.basename(P[:-1])=='sources'; D=os.path.dirname(P[:-1])+'/' if GIT else P+'site/'   # dépôt GitHub : les sources sont dans sources/
JEUX=['memory','objet-casse','coloriage','puzzle']
APPVER=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'VERSION')).read().strip()   # à augmenter à chaque nouvelle version (semver)
VERSION=time.strftime('%Y%m%d-%H%M%S')   # change à chaque construction -> l'iPad se met à jour
FONT=base64.b64encode(open(P+'memory/outils/fredoka.woff2','rb').read()).decode()
GF=re.compile(r'<link rel="preconnect" href="https://fonts.googleapis.com">\s*<link href="https://fonts.googleapis.com/css2\?family=Fredoka[^>]*>')
def head(rel):
    return (f'<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">\n'
            f'<link rel="apple-touch-icon" href="{rel}icon-180.png">\n<link rel="icon" href="{rel}icon-180.png">\n<link rel="manifest" href="{rel}manifest.webmanifest">\n'
            "<style>@font-face{font-family:'Fredoka';font-style:normal;font-weight:300 700;font-display:swap;src:url(data:font/woff2;base64,"+FONT+") format('woff2')}</style>")
BACK=('<style>#home{position:relative}.hubback{position:absolute;z-index:50;left:max(10px,env(safe-area-inset-left));top:max(10px,env(safe-area-inset-top));'
      'width:50px;height:50px;border-radius:50%;background:#fff;display:grid;place-items:center;font-size:26px;text-decoration:none;box-shadow:0 5px 0 #2b23501f}</style>'
      '<a class="hubback" href="../index.html" aria-label="Tous les jeux">🎲</a>')
# Langue : choix FR/NL au premier lancement (accueil), bouton FR/NL sur l'accueil et dans chaque jeu (aussi en pleine partie).
# Choix gardé dans localStorage 'jeux-langue'. Changer de langue = ouvrir la même page dans l'autre langue.
LSTYLE=("<style>.langb{font-family:inherit;font-weight:700;letter-spacing:.5px;color:#2b2350;cursor:pointer}"
  ".langfix,.langhome{position:fixed;z-index:60;right:max(12px,env(safe-area-inset-right));top:max(12px,env(safe-area-inset-top));height:50px;min-width:64px;padding:0 14px;border:0;border-radius:25px;background:#fff;font-size:21px;box-shadow:0 5px 0 #2b23501f}"
  ".langhome{position:absolute;right:max(10px,env(safe-area-inset-right));top:max(10px,env(safe-area-inset-top))}"
  ".ib.langb{font-size:19px}@media (max-width:560px){.ib.langb{display:none}}"   # iPhone : barre de jeu trop pleine, le bouton reste sur l'accueil du jeu
  ".langov{position:fixed;inset:0;z-index:7000;display:none;align-items:center;justify-content:center;background:#2b235077;padding:16px}.langov.on{display:flex}"
  ".langov .lc{background:#fff;border-radius:36px;padding:26px 30px;text-align:center;box-shadow:0 12px 0 #2b235033;display:flex;flex-direction:column;gap:20px;align-items:center;max-width:94vw;color:#2b2350;font-family:Fredoka,system-ui,sans-serif;font-weight:600}"
  ".langov h2{margin:0;font-size:clamp(26px,5dvh,40px);line-height:1.15}.langov .lr{display:flex;gap:16px;flex-wrap:wrap;justify-content:center}"
  ".langov .lb{border:0;font:inherit;font-weight:700;font-size:clamp(24px,4.5dvh,36px);padding:14px 34px;border-radius:34px;color:#fff;box-shadow:0 7px 0 #0003;cursor:pointer}"
  ".langov .lb:active{transform:translateY(4px)}</style>")
def lscript(lang,href,main):
    other='nl' if lang=='fr' else 'fr'
    q='Nederlands?' if other=='nl' else 'Français ?'
    return LSTYLE+"<script>(()=>{const L='%s',O='%s',HREF='%s',MAIN=%s,Q='%s';" % (lang,other,href,'true' if main else 'false',q) + """
const g=k=>{try{return localStorage.getItem(k)}catch(e){return null}},st=(k,v)=>{try{localStorage.setItem(k,v)}catch(e){}};
const go=()=>{st('jeux-langue',O);if(!MAIN&&typeof PL!=='undefined')try{sessionStorage.setItem('jeux-langswitch','1')}catch(e){}location.href=HREF};
const ov=document.createElement('div');ov.className='langov';document.body.append(ov);
ov.onclick=e=>{const b=e.target.closest('[data-a],[data-l]');if(!b){if(e.target===ov&&!ov.dataset.first)ov.classList.remove('on');return}
  if(b.dataset.l){if(b.dataset.l===L){st('jeux-langue',L);ov.classList.remove('on');delete ov.dataset.first}else go();return}
  if(b.dataset.a==='y')go();else ov.classList.remove('on')};
if(MAIN){const c=g('jeux-langue');
  if(!c){ov.dataset.first=1;ov.innerHTML='<div class="lc"><h2>Choisis ta langue<br>Kies je taal</h2><div class="lr"><button class="lb" data-l="fr" style="background:#2f6fdf">Français</button><button class="lb" data-l="nl" style="background:#ff922b">Nederlands</button></div></div>';ov.classList.add('on')}}
else st('jeux-langue',L);
// en pleine partie on demande d'abord (la partie en cours s'arrête) ; sur un accueil on change tout de suite
document.addEventListener('click',e=>{if(!e.target.closest('.langb'))return;const gm=document.getElementById('game');
  if(gm&&gm.classList.contains('on')){ov.innerHTML='<div class="lc"><h2>'+Q+'</h2><div class="lr"><button class="lb" data-a="y" style="background:#2fbf71" aria-label="OK">✔</button><button class="lb" data-a="n" style="background:#ff6b6b" aria-label="X">✖</button></div></div>';ov.classList.add('on')}else go()});
})()</script>"""
def page(src,rel,back,lang='fr',href='',main=False,nom=None):
    s=open(src).read(); assert GF.search(s),src
    if lang=='nl': s=traduction_nl.traduire(nom,s)
    s=GF.sub(lambda m:head(rel),s,1)
    other='NL' if lang=='fr' else 'FR'
    if main:   # redirection immédiate si l'autre langue a été choisie
        s=s.replace('</head>',"<script>try{if(localStorage.getItem('jeux-langue')==='%s')location.replace('%s')}catch(e){}</script>\n</head>" % (other.lower(),href),1)
        s=s.replace('<main>','<main><button class="langb langfix" aria-label="Langue / Taal">%s</button>' % other,1)
        # numéro de version (gestion sémantique majeure.mineure.correctif, source unique : outils/VERSION)
        s=s.replace('</main>','<p class="appver" style="margin:0;font-size:14px;color:#2b2350;opacity:.6">%s %s</p></main>' % ('Version' if lang=='fr' else 'Versie',APPVER),1)
    if back:
        m=re.search(r'<section class="scr on" id="home">',s); assert m,src
        s=s[:m.end()]+BACK+'<button class="langb langhome" aria-label="Langue / Taal">%s</button>' % other+s[m.end():]
        m=re.search(r'<button class="ib" id="(bSnd|snd2)"',s); assert m,src
        s=s[:m.start()]+'<button class="ib langb" aria-label="Langue / Taal">%s</button>' % other+s[m.start():]
    s=s.replace('</body>',lscript(lang,href,main)+'\n</body>',1)
    s=s.replace('</body>',f"<script>if('serviceWorker' in navigator&&location.protocol.startsWith('http'))navigator.serviceWorker.register('{rel}sw.js',{{scope:'{rel or './'}'}})</script>\n</body>",1)
    return s
def icon(S):
    im=Image.new('RGB',(S,S),'#5ec8f2');d=ImageDraw.Draw(im);u=S/180
    d.rectangle([0,S*.74,S,S],fill='#7ed957');d.ellipse([S*.70,-S*.10,S*1.08,S*.28],fill='#ffd23f')
    c=Image.new('RGBA',(int(64*u),int(86*u)),(0,0,0,0));cd=ImageDraw.Draw(c)
    cd.rounded_rectangle([0,0,c.width-1,c.height-1],radius=12*u,fill='#ff6b6b',outline='white',width=int(5*u))
    cd.ellipse([c.width*.3,c.height*.35,c.width*.7,c.height*.65],fill='white')
    c=c.rotate(-10,expand=True,resample=Image.BICUBIC);im.paste(c,(int(18*u),int(52*u)),c)
    v=[(100,40),(136,40),(136,52),(146,70),(160,100),(150,140),(86,140),(76,100),(90,70),(100,52)]
    d.polygon([(x*u,y*u) for x,y in v],fill='#ffd23f',outline='#2b2350',width=int(5*u))
    d.line([(x*u,y*u) for x,y in [(120,40),(112,64),(126,80),(114,104),(124,124),(118,140)]],fill='#2b2350',width=int(4*u),joint='curve')
    return im
for x in (JEUX+['nl'] if GIT else ['']): shutil.rmtree(D+x,ignore_errors=True)   # dans le dépôt, ne vider que les dossiers construits
os.makedirs(D,exist_ok=True)
icon(180).save(D+'icon-180.png');icon(512).save(D+'icon-512.png')
open(D+'index.html','w').write(page(P+'accueil/index.html','',False,'fr','nl/index.html',True))
os.makedirs(D+'nl');open(D+'nl/index.html','w').write(page(P+'accueil/index.html','../',False,'nl','../index.html',True,'accueil'))
files=['./','index.html','nl/','nl/index.html','manifest.webmanifest','icon-180.png','icon-512.png']
for j in JEUX:
    os.makedirs(D+j);open(D+j+'/index.html','w').write(page(P+j+'/index.html','../',True,'fr','../nl/'+j+'/index.html'));files+=[j+'/',j+'/index.html']
    os.makedirs(D+'nl/'+j);open(D+'nl/'+j+'/index.html','w').write(page(P+j+'/index.html','../../',True,'nl','../../'+j+'/index.html',nom=j));files+=['nl/'+j+'/','nl/'+j+'/index.html']
json.dump({"name":"Les jeux des petits","short_name":"Jeux","start_url":"./","scope":"./","display":"fullscreen","orientation":"any","background_color":"#5ec8f2","theme_color":"#5ec8f2","lang":"fr",
  "icons":[{"src":"icon-180.png","sizes":"180x180","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png","purpose":"any"}]},open(D+'manifest.webmanifest','w'),ensure_ascii=False,indent=1)
open(D+'sw.js','w').write(f"""const V='jeux-{VERSION}';const F={json.dumps(files)};
self.addEventListener('install',e=>{{e.waitUntil(caches.open(V).then(c=>c.addAll(F)).then(()=>self.skipWaiting()))}});
self.addEventListener('activate',e=>{{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V&&x.startsWith('jeux-')).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))}});
self.addEventListener('fetch',e=>{{if(e.request.method!=='GET')return;e.respondWith(caches.match(e.request,{{ignoreSearch:true}}).then(r=>r||fetch(e.request).then(n=>{{const c=n.clone();caches.open(V).then(x=>x.put(e.request,c));return n}}).catch(()=>caches.match('index.html'))))}});
""")
if GIT: open(D+'.nojekyll','w').close()
else:
    open(D+'LISEZ-MOI.txt','w').write("""LES JEUX DES PETITS - VERSION IPAD (hors ligne, plein écran)

Ce dossier contient l'accueil et tous les jeux (Memory, Recolle l'objet, Colorie !, Puzzle),\nen français et en néerlandais (dossier nl/). La langue se choisit au premier lancement.
1. Sur le Mac, ouvre https://app.netlify.com/drop (compte gratuit).
2. Glisse le dossier « site » entier dans la page. Netlify donne une adresse
   du type https://quelque-chose.netlify.app.
3. Sur l'iPad, ouvre cette adresse dans Safari.
4. Bouton Partager, puis « Sur l'écran d'accueil ».
5. Lance une fois depuis l'icône avec le wifi, et ouvre chaque jeu une fois.
   Ensuite tout marche en plein écran, même sans Internet.
Mise à jour : reglisse le nouveau dossier « site » sur le même site Netlify.
""")
    with zipfile.ZipFile(P+'site-ipad.zip','w',zipfile.ZIP_DEFLATED) as z:
        for r,_,fs in os.walk(D):
            for f in fs: z.write(os.path.join(r,f),'site/'+os.path.relpath(os.path.join(r,f),D))
print('ok',VERSION,files)
