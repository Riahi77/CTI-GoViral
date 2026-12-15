# CTI GoViral — compétence Claude pour tes Reels

*English version: [README.md](README.md)*

Une compétence (skill) pour **Claude Code** et **Claude** qui t'aide à écrire des Reels, TikTok et Shorts sans inventer de preuve : accroches, script minuté, storyboard, appel à l'action, contrôle qualité, et analyse de tes résultats.

**Ce qu'elle ne fait pas :** elle ne promet jamais de vues, ne copie la vidéo de personne et ne publie rien à ta place.

## Installer (Claude Code)

1. Sur cette page, clique sur **Code → Download ZIP** et dézippe (ou fais un `git clone`). Dedans, prends le dossier `cti-goviral`.
2. Copie ce dossier dans :
   - **Windows :** `C:\Users\TON_NOM\.claude\skills\` (pour tous tes projets), ou `.claude\skills\` à la racine d'un projet ;
   - **Mac / Linux :** `~/.claude/skills/`.
3. Relance Claude Code. La compétence s'appelle `cti-goviral`.

## Utiliser

Écris simplement ce que tu veux :

> Crée-moi un Reel de 35 secondes sur [SUJET], pour [PUBLIC], objectif [abonnés / partages / clics].

> Audite ce script : [SCRIPT]

> Voici le CSV de mes derniers Reels, qu'est-ce que je teste la semaine prochaine ?

Pour l'analyse de résultats, prépare un CSV avec au minimum `reel_id` et `views` (plus il y a de colonnes, plus il y a de calculs : `reach, shares, saves, likes, comments, profile_visits, follows`). L'outil `tools/analyze.py` demande Python 3, sans rien installer.

## Les règles de la méthode

1. Aucune preuve inventée : pas de faux chiffres, faux témoignages, fausses fonctions.
2. On montre avant d'expliquer.
3. Une idée, un seul appel à l'action.
4. Une ressource promise doit exister.
5. On copie la forme d'une vidéo qui marche, jamais la vidéo elle-même.
6. Aucune garantie de vues : un score augmente les chances, il ne prédit rien.

Tu relis et tu publies toi-même : la compétence ne touche à aucun compte.

## Licence

MIT — voir [LICENSE](LICENSE). Créé par [Cloud Tech Innovation](https://www.cloudtechinnovation.com).
