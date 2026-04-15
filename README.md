# Aimless Onions - Analyse et Optimisation HIBE

Ce projet présente une analyse approfondie de l'article scientifique "Aimless Onions: Mixing without Topology Information". Il inclut une étude des limitations du protocole original et propose une perspective d'optimisation basée sur la modification de la structure de l'arbre d'identités (passage d'une base binaire à une base quaternaire).

## Contenu du dépôt

- `demo.py` : Script Python simulant le gain de performance cryptographique et la réduction de bande passante.
- `diapo-source.md` : Source Markdown de la présentation (format Pandoc/Reveal.js).
- `mixnet.svg` : Schéma comparatif des architectures de réseaux d'anonymisation.
- `diapo-revealjs.html` : Présentation exportée.

## Utilisation

### Exécuter la démonstration technique

Le script `demo.py` simule le problème de bande passante des réseaux actuels et mesure le gain de temps de calcul pour un relais lors du passage à une hiérarchie HIBE en base 4.

```bash
python demo.py
```

### Générer les diapositives

La présentation est conçue pour être compilée avec Pandoc. Utilisez la commande Docker suivante pour générer le fichier HTML (Reveal.js) à partir du fichier source :

```bash
docker run --rm --volume "`pwd`:/data:z" --user `id -u`:`id -g` \
    pandoc/core -t revealjs -s diapo-source.md \
    --slide-level=2 \
    --embed-resources \
    --standalone \
    -o diapo-revealjs.html
```

## Auteurs

- Justin Bossard
- Tom Paillet
- Samuel Plet

*Projet réalisé dans le cadre du cours de Gestion de la cybersécurité et des données personnelles (UQAC, 2026).*
