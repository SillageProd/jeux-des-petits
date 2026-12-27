# Traduction néerlandaise (Belgique, Vlaams courant pour enfants de 3 à 8 ans) des jeux.
# Utilisé par build-site.py : la version française reste la source, la version NL est produite
# à la construction (site/nl/...). Chaque texte français doit exister dans la source, sinon la
# construction s'arrête et dit lequel manque (texte français modifié -> adapter la ligne ici).
# Ajouter un texte dans un jeu = ajouter sa traduction ici, sinon il restera en français dans la version NL.
import re

# Noms des objets / dessins (Recolle l'objet, Colorie !, Puzzle !) : 'nom FR' -> ('nom NL', pluriel ?)
NOMS = {
 'La tasse':('Het kopje',0),'Le vase':('De vaas',0),'La théière':('De theepot',0),"L'assiette":('Het bord',0),
 'La pomme':('De appel',0),'La poire':('De peer',0),'La fraise':('De aardbei',0),'La pastèque':('De watermeloen',0),
 'Le ballon':('De bal',0),'La voiture':('De auto',0),'La fusée':('De raket',0),'Le bateau':('De boot',0),
 'Le poisson':('De vis',0),'La coccinelle':('Het lieveheersbeestje',0),"L'escargot":('De slak',0),'Le hibou':('De uil',0),
 'Le réveil':('De wekker',0),'La lampe':('De lamp',0),"L'arrosoir":('De gieter',0),'La fleur':('De bloem',0),
 'La banane':('De banaan',0),'Les cerises':('De kersen',1),"L'orange":('De appelsien',0),"L'ananas":('De ananas',0),
 'La toupie':('De tol',0),'Le tambour':('De trommel',0),'Le cerf-volant':('De vlieger',0),"L'avion":('Het vliegtuig',0),
 'La tortue':('De schildpad',0),'Le papillon':('De vlinder',0),'Le poussin':('Het kuikentje',0),'La baleine':('De walvis',0),
 'La chaise':('De stoel',0),'La table':('De tafel',0),'Le lit':('Het bed',0),'Le canapé':('De zetel',0),
 'La maison':('Het huis',0),'La fenêtre':('Het raam',0),'La bougie':('De kaars',0),'La cuillère':('De lepel',0),
 'La casserole':('De kookpot',0),'Le bol':('De kom',0),'Le verre':('Het glas',0),'La bouteille':('De fles',0),
 'Le parapluie':('De paraplu',0),'La botte':('De laars',0),'La chaussette':('De kous',0),'Le t-shirt':('Het T-shirt',0),
 'Le bonnet':('De muts',0),'La clé':('De sleutel',0),'Le livre':('Het boek',0),'Le crayon':('Het potlood',0),
 'La brosse à dents':('De tandenborstel',0),'Le seau':('De emmer',0),'Le panier':('De mand',0),'La télévision':('De televisie',0),
 'Le citron':('De citroen',0),'Le raisin':('De druiven',1),'Le kiwi':('De kiwi',0),'La pêche':('De perzik',0),
 'La prune':('De pruim',0),'La noix de coco':('De kokosnoot',0),'La framboise':('De framboos',0),'La mangue':('De mango',0),
 'La figue':('De vijg',0),'La grenade':('De granaatappel',0),'Les myrtilles':('De bosbessen',1),'La citrouille':('De pompoen',0),
 'La carotte':('De wortel',0),'La tomate':('De tomaat',0),'Le champignon':('De paddenstoel',0),'Le brocoli':('De broccoli',0),
 'Le poivron':('De paprika',0),'Le maïs':('De maïs',0),"L'aubergine":('De aubergine',0),'Les petits pois':('De erwtjes',1),
 'Le radis':('Het radijsje',0),"L'oignon":('De ajuin',0),'La pomme de terre':('De patat',0),'La noisette':('De hazelnoot',0),
 'Le train':('De trein',0),'Le camion':('De vrachtwagen',0),'Le robot':('De robot',0),'Le nounours':('De teddybeer',0),
 'Les cubes':('De blokken',1),'La guitare':('De gitaar',0),'La trompette':('De trompet',0),'Le xylophone':('De xylofoon',0),
 'Le yoyo':('De jojo',0),'Le hochet':('De rammelaar',0),'Le château':('Het kasteel',0),'Le cheval à bascule':('Het hobbelpaard',0),
 'Le vélo':('De fiets',0),"L'hélicoptère":('De helikopter',0),'Le tracteur':('De tractor',0),'La montgolfière':('De luchtballon',0),
 'Le sous-marin':('De duikboot',0),'Le bus':('De bus',0),'Le ballon de fête':('De ballon',0),'Le dé':('De dobbelsteen',0),
 'La raquette':('Het racket',0),'Le moulin à vent':('Het windmolentje',0),'La poupée russe':('De matroesjka',0),'La pelle':('De schop',0),
 'Le chat':('De poes',0),'Le chien':('De hond',0),'Le lapin':('Het konijn',0),'La souris':('De muis',0),
 'Le cochon':('Het varken',0),'La vache':('De koe',0),'Le mouton':('Het schaap',0),'Le canard':('De eend',0),
 'La poule':('De kip',0),'La grenouille':('De kikker',0),"L'ours":('De beer',0),'Le lion':('De leeuw',0),
 "L'éléphant":('De olifant',0),'La girafe':('De giraf',0),'Le singe':('De aap',0),'Le serpent':('De slang',0),
 "L'abeille":('De bij',0),'Le pingouin':('De pinguïn',0),'Le renard':('De vos',0),'Le hérisson':('De egel',0),
 'Le crabe':('De krab',0),'La pieuvre':('De octopus',0),"L'étoile de mer":('De zeester',0),'Le dinosaure':('De dinosaurus',0),
 'Le verre de jus':('Het glas sap',0),'La chaussure':('De schoen',0),'Le chapeau':('De hoed',0),'Le téléphone':('De telefoon',0),
 "L'ampoule":('De gloeilamp',0),'Le coussin':('Het kussen',0),'Le miroir':('De spiegel',0),'Le sac à dos':('De rugzak',0),
 'Les lunettes':('De bril',0),'Le tee-shirt':('Het T-shirt',0),'La robe':('Het kleedje',0),'La baignoire':('Het bad',0),
 'La poubelle':('De vuilbak',0),'Le frigo':('De frigo',0),'Le grille-pain':('De broodrooster',0),'Le citron vert':('De limoen',0),
 "L'abricot":('De abrikoos',0),'Le melon':('De meloen',0),'La clémentine':('De mandarijn',0),"L'avocat":('De avocado',0),
 'La papaye':('De papaja',0),'La noix':('De walnoot',0),'La châtaigne':('De kastanje',0),'Les olives':('De olijven',1),
 'La mûre':('De braam',0),'Les groseilles':('De rode bessen',1),'Le pamplemousse':('De pompelmoes',0),'Les dattes':('De dadels',1),
 'La carambole':('De stervrucht',0),'Le fruit du dragon':('De drakenvrucht',0),'Le litchi':('De lychee',0),'Le fruit de la passion':('De passievrucht',0),
 'La cacahuète':('De pinda',0),'Les mirabelles':('De mirabellen',1),'La poupée':('De pop',0),'La locomotive':('De locomotief',0),
 'La trottinette':('De step',0),'Le cube':('Het blokje',0),'Le ballon de baudruche':('De ballon',0),'Le canard de bain':('Het badeendje',0),
 'La couronne':('De kroon',0),'La baguette magique':('De toverstaf',0),'Le château de sable':('Het zandkasteel',0),'Le sifflet':('Het fluitje',0),
 'Le patin à roulettes':('De rolschaats',0),'Le toboggan':('De glijbaan',0),'Le cheval':('Het paard',0),'Le crocodile':('De krokodil',0),
 'Le dauphin':('De dolfijn',0),'Le zèbre':('De zebra',0),'Le panda':('De panda',0),'Le perroquet':('De papegaai',0),
 'Le requin':('De haai',0),'La méduse':('De kwal',0),
}
# Scènes du Puzzle
SCENES = {
 'Le salon':'De living','La cuisine':'De keuken','La chambre':'De slaapkamer','La salle de bain':'De badkamer',
 'Le jardin':'De tuin','Le goûter':'Het vieruurtje',"L'entrée":'De inkom','La télé':'De tv','Le marché':'De markt',
 'Le pique-nique':'De picknick','Le verger':'De boomgaard','La corbeille de fruits':'De fruitmand','Le potager':'De moestuin',
 'Le petit-déjeuner':'Het ontbijt',"L'île aux fruits":'Het fruiteiland',"L'arbre magique":'De toverboom',
 'La chambre de jeux':'De speelkamer','La plage':'Het strand','Le parc':'Het park',"L'espace":'De ruimte','La musique':'De muziek',
 'Le coffre à jouets':'De speelgoedkist','La route':'De weg',"L'anniversaire":'Het verjaardagsfeest','La ferme':'De boerderij',
 'Sous la mer':'Onder de zee','La forêt':'Het bos','La savane':'De savanne','La mare':'De vijver','La banquise':'Op het ijs',
 'La jungle':'De jungle','Le jardin des petites bêtes':'De tuin met beestjes',
}
THEMES = [("'Maison'","'Thuis'"),("'Fruits'","'Fruit'"),("'Jouets'","'Speelgoed'"),("'Animaux'","'Dieren'")]

# Module « plusieurs joueurs » (outils/joueurs.html), présent dans Colorie, Puzzle et Recolle
JOUEURS = [
 ('aria-label="Les joueurs"','aria-label="De spelers"'),("'aria-label','Les joueurs'","'aria-label','De spelers'"),
 ("n:nm||'joueur '+(i+1),N:nm||'Joueur '+(i+1)","n:nm||'speler '+(i+1),N:nm||'Speler '+(i+1)"),
 ('<span class="eq-lab">Qui joue ?</span>','<span class="eq-lab">Wie speelt er?</span>'),
 ("p.N:'Tout seul')","p.N:'Alleen')"),
 ('<h2>Qui joue ?</h2><p>Combien de joueurs ?</p>','<h2>Wie speelt er?</h2><p>Met hoeveel spelers?</p>'),
 ('<small>Tout seul</small>','<small>Alleen</small>'),
 ('aria-label="${k} joueurs"><b>${k}</b><small>joueurs</small>','aria-label="${k} spelers"><b>${k}</b><small>spelers</small>'),
 ('<h2>👥 Les joueurs</h2>','<h2>👥 De spelers</h2>'),
 ("'Chaque joueur joue à son tour. ':''}Touche ton animal pour le changer, écris ton prénom.","'Iedereen speelt om de beurt. ':''}Tik op je dier om het te veranderen en schrijf je naam."),
 ('aria-label="Choisir mon animal"','aria-label="Mijn dier kiezen"'),
 ('placeholder="Joueur ${i+1}"','placeholder="Speler ${i+1}"'),
 ('aria-label="Retirer"','aria-label="Weg doen"'),
 ('＋ Ajouter un joueur','＋ Nog een speler'),
 ("\"▶ C'est parti !\":'▶ On continue !'","\"▶ Daar gaan we!\":'▶ We spelen verder!'"),
 ('aria-label="Choisis ton animal"','aria-label="Kies je dier"'),
 ('<p>Choisis ton animal</p>','<p>Kies je dier</p>'),('<p>et ta couleur</p>','<p>en je kleur</p>'),
 ('aria-label="Couleur ${k+1}"','aria-label="Kleur ${k+1}"'),
 ("C'est moi ! ✔",'Dat ben ik! ✔'),
 ('À toi, ${p.n} !','Jouw beurt, ${p.n}!'),('À toi, ${esc(p.n)} !</span></div>','Jouw beurt, ${esc(p.n)}!</span></div>'),
 ("`Bravo ${p.n} !`:'Bravo !'","`Goed zo, ${p.n}!`:'Goed zo!'"),
]
SON = [("'🔊 Son : oui':'🔇 Son : non'","'🔊 Geluid: aan':'🔇 Geluid: uit'"),('aria-label="Son"','aria-label="Geluid"'),
       ('aria-label="Oui"','aria-label="Ja"'),('aria-label="Non"','aria-label="Nee"')]

PAGES = {
 'accueil': [
  ('<html lang="fr">','<html lang="nl">'),
  ('content="Jeux des petits"','content="Spelletjes"'),
  ('<title>Les jeux des petits</title>','<title>Spelletjes voor kleintjes</title>'),
  ('<h1>Les jeux des petits</h1>','<h1>Spelletjes voor kleintjes</h1>'),
  ("['Recolle l\\'objet',","['Maak het weer heel',"),
  ("['Colorie !',","['Kleuren!',"),
  ("['Puzzle',","['Puzzel',"),
  ('Jouer ▶','Spelen ▶'),
 ],
 'memory': [
  ('<html lang="fr">','<html lang="nl">'),
  ('<title>Memory des petits</title>','<title>Memory voor kleintjes</title>'),
  ('Qui joue ?','Wie speelt er?'),('Quelles cartes ?','Welke kaartjes?'),('Combien de cartes ?','Hoeveel kaartjes?'),
  ('▶ Jouer','▶ Spelen'),('aria-label="Joueurs"','aria-label="Spelers"'),('aria-label="Son"','aria-label="Geluid"'),
  ('Tu veux quitter la partie ?','Wil je stoppen met spelen?'),('Les cartes trouvées seront perdues.','De gevonden kaartjes ben je dan kwijt.'),
  ('▶ Non, je joue !','▶ Nee, ik speel verder!'),('🏠 Oui, quitter','🏠 Ja, stoppen'),
  ('👥 Les joueurs','👥 De spelers'),('Touche un prénom pour le changer, ✕ pour retirer un joueur.','Tik op een naam om hem te veranderen, ✕ om een speler weg te doen.'),
  ('▶ On continue !','▶ We spelen verder!'),('Choisis ton animal','Kies je dier'),('et ta couleur','en je kleur'),("C'est moi ! ✔",'Dat ben ik! ✔'),
  ("'Animaux'","'Dieren'"),("'Objets'","'Dingen'"),("'Chiffres'","'Cijfers'"),("'Mélange'","'Mix'"),
  ('<span class="nb">cartes</span>','<span class="nb">kaartjes</span>'),
  ("('Joueur '+(i+1))","('Speler '+(i+1))"),('placeholder="Joueur ${i+1}"','placeholder="Speler ${i+1}"'),
  ("'🎵 Musique : oui':'🔇 Musique : non'","'🎵 Muziek: aan':'🔇 Muziek: uit'"),
  ('aria-label="Choisir mon personnage"','aria-label="Mijn figuurtje kiezen"'),('aria-label="Retirer"','aria-label="Weg doen"'),
  ('＋ Ajouter un joueur','＋ Nog een speler'),('aria-label="Couleur ${k+1}"','aria-label="Kleur ${k+1}"'),('aria-label="Carte ${i+1}"','aria-label="Kaartje ${i+1}"'),
  ("first?'C\\'est parti !':''","first?'Daar gaan we!':''"),
  ('À toi, ${esc(pname(i))} !','Jouw beurt, ${esc(pname(i))}!'),
  ('<span>Bravo ${esc(pname(i))} !<small>Rejoue encore 🎉</small>','<span>Goed zo, ${esc(pname(i))}!<small>Je mag nog eens 🎉</small>'),
  ('<h2>Bravo ${esc(pname(0))} !</h2>','<h2>Goed zo, ${esc(pname(0))}!</h2>'),
  ("${G.total} paires en ${G.tries} essais${rec&&best?'<br>🏆 Nouveau record !':best?'<br>Record : '+best+' essais':''}",
   "${G.total} paren in ${G.tries} beurten${rec&&best?'<br>🏆 Nieuw record!':best?'<br>Record: '+best+' beurten':''}"),
  ("'Égalité !':'Bravo '+esc(pname(winners[0]))+' !'","'Gelijkspel!':'Goed zo, '+esc(pname(winners[0]))+'!'"),
  ('↻ Rejouer','↻ Opnieuw'),('🃏 Autres cartes','🃏 Andere kaartjes'),
  ("'  ·  '+G.tries+' essais'","'  ·  '+G.tries+' beurten'"),
 ],
 'coloriage': [
  ('<html lang="fr">','<html lang="nl">'),('<title>Colorie !</title>','<title>Kleuren!</title>'),('<h1>Colorie !</h1>','<h1>Kleuren!</h1>'),
  ('aria-label="Autre dessin"','aria-label="Andere tekening"'),("✔ J'ai fini",'✔ Ik ben klaar'),('aria-label="Tout effacer"','aria-label="Alles uitvegen"'),
  ('aria-label="Couleurs"','aria-label="Kleuren"'),('Tu as fini ton dessin ?','Is je tekening klaar?'),('<p>Tout effacer ?</p>','<p>Alles uitvegen?</p>'),
  ("['Rouge',","['Rood',"),("['Orange',","['Oranje',"),("['Jaune',","['Geel',"),("['Vert clair',","['Lichtgroen',"),("['Vert',","['Groen',"),
  ("['Bleu ciel',","['Lichtblauw',"),("['Bleu',","['Blauw',"),("['Violet',","['Paars',"),("['Rose',","['Roze',"),("['Marron',","['Bruin',"),
  ("['Gris',","['Grijs',"),("['Blanc',","['Wit',"),
  ("'🔊 Son':'🔇 Son'","'🔊 Geluid':'🔇 Geluid'"),
 ]+SON[1:],
 'objet-casse': [
  ('<html lang="fr">','<html lang="nl">'),("<title>Recolle l'objet !</title>",'<title>Maak het weer heel!</title>'),("<h1>Recolle l'objet !</h1>",'<h1>Maak het weer heel!</h1>'),
  ('Quels objets ?','Welke dingen?'),('Combien de morceaux ?','Hoeveel stukjes?'),('Jouer ▶','Spelen ▶'),
  ('aria-label="Accueil"','aria-label="Terug"'),('aria-label="Aide"','aria-label="Hulp"'),('aria-label="Réécouter le nom"','aria-label="Naam nog eens horen"'),
  ('aria-label="Objets réparés"','aria-label="Gemaakte dingen"'),('<p>Tu veux arrêter ?</p>','<p>Wil je stoppen?</p>'),
  ('<span class="nb">morceaux</span>','<span class="nb">stukjes</span>'),
  # voix néerlandaise : nl-BE, sinon nl-NL, sinon une autre voix nl
  ("filter(x=>/^fr/i.test(x.lang));VOICE=v.find(x=>/fr[-_]BE/i.test(x.lang))||v.find(x=>/fr[-_]FR/i.test(x.lang))",
   "filter(x=>/^nl/i.test(x.lang));VOICE=v.find(x=>/nl[-_]BE/i.test(x.lang))||v.find(x=>/nl[-_]NL/i.test(x.lang))"),
  ("u.lang=VOICE?VOICE.lang:'fr-FR'","u.lang=VOICE?VOICE.lang:'nl-BE'"),
  ("${fem===2?'sont réparées':'est réparé'+(fem?'e':'')}","${fem===2?'zijn weer heel':'is weer heel'}"),
  ("'Encore ▶'","'Nog eens ▶'"),
 ]+SON,
 'puzzle': [
  ('<html lang="fr">','<html lang="nl">'),('<title>Puzzle !</title>','<title>Puzzel!</title>'),('<h1>Puzzle !</h1>','<h1>Puzzel!</h1>'),
  ('Quelles images ?','Welke prenten?'),('Combien de pièces ?','Hoeveel stukjes?'),('Jouer ▶','Spelen ▶'),
  ('aria-label="Accueil"','aria-label="Terug"'),('aria-label="Aide"','aria-label="Hulp"'),('aria-label="Voir le modèle"','aria-label="Voorbeeld bekijken"'),
  ('aria-label="Pièces posées"','aria-label="Gelegde stukjes"'),('aria-label="Puzzles finis"','aria-label="Klare puzzels"'),
  ('<p>Tu veux arrêter ?</p>','<p>Wil je stoppen?</p>'),('<span class="nb">pièces</span>','<span class="nb">stukjes</span>'),
  ('Tu as fini le puzzle 🎉','De puzzel is klaar 🎉'),("'Encore ▶'","'Nog eens ▶'"),
 ]+SON,
}
AVEC_JOUEURS = {'coloriage','objet-casse','puzzle'}
AVEC_NOMS = {'coloriage','objet-casse','puzzle'}

def _q(t):  # les deux écritures possibles d'une chaîne JS : 'L\'ours' ou "L'ours"
    return ["'"+t.replace("'","\\'")+"'", '"'+t+'"']

def traduire(page, s):
    manque = []
    def rep(a, b, s):
        if a not in s: manque.append(a); return s
        return s.replace(a, b)
    for a, b in PAGES[page]: s = rep(a, b, s)
    if page in AVEC_JOUEURS or page == 'accueil':   # module commun des joueurs (outils/joueurs.html)
        for a, b in JOUEURS: s = rep(a, b, s)
    if page in AVEC_JOUEURS:
        for a, b in THEMES: s = rep(a, b, s)
    if page in AVEC_NOMS:
        for fr, (nl, pl) in NOMS.items():
            for q in _q(fr):
                # nom suivi éventuellement du genre (0/1/2) : en NL seul le pluriel compte (2)
                s = re.sub(re.escape(q) + r',(\s*)([0-9])\b', lambda m: "'"+nl+"',"+m.group(1)+('2' if pl else '0'), s)
                s = s.replace(q + ',', "'"+nl+"',")
    if page == 'puzzle':
        for fr, nl in SCENES.items():
            for q in _q(fr):
                s = s.replace('[' + q + ',', "['"+nl+"',")
    if manque:
        raise SystemExit('traduction NL de %s : texte français introuvable (à mettre à jour dans outils/traduction_nl.py) :\n  ' % page + '\n  '.join(manque))
    return s
