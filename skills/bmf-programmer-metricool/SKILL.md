---
name: bmf-programmer-metricool
description: >-
  Programme réellement les publications de Bazin Mari Falah dans Metricool via le connecteur
  (TikTok, Instagram, Facebook) : calendrier aux créneaux mesurés, légendes, hashtags, puis
  création effective des posts programmés après confirmation. Utiliser quand l'utilisateur veut
  programmer, planifier, mettre en file, caler un calendrier de publication, reprendre après une
  pause, ou demande « publie », « programme », « planifie la semaine ».
---

# Programmer dans Metricool — Bazin Mari Falah

Cette skill **agit** : elle crée des publications programmées dans le compte Metricool de
l'utilisateur. Les autres skills BMF écrivent du contenu ; celle-ci le met en file.

**Compte :** `blogId` **7337860**, fuseau **Africa/Ouagadougou**. Vérifier avec
`getBrandSettings` au début — ne jamais supposer le blogId si l'appel échoue.

## Garde-fous (ne jamais contourner)

1. **Rien n'est programmé sans confirmation.** Montrer le calendrier complet — date, heure,
   réseau, légende, média — et attendre un « oui » explicite avant le premier
   `createScheduledPost`. Programmer, c'est publier en différé : c'est irréversible une fois
   l'heure passée.
2. **`media` n'accepte que des URL publiques.** Un fichier local (y compris tout ce que cette
   session vient de générer) **ne peut pas** être programmé tel quel. Voir « Le mur du média »
   plus bas, et le dire à l'utilisateur avant de promettre quoi que ce soit.
3. **Une date passée est refusée.** Calculer les dates en Africa/Ouagadougou, pas en UTC.
4. **Ne jamais inventer un chiffre de performance** pour justifier un créneau. Les créneaux
   viennent de `getBestTimeToPostByNetwork` ou de `MASTER_CONTEXT.md`.

## Créneaux mesurés (@bazinmarifalah)

Relevé Metricool d'octobre 2026, dans `MASTER_CONTEXT.md` :

| Repère | Valeur |
|---|---|
| Pics d'audience | **10 h, 12 h, 18 h** (heure de Ouaga) |
| Meilleurs jours | mercredi, jeudi |
| Jours faibles | samedi, dimanche |
| À éviter | 22 h – 1 h (4 des 12 vidéos d'octobre y sont parties, au creux) |

Confirmer avec `getBestTimeToPostByNetwork` (réseau `tiktok`) si les données ont bougé ; si le
tableau renvoyé contredit ces repères, suivre le tableau et mettre à jour `MASTER_CONTEXT.md`.

**Une publication par jour maximum.** Deux le même jour se volent leur propre audience.

## Déroulé

### 1. État des lieux
- `getBrandSettings` → confirmer le blogId et le fuseau.
- `getScheduledPosts` → ne pas créer de doublon sur un créneau déjà occupé.
- Lire `MASTER_CONTEXT.md` (voix de marque, médiane, apprentissages).

### 2. Construire le calendrier
Une ligne par publication : date, heure, réseau, format, légende, hashtags, média.
Hashtags : sur les 12 vidéos d'octobre, **une seule en avait — et c'est la plus vue** (375 contre
184 de médiane). En mettre 4 à 6, dont `#bazin #bazinriche #modeafricaine #tiktokburkina`.

### 3. Montrer et attendre
Afficher le calendrier en tableau, puis demander : `Je programme ces N publications ? (oui / modifier)`.

### 4. Créer les posts
Un appel `createScheduledPost` par publication. `info` est une **chaîne JSON**, pas un objet.

```json
{
  "date": "2026-11-30T10:00:00+00:00",
  "blogId": "7337860",
  "info": "{\"providers\":[{\"network\":\"tiktok\"}],\"text\":\"…légende + hashtags…\",\"media\":[\"https://…/01.jpg\"],\"publicationDate\":{\"dateTime\":\"2026-11-30T10:00:00\",\"timezone\":\"Africa/Ouagadougou\"},\"autoPublish\":false,\"draft\":false,\"tiktokData\":{\"privacyOption\":\"PUBLIC_TO_EVERYONE\",\"photoCoverIndex\":0},\"shortener\":false,\"descendants\":[],\"mediaAltText\":[],\"firstCommentText\":\"\",\"hasNotReadNotes\":false,\"smartLinkData\":{\"ids\":[]}}"
}
```

**`autoPublish` — le choix qui compte.**
- `false` (recommandé ici) : Metricool envoie une notification push sur le téléphone à l'heure
  dite, et l'utilisateur termine la publication à la main. Il garde la main sur la version finale.
- `true` : publication automatique par l'API. Ne le proposer que si l'utilisateur le demande, et
  seulement pour un compte TikTok Business — sur un compte personnel plusieurs options TikTok sont
  ignorées en silence.

Chaque réponse renvoie un `plannerUrl` : le donner à l'utilisateur, c'est le lien direct vers le
post dans Metricool.

### 5. Clôturer
Lister les publications créées avec leur `plannerUrl`, puis ajouter une note datée au Changelog de
`MASTER_CONTEXT.md` : combien de posts, sur quels créneaux, `autoPublish` ou non.

## Le mur du média

`media` prend des **URL publiques**. Metricool télécharge le fichier depuis cette URL. Il accepte
aussi Google Drive et Dropbox (pour Drive, le compte Drive doit être lié dans Metricool).

Un JPG ou un MP4 qui vient d'être produit dans cette session vit dans un conteneur cloud : il n'a
pas d'URL publique, et **ne peut donc pas être programmé directement**. Trois issues, dans l'ordre
de préférence :

1. **L'utilisateur dépose le média dans Metricool** (bibliothèque média du planificateur) ou dans
   son Drive lié, puis donne l'URL. C'est le chemin le plus court et le plus fiable.
2. **Programmer le texte seul** est impossible sur TikTok et Instagram — les deux exigent au moins
   une image ou une vidéo. Ne pas essayer de contourner.
3. **Créer le post en brouillon** (`draft: true`) sans média, pour que la légende et l'heure soient
   déjà en place, et que l'utilisateur n'ait plus qu'à glisser le fichier. Le dire comme tel : ce
   n'est pas une publication programmée, c'est un brouillon qui attend un média.

Annoncer cette contrainte **avant** de construire le calendrier, jamais après.

## Réseaux : ce que chacun exige

| Réseau | Exigence |
|---|---|
| **TikTok** | Au moins une image ou une vidéo. `tiktokData` même vide. Un carrousel photo part avec `photoCoverIndex` (quelle diapo sert de couverture, 0 par défaut). |
| **Instagram** | Média obligatoire. `instagramData.type` : `POST`, `REEL`, `STORY`, `TRIAL_REEL`. Le texte peut être vide. |
| **Facebook** | `facebookData.type` : `POST`, `REEL`, `STORY`. Reel = vidéo obligatoire. |

Ne mettre dans `providers` que les réseaux voulus, et n'inclure que le `networkData`
correspondant.

## Erreurs courantes

- **Date dans le passé** : l'API refuse. Recalculer en heure de Ouaga.
- **`VIDEO_THUMBNAIL_NOT_APPLICABLE`** : `videoThumbnailUrl` envoyé sans vidéo, ou sur un réseau
  qui ne le prend pas. Omettre les deux champs de couverture plutôt que les envoyer à tout hasard.
- **Post sans média sur TikTok/Instagram** : refusé. Voir « Le mur du média ».
- **`info` envoyé comme objet** : c'est une chaîne JSON.

## Fichiers liés

- `MASTER_CONTEXT.md` → créneaux, médiane, voix de marque, Changelog.
- `bmf-veille-outliers` → quoi publier, si le calendrier est vide d'idées.
- `bmf-publier-maintenant` → quand il faut un seul post aujourd'hui, pas une semaine.
