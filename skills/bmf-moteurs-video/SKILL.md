---
name: bmf-moteurs-video
description: >-
  Aiguille une demande vidéo vers le bon moteur connecté — Higgsfield pour générer un plan
  cinématographique, Descript pour monter et découper, OpusClip pour les sous-titres et le b-roll,
  Invideo pour un montage dirigé — en devisant le coût avant de lancer. Utiliser quand une vidéo
  dépasse ce que le téléphone et les skills locales peuvent faire : plan impossible à tourner,
  ralenti extrême, décor inexistant, long live à découper, doublage.
---

# Moteurs vidéo connectés

Les 50 skills vidéo BMF sont locales et gratuites : ffmpeg, Remotion, Whisper, Kokoro. Elles
couvrent la quasi-totalité des besoins. Celle-ci sert au reste — ce qu'un téléphone et un montage
local ne peuvent pas produire — en passant par les moteurs branchés sur le compte.

## Règle d'entrée : la route locale d'abord

Avant d'ouvrir cette skill, vérifier qu'aucune skill gratuite ne fait le travail.

| La demande | Route gratuite qui suffit |
|---|---|
| Monter un rush, couper les blancs, sous-titrer | `bmf-montage-auto`, `bmf-sous-titres-auto` |
| Vidéo produit depuis des photos | `bmf-video-depuis-photos` |
| Ralenti, upscale, étalonnage, détourage | `bmf-studio-ia-local` |
| Graphiques animés, prix, compteurs | `bmf-graphiques-animes`, `bmf-promo-animee` |
| Voix off | `bmf-voix-off-gratuite` (Kokoro, local) |
| Découper un live en clips | `bmf-decoupe-clips-viraux` |

**Si une de ces lignes correspond, fermer cette skill et prendre la route gratuite.** Payer pour ce
qui est déjà gratuit est une erreur, pas un choix de qualité.

## Règle d'argent : deviser, puis demander

1. **Toujours deviser avant de générer.** `mcp__higgsfield__estimate_video_cost` prend les mêmes
   `params` que `generate_video` et ne lance rien. Il renvoie un `quote_ref` : relancer ensuite
   avec `params: {"ref": "<quote_ref>"}` génère **exactement** la demande devisée, sans risque de
   retaper un paramètre et de changer le prix.
2. **Vérifier le solde** avec `mcp__higgsfield__balance` et l'annoncer.
3. **Ne jamais omettre la question des générations gratuites.** Sur `generate_video`, laisser
   `use_unlim` **non renseigné** : si le compte dispose d'un forfait couvrant le modèle, le serveur
   ne lance rien et renvoie `unlim_choice` — une question à poser à l'utilisateur avant de dépenser
   quoi que ce soit. La poser, attendre la réponse, puis rappeler avec le champ renseigné.
4. **Tout montant est une estimation.** Renvoyer à la plateforme du moteur pour le prix exact.
5. **Jamais plus d'une génération sans accord.** Un refus de génération gratuite ne se rattrape pas
   en basculant sur les crédits sans le dire.

## Choisir le moteur

| Besoin | Moteur | Entrée | Sortie |
|---|---|---|---|
| **Un plan qu'on ne peut pas tourner** — décor inexistant, mouvement de caméra impossible, ralenti extrême | Higgsfield `generate_video` | prompt, et une image de référence via `medias` | clip généré |
| **Monter / découper un long contenu** — live, interview, déballage d'une heure | Descript `create_social_clips` | un `project_id` Descript (importer d'abord avec `import_media`) | compositions de clips éditables, **pas** un fichier rendu |
| **Sous-titres, b-roll, export propre** | AI Producer (OpusClip) | la carte d'envoi `open_upload_card`, puis `wait_upload` | projet monté, export MP4 |
| **Montage dirigé au texte** | Invideo | brief | projet Invideo |
| **Noter une vidéo finie** | Higgsfield `virality_predictor` | `media_id` confirmé | tableau de bord | 

Pour la notation, utiliser la skill dédiée `bmf-note-avant-publication` plutôt que d'appeler
l'outil ici.

## Le passage obligé : mettre le fichier sur le moteur

Aucun de ces moteurs ne lit un chemin local. Pour Higgsfield :
`media_upload` → `curl -X PUT --upload-file <fichier> "<upload_url>"` avec tous les en-têtes
renvoyés → `media_confirm` → on obtient un `media_id`. Si le fichier n'est pas lisible depuis la
session, appeler `media_upload_widget` **seul dans son tour**.

Descript importe par `import_media` (URL ou envoi direct) ; OpusClip passe par `open_upload_card`
puis `wait_upload`.

Annoncer cette étape à l'utilisateur **avant** de promettre un délai : c'est souvent elle qui prend
le plus de temps.

## Ce qui vaut le coup, pour du bazin

Expérience de ce compte, à garder en tête avant de dépenser :

- **La matière réelle bat la matière générée.** Un plan généré de bazin n'est pas votre stock. Pour
  un vendeur de tissu, la texture **est** le produit — une étoffe inventée décrédibilise. Garder
  les moteurs génératifs pour ce qui **entoure** le tissu : un décor, une transition, une ambiance.
- **Le plan froissé-relâché ne se génère pas.** Il se tourne. Voir `bmf-cinema-tissu`.
- **Un long live découpé par Descript** est le meilleur rapport valeur/crédit du lot : une heure de
  live donne cinq à huit clips, là où une génération donne un plan de huit secondes.

## Après

Ramener le fichier dans la chaîne locale gratuite : `bmf-sound-design` pour le son,
`bmf-controle-avant-publication` pour les vérifications, `bmf-publier-maintenant` ou
`bmf-programmer-metricool` pour la sortie.

Noter au Changelog de `MASTER_CONTEXT.md` : quel moteur, quel coût réel constaté, et si le
résultat valait la dépense. C'est la seule façon de savoir, dans trois mois, lequel garder.
