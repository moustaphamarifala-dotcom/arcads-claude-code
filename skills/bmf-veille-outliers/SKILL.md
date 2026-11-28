---
name: bmf-veille-outliers
description: >-
  Va chercher ce qui marche vraiment en ce moment dans la mode africaine et le tissu, hors du
  compte de Bazin Mari Falah : vidéos TikTok et Reels qui explosent au-dessus de la médiane de
  leur créateur (vidIQ), sons qui montent, comptes à surveiller — puis les traduit en 5 idées
  tournables avec l'archétype d'accroche. Utiliser pour « qu'est-ce qui marche en ce moment »,
  « trouve-moi des idées », « que font les concurrents », « quel son utiliser », une panne
  d'inspiration, ou la préparation d'une semaine de contenu.
---

# Veille outliers — Bazin Mari Falah

Les autres skills regardent **vos** vidéos. Celle-ci regarde **celles des autres**, avec des
données réelles, et en rapporte des idées tournables.

Un *outlier* est une publication qui dépasse nettement la médiane habituelle de son créateur. Ce
n'est pas « une vidéo avec beaucoup de vues » : un million de vues sur un compte à dix millions
d'abonnés n'apprend rien. Un outlier isole **le format qui a fonctionné**, indépendamment de la
taille du compte — c'est précisément ce qui est copiable par un petit compte.

## Coût — à annoncer avant d'appeler

Les outils vidIQ sont **payants, 5 crédits par appel**. Une veille complète en fait 2 à 4, soit
**10 à 20 crédits estimés**. Annoncer le total avant le premier appel et attendre l'accord.
Présenter ce total comme une **estimation** et renvoyer l'utilisateur à son compte vidIQ pour le
solde exact.

## Déroulé

### 1. Les outliers du secteur

`mcp__vidIQ__vidiq_instagram_tiktok_outlier_search`

Deux champs sont obligatoires et le second a une forme stricte :

```
query:         "bazin riche, tissu africain, mode traditionnelle ouest-africaine"
audienceQuery: "Culture/Region: Afrique de l'Ouest / Burkina Faso, diaspora francophone;
                Global: false;
                Demographics: femmes et hommes 25-50, mariages et fêtes, achat de tissu
                haut de gamme;"
```

Réglages utiles :
- `embeddingType` : `concept` pour des idées complètes, `hook` pour les trois premières secondes,
  `format` pour un gabarit de production réutilisable quel que soit le sujet. **Faire deux appels
  — `hook` puis `format` — apprend plus qu'un seul en `concept`.**
- `descriptionLanguage: ["fr"]` d'abord. Si la moisson est maigre, relancer sans filtre de langue :
  un format muet ou visuel se copie quelle que soit la langue de la légende.
- `followersMax` : plafonner vers 100 000 pour rester sur des comptes comparables. Les méthodes
  d'un compte à 5 millions ne se transposent pas à 184 vues de médiane.
- `platforms` : laisser les deux. Un format qui perce sur Reels passe presque toujours sur TikTok.

**Règle de lecture — ne pas la sauter :** il faut **au moins deux outliers** montrant le même
mécanisme avant d'appeler ça un patron. Un seul, c'est un accident. Le dire à l'utilisateur quand
un motif ne repose que sur une vidéo.

### 2. Les sons qui montent

`mcp__vidIQ__vidiq_tiktok_trending_sound_search` avec `query: "mode africaine, tissu, mariage"`,
`sort: "rising"` (ce qui monte) plutôt que `popular` (ce qui est déjà saturé).

Un son en croissance porte encore ; un son au sommet est déjà partout. Retenir 2 ou 3 sons avec
leur lien TikTok.

**Réserve honnête :** sur un contenu dont la matière est sonore — le craquement du bazin, le
froissement — un son tendance **couvre la preuve**. Pour ces vidéos-là, recommander le son
d'origine et le dire.

### 3. Les comptes à surveiller

`mcp__vidIQ__vidiq_tiktok_account_discovery` pour trouver les comptes du créneau, puis
`mcp__vidIQ__vidiq_tiktok_profile` / `vidiq_tiktok_profile_videos` sur les deux ou trois plus
pertinents. Les noter dans `MASTER_CONTEXT.md` pour que la prochaine veille reparte de là.

### 4. Si vidIQ est indisponible

Ne pas inventer de données. Replis, dans l'ordre :
1. `mcp__Firecrawl__firecrawl_search` sur les hashtags et termes du créneau — donne des pages, pas
   des métriques de performance : le dire.
2. `mcp__Apify__search-actors` → un acteur de scraping TikTok, puis `call-actor`.
3. Demander à l'utilisateur 3 liens de vidéos qui l'ont marqué, et basculer sur
   `bmf-analyse-video-concurrent`, qui décortique une vidéo fournie.

Dans tous ces cas, annoncer clairement : ce sont des observations, pas des outliers mesurés.

## Livrable — 5 idées tournables

Pas un rapport. Cinq idées que l'utilisateur peut filmer cette semaine. Pour chacune :

| Champ | Contenu |
|---|---|
| **Le mécanisme** | Ce qui fait marcher l'outlier, en une phrase. Pas le sujet — le ressort. |
| **La preuve** | Les 2 outliers (liens + score) qui montrent le même mécanisme |
| **Version Bazin** | Comment il se transpose sur le tissu, concrètement |
| **Accroche** | Une ligne, avec son archétype nommé — voir `../arcads-ugc/prompting/hook-angles.md` |
| **Tournage** | Durée, nombre de plans, ce qu'il faut avoir sous la main |
| **Son** | Son tendance (lien) ou son d'origine, avec la raison |

Finir par **une** recommandation : laquelle tourner en premier, et pourquoi.

## Après

- Ajouter les comptes et les motifs retenus à `MASTER_CONTEXT.md` (note datée au Changelog).
- Enchaîner sur `bmf-publier-maintenant` pour sortir la première aujourd'hui, ou sur
  `bmf-programmer-metricool` pour caler la semaine.

## Ce que cette skill ne fait pas

Elle ne copie pas une vidéo plan par plan — c'est `bmf-analyse-video-concurrent`. Elle ne juge pas
vos propres vidéos — c'est `outliers` et `bmf-audit-tiktok`. Elle cherche dehors ce qui marche, et
le ramène sous forme tournable.
