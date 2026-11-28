---
id: troubleshooting
title: Dépannage et limites
description: Diagnostiquer les problèmes d'ouverture, rendu, conversion et plugins.
section: Aide
order: 32
sourceRevision: 3
kind: guide
previous: updates
next: license
---

## Un modèle ne s'ouvre pas {#opening}

Commencez par le diagnostic au-dessus de la vue, puis ouvrez `samples/pbr_studio.gltf`. Cela distingue un problème général du logiciel d'un problème propre à votre fichier.

| Symptôme | Vérification et solution | Résultat attendu |
| --- | --- | --- |
| Un exemple fourni échoue aussi | Gardez `plugins/` près de l'exécutable ; vérifiez **Plugins** et le diagnostic. Si aucune fenêtre ne s'ouvre, vérifiez le pilote OpenGL 3.3 core. | L'exemple se charge avant de réessayer votre fichier. |
| Seul votre fichier échoue | Vérifiez l'extension dans **Plugins**, l'intégrité du fichier et ses dépendances BIN/MTL/images. Une extension listée peut contenir une variante non prise en charge. | La scène s'ouvre ou le diagnostic précise les données non prises en charge. |
| Les textures manquent | Rétablissez leurs chemins relatifs et activez **Textures**. | Les images apparaissent sur le modèle ; sinon, consultez les [limites des matériaux](doc:materials#limits). |
| La conversion Blender ou Unreal échoue | Vérifiez le programme externe correspondant et les [prérequis des passerelles](doc:formats#bridges). | La conversion se termine et la scène importée apparaît. |

Pour `.blend`, vérifiez l'exécutable Blender installé ou `CY3D_BLENDER`. Pour `.uasset`, vérifiez l'Unreal Editor correspondant, le `.uproject`, le maillage non cuit et les dépendances Content. Consultez les [prérequis des passerelles](doc:formats#bridges). Les premières conversions peuvent être longues ; le bandeau reste animé et **Annuler** arrête la demande.

## Le rendu ou la conversion diffère {#rendering}

| Symptôme | Vérification et solution | Résultat attendu |
| --- | --- | --- |
| La vue reste vide après chargement | Appuyez sur **Home** ; dézoomez si l'animation sort du cadrage initial. | L'objet redevient visible. |
| Les matériaux diffèrent | Activez **Textures** et **Relief des textures**, rétablissez les chemins des images et comparez les [limites PBR](doc:materials#limits). | Les textures prises en charge apparaissent ; les fonctions de matériau non prises en charge restent différentes. |
| L'animation manque dans l'export | Vérifiez les [limites d'animation](doc:animation#playback) et le [tableau d'export](doc:export#formats). Utilisez GLB/glTF pour les clips et le squelette pris en charge. | Les clips conservés se lisent à la réouverture. OBJ/STL/PLY restent statiques. |
| L'export ne peut pas écrire ses fichiers | Lisez le diagnostic, choisissez un dossier accessible en écriture et examinez les remplacements proposés. Gardez les fichiers produits ensemble. | L'export se termine et la scène enregistrée peut être rouverte. |

L'export ne récupère pas les données écartées à l'import. La géométrie utilise la pose de repos, sans figer l'image courante de la timeline.

Les scènes très volumineuses peuvent dépasser la mémoire disponible. Les caches CPU, GPU et de conversion sont bornés, mais la scène active, les données en préparation et le travail des importeurs consomment aussi de la mémoire. Aucun chargement progressif au-delà de la mémoire disponible n'est prévu. Les temps affichés concernent le modèle et la machine courants, sans garantir une vitesse générale.

## Mises à jour ou plugins indisponibles {#updates-plugins}

Si la recherche de mises à jour échoue, lisez son état et distinguez un résultat en cache/hors ligne d'une recherche récente. Pour un moteur installé absent ou endommagé, utilisez le setup hors ligne de confiance ou la réparation indiquée par [CyInstaller](doc:updates#recovery). Une archive portable 0.8.0 complète contient déjà son propre moteur. Si un ancien dossier portable ou une extraction incomplète n'a pas de `_cyinstall/`, extrayez séparément l'archive complète de confiance et transférez préférences/plugins supplémentaires selon le [guide de migration](doc:updates#access).

Si un plugin manque, fermez le logiciel, vérifiez la paire bibliothèque/manifeste, le système, l'architecture et l'ABI, puis redémarrez. Consultez l'[installation des plugins](doc:plugins#install). Ses formats ou actions doivent apparaître dans le panneau correspondant.

## Choisir un parcours de diagnostic {#diagnostic}

Essayez d'abord l'exemple. S'il échoue aussi, vérifiez l'installation et le pilote graphique. Si seul votre modèle échoue, vérifiez son format et ses dépendances, puis sa passerelle externe éventuelle. Le graphe mène à ces vérifications ; **Explorer le graphe** active déplacement et zoom. Sa **Vue textuelle** propose les mêmes nœuds et liens sans manipuler le dessin.

```graph
{"id":"opening-diagnostic","title":"Trouver la cause d'un échec d'ouverture","controls":"minimal","nodes":[{"id":"sample","title":"Essayer l'exemple PBR","description":"Ouvrez samples/pbr_studio.gltf et lisez le diagnostic. Se charge-t-il ?","x":0,"y":120,"outputs":[{"id":"fails","label":"Échec de l'exemple","type":"exec"},{"id":"works","label":"Exemple chargé","type":"exec"}],"link":"doc:troubleshooting#opening"},{"id":"graphics","title":"Installation et pilote","description":"Gardez le dossier complet des plugins. Vérifiez OpenGL 3.3 core si la fenêtre ne s'ouvre pas.","x":330,"y":0,"inputs":[{"id":"in","label":"Échec de l'exemple","type":"exec"}],"link":"doc:troubleshooting#rendering"},{"id":"dependencies","title":"Modèle et dépendances","description":"Vérifiez la variante du format et les fichiers BIN, MTL et images associés.","x":330,"y":220,"inputs":[{"id":"in","label":"Exemple chargé","type":"exec"}],"outputs":[{"id":"bridge","label":"Format externe","type":"exec"},{"id":"unresolved","label":"Échec persistant","type":"exec"}],"link":"doc:formats#mesh"},{"id":"bridge","title":"Blender ou Unreal","description":"Vérifiez le logiciel installé correspondant, le projet et les dépendances de l'asset non cuit.","x":660,"y":120,"inputs":[{"id":"in","label":"Format externe","type":"exec"}],"link":"doc:formats#bridges"},{"id":"report","title":"Préparer une demande d'aide","description":"Indiquez version, pilote, diagnostic et exemple minimal redistribuable.","x":660,"y":340,"inputs":[{"id":"in","label":"Échec persistant","type":"exec"}],"link":"doc:troubleshooting#report"}],"links":[{"from":["sample","fails"],"to":["graphics","in"]},{"from":["sample","works"],"to":["dependencies","in"]},{"from":["dependencies","bridge"],"to":["bridge","in"]},{"from":["dependencies","unresolved"],"to":["report","in"]}]}
```

## Demander de l'aide {#report}

Utilisez le [suivi des problèmes](https://github.com/MrMybal/Cy3DView/issues) du projet. Indiquez version, système, pilote graphique, format, diagnostic et étapes de reproduction. Précisez si l'exemple fourni s'ouvre. Joignez si possible un exemple minimal redistribuable. Retirez chemins personnels, assets privés et identifiants avant de partager journaux ou captures.
