# Dread Delusion — Traduction française (non officielle)

Traduction française complète de **Dread Delusion** (Lovely Hellplace / DreadXP) : dialogues, quêtes, interface, objets, livres, lettres et journaux (~11 400 textes).

Elle s'appuie sur [BepInEx](https://github.com/BepInEx/BepInEx) et [XUnity.AutoTranslator](https://github.com/bbepis/XUnity.AutoTranslator) : le jeu n'est pas modifié, les textes sont remplacés à l'affichage.

> ⚠️ **Projet de fan, non officiel**, sans lien avec Lovely Hellplace ni DreadXP. La traduction a été produite avec l'aide d'une IA puis installée ; elle n'a pas encore été relue intégralement en jeu. Signalez les coquilles et textes restés en anglais dans les [Issues](../../issues).

## Installation (Windows / Steam)

1. Téléchargez `DreadDelusion-FR-vX.Y.zip` dans la page [Releases](../../releases).
2. Ouvrez le dossier du jeu : Steam → clic droit sur Dread Delusion → *Gérer* → *Parcourir les fichiers locaux*, puis le dossier `windows_content`.
3. Décompressez l'archive **dans ce dossier** (`winhttp.dll`, `doorstop_config.ini`, `dotnet` et `BepInEx` doivent se trouver à côté de `Dread Delusion.exe`).
4. Lancez le jeu. **Le premier lancement est long** (1 à 3 minutes, fenêtre noire) : BepInEx prépare ses fichiers. Les lancements suivants sont normaux.

Version du jeu testée : 1.3.7.

## Désinstallation

Supprimez `winhttp.dll`, `doorstop_config.ini`, `.doorstop_version` et les dossiers `BepInEx` et `dotnet` du dossier `windows_content`.

## Problèmes fréquents

- **Le jeu reste en anglais** : vérifiez que `winhttp.dll` est bien à côté de `Dread Delusion.exe` et que `BepInEx/LogOutput.log` existe après un lancement.
- **Antivirus** : `winhttp.dll` (Doorstop) est le chargeur de BepInEx ; certains antivirus le signalent à tort.
- **Steam Deck / Linux (Proton)** : ajoutez `WINEDLLOVERRIDES="winhttp=n,b" %command%` aux options de lancement.

## Contenu du dépôt

| Dossier | Rôle |
|---|---|
| `src/fr_chunks/` | traductions, format `N|texte français` |
| `src/fr/glossaire.md` | glossaire des noms propres et du ton (tutoiement/vouvoiement par personnage) |
| `src/segments.tsv`, `src/extracted/` | textes anglais extraits du jeu (référence pour les numéros `N`) |
| `src/build_xunity.py` | génère le fichier XUnity final |
| `release/` | fichiers propres au mod (config sans traduction en ligne, fichier de traduction) |

Balisage dans les traductions : `<<x>>` jaune italique, `((x))` italique, `[[x]]` rouge, `##` saut de paragraphe, `#` saut de ligne (livres).

### Régénérer le fichier de traduction

```
cd src
python build_xunity.py extracted fr ../release/BepInEx/Translation/fr/Text/DreadDelusion_FR.txt
```

## Contribuer

Corrections bienvenues : modifiez la ligne concernée dans `src/fr_chunks/`, en respectant le glossaire, puis ouvrez une Pull Request.

## Crédits et licences

- Dread Delusion © Lovely Hellplace / DreadXP. Les textes originaux du jeu leur appartiennent ; ils ne sont inclus que pour permettre la traduction. Sur simple demande des ayants droit, ce dépôt sera retiré.
- BepInEx (LGPL-2.1) et XUnity.AutoTranslator (MIT) sont redistribués sans modification dans l'archive ; voir [THIRD_PARTY.md](THIRD_PARTY.md).

---

## English

Unofficial, fan-made French translation of Dread Delusion, using BepInEx + XUnity.AutoTranslator. Download the zip from Releases and extract it into the game's `windows_content` folder (next to `Dread Delusion.exe`). The first launch takes a few minutes. Not affiliated with Lovely Hellplace or DreadXP; AI-assisted translation.
