# Les jeux des petits

Des jeux pour les enfants de 3 à 8 ans, en français et en néerlandais :

- **Memory** : retrouver les paires, de 8 à 32 cartes, de 1 à 6 joueurs
- **Recolle l'objet** : remettre en place les morceaux d'un objet cassé
- **Colorie !** : coloriage
- **Puzzle !** : de 8 à 64 pièces

## Jouer

https://sillageprod.github.io/jeux-des-petits/

Sur iPad ou iPhone : ouvrir cette adresse dans Safari, toucher Partager, puis « Sur l'écran d'accueil ». Après une première ouverture avec le wifi, les jeux marchent aussi sans Internet.

## Organisation

- `accueil/`, `memory/`, `objet-casse/`, `coloriage/`, `puzzle/` : les sources, en français
- `outils/` : la construction du site et la traduction néerlandaise
- `docs/` : le site construit, publié par GitHub Pages (ne pas le modifier à la main)

Après une modification des sources, reconstruire le site (Python 3 et Pillow) :

    python3 outils/build-site.py

La police Fredoka est distribuée sous licence SIL Open Font License 1.1.
