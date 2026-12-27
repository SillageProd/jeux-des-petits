# Injecte le module commun « plusieurs joueurs » (outils/joueurs.html) dans les jeux.
# Usage : python3 outils/joueurs-inject.py  (à relancer après toute modification de joueurs.html)
import re,os
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
JEUX=['accueil','objet-casse','coloriage','puzzle']   # le Memory garde son code mais lit la même liste ('jeux-equipe')
mod=open(P+'outils/joueurs.html').read().strip()
for j in JEUX:
    f=P+j+'/index.html';s=open(f).read()
    if '<!--JOUEURS:debut' in s:
        s=re.sub(r'<!--JOUEURS:debut.*?<!--JOUEURS:fin-->',lambda m:mod,s,count=1,flags=re.S)
    else:
        i=s.index('\n<script>\n');s=s[:i+1]+mod+'\n'+s[i+1:]
    open(f,'w').write(s);print('ok',j)
