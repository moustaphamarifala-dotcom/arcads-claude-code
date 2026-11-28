---
name: bmf-note-avant-publication
description: >-
  Note objectivement une vidéo BMF finie avant de la publier — force de l'accroche, risque de
  décrochage, potentiel d'engagement — via le Virality Predictor de Higgsfield, puis renvoie chaque
  défaut vers la skill qui le corrige. Utiliser avant toute publication importante, quand
  l'utilisateur demande « est-ce que c'est bon ? », « ça va marcher ? », « note ma vidéo »,
  « qu'est-ce qui cloche », ou hésite entre deux montages.
---

# Noter une vidéo avant de la publier

`tiktok-boost-bazin` juge une vidéo à l'œil sur une check-list. Cette skill la fait **mesurer** par
un modèle, puis traduit le verdict en corrections précises.

À utiliser sur une vidéo **finie ou quasi finie**. Sur un rush non monté, le verdict ne veut rien
dire — passer d'abord par `bmf-montage-auto`.

## Coût — annoncer avant

Higgsfield fonctionne en crédits. **Appeler `mcp__higgsfield__balance` d'abord**, annoncer le solde
et le fait que l'analyse en consomme, et attendre l'accord. Présenter tout montant comme une
**estimation** et renvoyer l'utilisateur à son compte Higgsfield pour le détail exact.

Si le solde est nul ou insuffisant : ne pas insister, basculer sur la notation manuelle
(`tiktok-boost-bazin`) et le dire franchement. Il n'existe pas de version gratuite de cette mesure.

## Déroulé

### 1. Mettre la vidéo sur Higgsfield

Le Virality Predictor n'accepte **ni un chemin local, ni une URL** : il lui faut un `media_id`
confirmé (ou le `job_id` d'une vidéo générée chez eux). Trois étapes :

1. `mcp__higgsfield__media_upload` → renvoie une URL d'envoi
2. `curl -X PUT --upload-file <fichier> "<upload_url>"` avec tous les en-têtes renvoyés
3. `mcp__higgsfield__media_confirm` → renvoie le `media_id`

Si le fichier n'est pas lisible depuis cette session, appeler `media_upload_widget` **seul dans son
tour** et laisser l'utilisateur déposer le fichier.

### 2. Lancer l'analyse

```json
{
  "action": "create",
  "params": {
    "model": "virality_predictor",
    "medias": [{ "role": "video", "id": "<media_id>" }]
  }
}
```

L'analyse ouvre un tableau de bord interactif. `action: "preview"` avec le `job_id` le rouvre plus
tard sans repayer.

### 3. Lire le verdict — et le lire correctement

Le modèle rend des axes : force de l'accroche, attention, risque de décrochage, réponse attendue
du public.

**Trois réserves à dire à l'utilisateur, pas à taire :**

- C'est une **prédiction**, pas un résultat. Une vidéo bien notée peut faire 150 vues, et une mal
  notée peut percer. Le modèle mesure des régularités, pas votre audience.
- Il est entraîné sur un corpus **majoritairement anglophone et occidental**. Sur du contenu
  burkinabè, en français, autour d'un produit de niche, il voit la forme (rythme, accroche,
  cadrage) mieux que le fond (ce qui compte pour un acheteur de bazin à Ouagadougou).
- **Ne jamais abandonner une vidéo sur la seule note.** Une note basse indique où chercher, pas
  quoi jeter.

### 4. Traduire en corrections

C'est l'étape qui a de la valeur. Chaque faiblesse mesurée a une skill qui la répare.

| Ce que le modèle signale | Ce qui cloche concrètement | Skill |
|---|---|---|
| Accroche faible | Les 3 premières secondes n'annoncent rien | `bmf-banque-accroches`, puis `../arcads-ugc/prompting/hook-angles.md` |
| Décrochage précoce | Trop longue, trop lente, pas de coupe avant 3 s | `bmf-montage-auto` |
| Attention qui s'effondre au milieu | Aucune rupture : même plan, même rythme | `bmf-formats-viraux` |
| Image terne, matière plate | Lumière frontale, pas de reflet directionnel | `bmf-cinema-tissu` (retourner le plan) |
| Son faible ou écrasé | Musique qui couvre la matière, niveaux non normalisés | `bmf-sound-design` |
| Pas d'appel clair | Rien ne dit quoi faire ensuite | `bmf-legendes-virales` |

**Une seule correction à la fois.** Corriger trois choses d'un coup empêche de savoir laquelle a
servi — et c'est tout l'intérêt de mesurer.

### 5. Décider

Trois issues, et il faut en nommer une :

- **Publier tel quel** — la note est correcte, ou le défaut coûte plus cher à réparer qu'à assumer.
  Une vidéo imparfaite publiée bat une parfaite qui attend.
- **Une correction, puis publier** — le défaut est net et la skill existe. Fixer un délai : si la
  correction dépasse 30 minutes, publier la version actuelle.
- **Garder pour plus tard** — uniquement si la matière elle-même est inutilisable (flou, son
  inaudible). Dans ce cas, re-tourner avec `bmf-cinema-tissu`.

Reporter indéfiniment n'est pas une issue. Sur ce compte, 40 jours de silence ont coûté plus cher
que n'importe quelle vidéo moyenne.

### 6. Noter le résultat

Ajouter au Changelog de `MASTER_CONTEXT.md` : quelle vidéo, quels axes faibles, quelle correction,
et — une fois publiée — les vues réelles. C'est ainsi qu'on apprend si la prédiction vaut quelque
chose **sur votre compte**. Au bout de cinq vidéos notées puis publiées, on saura si l'outil mérite
ses crédits.

## Ce que cette skill ne fait pas

Elle ne vérifie pas le format, les zones masquées par l'interface TikTok ni le volume aux normes —
c'est `bmf-controle-avant-publication`, qui est gratuit et doit passer **après** celle-ci, en
dernier avant la publication.
