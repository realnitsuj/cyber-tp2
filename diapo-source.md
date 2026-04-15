---
title: "TP2 : Aimless Onions"
subtitle: "Gestion de la cybersécurité et des données personnelles"
author: "Justin Bossard, Tom Paillet, Samuel Plet"
date: "15 avril 2026"
slideNumber: true
controls: false
theme: white
---

# Définitions préalables

## Concepts fondamentaux

:::: incremental
- **Routage en oignon (ex: Tor) :** Chiffrement en couches. Fonctionne par *circuits interactifs* (le client construit le chemin étape par étape).
- **Mixnet (ex: Loopix, Nym) :** Fonctionne par *messages asynchrones*. L'oignon complet est envoyé en une fois et mélangé aux autres pour empêcher l'analyse de trafic.
- **Consensus :** Registre global listant les adresses et clés publiques de tous les nœuds actifs.
::::

## Outils cryptographiques

:::: incremental
- **IBE (Chiffrement basé sur l'identité) :** Clé publique dérivée d'une chaîne de caractères arbitraire (ex: un identifiant), sans certificat.
- **HIBE (IBE Hiérarchique) :** Structure en arbre permettant de dériver mathématiquement des clés enfants à partir d'une clé parente.
- **Partage de secret $(k, a)$ :** Division d'un secret en $a$ parts, nécessitant un seuil de $k$ parts pour sa reconstruction.
::::

## Architecture et sécurité

:::: incremental
- **SURB (*Single-Use-Reply-Block*) :** En-tête précalculé permettant au destinataire de répondre anonymement à l'expéditeur.
::::

# Papier

##

> Aimless Onions: Mixing without Topology Information

**Auteurs :** Daniel Schadt, Christoph Coijanovic et Thorsten Strufe (Karlsruhe Institute of Technology).

<https://petsymposium.org/popets/2025/popets-2025-0131.php>


## Contexte et problématique

:::: incremental
- **Mixnets :** Anonymisation forte par chiffrement en oignon.
- **Problème :** La construction des chemins requiert le téléchargement du *consensus* (liste des nœuds et clés).
- **Scalabilité :** La taille du consensus croît linéairement avec le nombre de nœuds.
- **Impact :** Consommation de bande passante inadaptée aux clients légers ou aux usages asynchrones.
::::

## État de l'art

![](mixnet.svg)

## Contributions de l'article

:::: incremental
- **Aimless Onions :** Création d'oignons sans téléchargement de la topologie du réseau.
- Utilisation de paramètres publics de **taille fixe** (~3 KiB).
- **Sécurité :** Preuves formelles maintenues (indistinguabilité de queue et de couches).
- **Efficacité :** Jusqu'à 74% de bande passante économisée (pour 25 msg/h).
::::

## Architecture technique

:::: incremental
- **Identités virtuelles :** Sélection aléatoire dans un vaste espace de noms (ex: entiers 32 bits).
- **Chiffrement IBE :** Chiffrement direct des couches vers ces identités.
- **Partage de secret :** Génération collective des clés par les autorités. Une majorité honnête suffit.
- **HIBE :** Dérivation locale des clés via des préfixes communs pour optimiser la distribution.
::::

# Limitations

## Performances et fonctionnalités

:::: incremental
- **Collisions :** Risque de sélectionner des nœuds dupliqués (0,10% Tor, 4,13% Nym).
- **Surcoût de calcul :** Traitement ~450x plus lent que Sphinx, mais viable (< 30 ms/nœud).
- **Incompatibilité SURB :** Blocs de réponse anonymes impossibles (intégrité saut-par-saut).
::::

## Sécurité et architecture

:::: incremental
- **Vulnérabilité DoS :** La dissymétrie de charge (expéditeur/relais) facilite les attaques.
- **Hypothèse de confiance :** Sécurité dépendante d'une majorité stricte d'autorités honnêtes.
- **Fuite de métadonnées :** La résolution d'adresse (type DNS) expose le premier nœud.
::::

# Perspective choisie

##

:::: incremental
- **Perspective :** Utilisation d'une base quaternaire pour l'espace d'identité.
- **Justification :** L'actuelle base binaire impose une hiérarchie profonde, alourdissant la dérivation des clés par les nœuds.
- **Objectif :** Réduire de moitié la profondeur hiérarchique pour rééquilibrer le temps de calcul entre les autorités et les nœuds.
::::

# Démonstration

##

:::: incremental
- **Objectif :** Mesurer l'impact du changement de base sur la charge du relais.
- **Méthode :** Benchmark de dérivation cryptographique sur 1000 oignons ($2^{32}$ identités).
- Résultats (Base 2 vs Base 4) :
  - Profondeur de l'arbre : 32 niveaux → 16 niveaux.
  - Temps de calcul : ~5,9 s → ~3,0 s.
- **Conclusion :** Gain de performance de 50 %, validant techniquement la piste d'optimisation.
::::

# Merci de votre attention !
