@shared/CLAUDE.md

# Arcads-specific session rules

- **API:** Arcads external API (`https://external-api.arcads.ai`).
- **Auth:** HTTP Basic via `ARCADS_BASIC_AUTH` or `ARCADS_API_KEY`. Setup check: `./scripts/check-arcads-env.sh`.
- **Skill:** `.claude/skills/arcads-external-api/SKILL.md` for API calls, prompts, and polling.
- **Créas UGC vidéo :** `.claude/skills/arcads-ugc/SKILL.md` — porte d'entrée pour toute demande de
  vidéo UGC (brief → jeu d'annonces testées). Choisit la route (Seedance 2.0 face caméra, produit en
  main en deux étapes, ambassadeur IA récurrent, script lip-sync), écrit les accroches depuis
  `skills/arcads-ugc/prompting/hook-angles.md`, puis délègue le prompt craft à la bibliothèque de
  `arcads-external-api`. Skill écrite ici, absente du pack amont.
- **YouTube thumbnails:** `.claude/skills/generate-youtube-thumbnail/SKILL.md` (uses the Nano Banana 2 image endpoint via Arcads).
- **Image-ad ecosystem (Meta image creatives):** read `shared/skills/image-ad-prompting/OVERVIEW.md` FIRST. Three skills (`chatgpt-image-ad`, `nano-banana-image-ad`, `image-ad-clone`) + a shared 37-template prompt library. The `image-ad-clone` skill asks which backend to validate against at Phase 1, so generic "clone this ad" prompts route correctly. Output is image files; Meta upload is the separate `meta-ad-builder` skill.
- **Skills métier BMF qui appellent des connecteurs :** trois skills écrites ici, hors pack amont,
  qui **agissent** via les connecteurs branchés au lieu de seulement conseiller — les 102 skills
  `anthropic-skills:bmf-*` n'en appellent aucun.
  - `bmf-programmer-metricool` — crée réellement les publications programmées (Metricool,
    `blogId` 7337860, fuseau Africa/Ouagadougou). Confirmation obligatoire avant la mise en file ;
    `media` n'accepte que des URL publiques, donc un fichier produit en session ne peut pas être
    programmé tel quel.
  - `bmf-veille-outliers` — cherche les vidéos qui surperforment dans le créneau via vidIQ
    (payant, ~5 crédits par appel : annoncer le total avant), avec replis Firecrawl / Apify.
  - `bmf-publier-maintenant` — sort un post publiable en moins de 15 min depuis un actif existant,
    sans tournage ni outil payant. Contre l'arrêt de publication.
  - `bmf-cinema-tissu` — grammaire de prise de vue du bazin glacé au téléphone (lumière rasante,
    réglages à verrouiller, 6 plans canoniques). Gratuit, aucun connecteur. À lire avant tout
    tournage de tissu.
  - `bmf-note-avant-publication` — note une vidéo finie avec le Virality Predictor de Higgsfield
    (payant : vérifier `balance` et annoncer avant), puis renvoie chaque défaut vers la skill qui
    le corrige. Repli gratuit : `tiktok-boost-bazin`.
  - `bmf-moteurs-video` — aiguille vers Higgsfield / Descript / OpusClip / Invideo **seulement**
    quand aucune skill locale gratuite ne suffit. Devis obligatoire avant génération
    (`estimate_video_cost` → `quote_ref`), et `use_unlim` laissé vide pour que le serveur pose la
    question des générations gratuites avant toute dépense.
- **Cost disclosure:** Always present credit totals as **estimates** — Arcads has no billing endpoint. Tell the user to confirm exact pricing in the Arcads platform.
- **Logging:** Log every generation call to `logs/arcads-api.jsonl`.
- **Sans clé Arcads :** l'API Arcads est payante. Pour les créas **image** uniquement, `./scripts/generate-image-ad-gemini.py` rejoue la bibliothèque de 37 templates (`shared/skills/image-ad-prompting/prompting/prompt-library.md`) sur l'API Gemini avec `GOOGLE_API_KEY` (quota gratuit). Mêmes garde-fous que les skills Arcads. Aucune route gratuite n'existe pour la vidéo — ne pas en promettre une.
- **First-time setup:** If `.env` is missing, run `./scripts/setup.sh`. If `MASTER_CONTEXT.md` is missing, copy `MASTER_CONTEXT.template.md` to `MASTER_CONTEXT.md`.

# Ce dépôt héberge aussi une application Next.js

Ce dépôt contient **deux choses indépendantes** :

1. **Le Studio de Génération de Contenu IA** (application Next.js) — `app/`, `public/`,
   `package.json`, `next.config.mjs`, `.github/workflows/pages.yml`. Voir `README.md`.
2. **Le pack de skills Arcads** installé depuis
   [krusemediallc/arcads-claude-code](https://github.com/krusemediallc/arcads-claude-code) —
   `skills/`, `shared/`, `scripts/`, `references/`, `MASTER_CONTEXT.template.md`.
   Voir `ARCADS-SKILL-PACK.md`.

Les deux ne partagent aucun code. Une tâche qui touche l'application Next.js ne doit pas
modifier `skills/` ni `shared/`, et inversement. Les clés d'API des deux mondes cohabitent
dans le même `.env` (voir `.env.example`).
