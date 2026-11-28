---
name: bmf-publier-maintenant
description: >-
  Sort UNE publication prête aujourd'hui, en moins de 15 minutes, à partir de ce qui existe déjà
  (une photo, un rush, une ancienne vidéo) — sans nouveau tournage, sans nouvel outil, sans clé
  payante. Utiliser quand le compte est silencieux depuis plusieurs jours, quand l'utilisateur dit
  « je n'ai rien publié », « il faut que je poste », « vite », « rien à publier », ou quand une
  session s'est accumulée en plans sans qu'aucun contenu ne sorte.
---

# Publier maintenant — Bazin Mari Falah

Cette skill existe contre un échec précis et mesuré : entre le 19 octobre et le 25 novembre 2026,
@bazinmarifalah a reçu une méthode virale, un tableau de suivi, un profil réécrit, trois scripts,
un guide de tournage et un studio — et **n'a rien publié pendant 37 jours**. Le taux de likes est
à 8,8 % : ce qui sort plaît. Rien ne sortait.

Le but n'est pas la meilleure publication possible. C'est **une publication, aujourd'hui**. Une
vidéo moyenne publiée bat une excellente vidéo qui n'existe pas.

## Règles dures

1. **Un seul livrable.** Un post. Pas une série, pas une semaine, pas trois variantes. Si
   l'utilisateur en veut plus, finir celui-ci d'abord puis passer à
   `bmf-programmer-metricool`.
2. **Zéro nouveau tournage.** On travaille avec ce qui existe. Si vraiment rien n'existe, le seul
   tournage autorisé est **un plan de 10 secondes** filmé au téléphone, décrit en une phrase.
3. **Zéro outil payant.** Pas d'Arcads, pas de crédits. Tout est local et gratuit.
4. **Budget de 15 minutes.** Si une étape déborde, prendre l'option la plus rapide et le dire.
   Dépasser le budget, c'est retomber dans le motif qu'on essaie de casser.
5. **Rien d'inventé.** Pas de prix, d'avis, de stock ni de durabilité qui ne soit vérifiable.
6. **Ne pas proposer d'amélioration avant que ce soit publiable.** Les idées d'amélioration
   arrivent après le livrable, jamais à la place.

## Étape 1 — Inventaire (2 minutes)

Chercher, dans cet ordre, et s'arrêter au premier trouvé :

```bash
ls references/products/ references/influencers/ 2>/dev/null
ls outputs/ -R 2>/dev/null | head -40
```

Puis demander en une seule question, sans liste à rallonge :
« Qu'est-ce que vous avez sous la main, là ? Une photo de tissu, une vidéo pas montée, un ancien
rush ? »

## Étape 2 — Choisir le format le plus court

Le format se déduit de l'actif, pas d'une préférence.

| Vous avez | Format | Skill | Temps |
|---|---|---|---|
| **1 photo de tissu** | Carrousel TikTok mode photo, 6-8 diapos | `bmf-carrousel-photos` | ~8 min |
| **Plusieurs photos** | Carrousel, ou vidéo produit animée | `bmf-carrousel-photos` / `bmf-video-depuis-photos` | 8-15 min |
| **1 rush non monté** | Montage auto + sous-titres | `bmf-montage-auto` | ~12 min |
| **1 vidéo déjà publiée** | Nouvelle couverture + nouvelle accroche, republiée | `bmf-couverture-tiktok` | ~5 min |
| **Rien** | 1 plan de 10 s filmé maintenant : froisser le tissu, le dérouler dans la lumière | — | ~5 min |

Le carrousel est le défaut quand le choix est ouvert : il ne demande ni tournage, ni voix, ni
montage, et il s'enregistre — un enregistrement pèse lourd dans la distribution.

## Étape 3 — Produire

Lancer la skill choisie et aller jusqu'au fichier. Ne pas revenir vers l'utilisateur entre les
étapes : il reçoit le résultat, pas le déroulé.

Les non-négociables du rendu :
- **9:16, 1080 × 1920.** Texte dans le tiers supérieur ou médian : TikTok masque le bas et la
  droite avec son interface.
- **4 à 6 hashtags.** Sur les 12 vidéos d'octobre, une seule en avait — c'est la plus vue, 375
  contre 184 de médiane. `#bazin #bazinriche #modeafricaine #tiktokburkina` + un de circonstance.
- **Un appel WhatsApp**, une seule fois, à la fin.

## Étape 4 — Livrer

`SendUserFile` les fichiers, dans l'ordre, puis dans la réponse :
1. La légende prête à coller, hashtags inclus, en bloc de code.
2. L'heure de publication : **10 h ou 18 h**, heure de Ouaga. Si l'une des deux est déjà passée,
   dire laquelle viser aujourd'hui ; si les deux sont passées, dire 10 h demain plutôt que de
   pousser une publication à minuit — quatre des douze vidéos d'octobre sont parties entre 22 h et
   1 h, au creux de l'audience.
3. Une phrase, une seule, sur la suite possible. Pas un programme.

## Étape 5 — Noter

Ajouter au Changelog de `MASTER_CONTEXT.md` : date, format produit, à partir de quel actif. C'est
ce qui permet de voir, dans un mois, si la cadence a vraiment repris.

## Le piège à éviter

Le réflexe naturel est d'améliorer : « on pourrait aussi faire une version B », « il faudrait
d'abord la clé API », « ce serait mieux avec un vrai tournage ». Chacune de ces phrases ajoute un
jour de silence. Elles sont toutes vraies et toutes hors sujet ici.

Si l'utilisateur part sur une amélioration avant que le post soit sorti, répondre une phrase :
« On publie celui-là d'abord, et on fait ça juste après. » Puis finir le livrable.
