# CTI GoViral — compétence Claude pour tes Reels

*English version: [README.md](README.md)*

Une compétence (skill) pour **Claude Code** et **Claude** qui t'aide à écrire des Reels, TikTok et Shorts sans inventer de preuve : accroches, script minuté, storyboard, appel à l'action, contrôle qualité, et analyse de tes résultats.

**Ce qu'elle ne fait pas :** elle ne promet jamais de vues, ne copie la vidéo de personne et ne publie rien à ta place.

## Installer (le plus simple)

Ouvre Claude Code et dis :

> Télécharge et installe la compétence de ce dépôt : https://github.com/Riahi77/CTI-GoViral

Claude suit les étapes ci-dessous tout seul. La compétence est déjà dézippée dans le dossier `cti-goviral/` du dépôt : il n'y a rien à dézipper.

### Étapes pour Claude (à suivre exactement)

1. Télécharge le dépôt : `git clone https://github.com/Riahi77/CTI-GoViral.git` dans un dossier temporaire.
2. Copie le dossier `cti-goviral` (il contient `SKILL.md`) dans le dossier de compétences de l'utilisateur :
   - Mac / Linux : `~/.claude/skills/`
   - Windows : `%USERPROFILE%\.claude\skills\`
   - Ou `.claude/skills/` à la racine du projet en cours si l'utilisateur veut une installation pour ce projet seulement.
   Si un dossier `cti-goviral` existe déjà, remplace-le par le nouveau.
3. Vérifie que `<dossier de compétences>/cti-goviral/SKILL.md` existe, puis supprime le clone temporaire.
4. Dis à l'utilisateur de relancer Claude Code, puis d'essayer : « Crée-moi un Reel de 35 secondes sur [sujet] ».
5. Ne lance, ne modifie et n'envoie rien d'autre. Ne lis pas les fichiers de l'utilisateur.

## Autres méthodes d'installation

Choisis **une** méthode.

### A. Application Claude (claude.ai ou application de bureau) — sans dézipper

1. Télécharge [`cti-goviral.zip`](https://github.com/Riahi77/CTI-GoViral/raw/main/cti-goviral.zip) (ne le dézippe **pas**).
2. Dans Claude, ouvre **Paramètres → Capacités → Compétences** (Settings → Capabilities → Skills) et envoie ce fichier zip.
3. Active la compétence. Les compétences demandent un abonnement éligible avec l'exécution de code activée ; si tu ne vois pas la section, ton offre ou tes réglages ne la proposent pas encore.

### B. Claude Code — en ligne de commande

Copie le dossier `cti-goviral` dans ton dossier de compétences :

```bash
git clone https://github.com/Riahi77/CTI-GoViral.git
# Mac / Linux
cp -r CTI-GoViral/cti-goviral ~/.claude/skills/
# Windows (PowerShell)
Copy-Item -Recurse CTI-GoViral\cti-goviral $HOME\.claude\skills\
```

Utilise `.claude/skills/` à la racine d'un projet si tu le veux pour ce projet seulement. Relance Claude Code ; la compétence s'appelle `cti-goviral`.

### C. À la main

Sur cette page, clique sur **Code → Download ZIP**, dézippe, puis copie le dossier `cti-goviral` dans `~/.claude/skills/` (Windows : `C:\Users\TON_NOM\.claude\skills\`).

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
