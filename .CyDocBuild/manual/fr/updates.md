---
id: updates
title: Installer et mettre à jour avec CyInstaller
description: Vérification GitHub, migration, mises à jour portables et récupération.
section: Référence
order: 31
sourceRevision: 5
kind: guide
previous: plugins
next: troubleshooting
---

## Première installation gérée {#access}

Cy3DView 0.8.0 confie les mises à jour installées et portables à CyInstaller. Pour une ancienne installation 0.6.0, fermez le logiciel et sauvegardez `Cy3DView.ini` et les plugins supplémentaires hors des deux dossiers applicatifs. Lancez le nouveau setup hors ligne de confiance dans un **dossier distinct et vide**, ou extrayez séparément la nouvelle archive portable complète. Copiez préférences et plugins supplémentaires sans remplacer les fichiers fournis ; gardez l'ancienne copie jusqu'au bon fonctionnement de la nouvelle. Les modèles restent dans leurs dossiers d'origine.

Une installation locale de développement 0.7.0 peut déjà faire confiance à une clé Ed25519. Elle **ne peut pas revenir au mode GitHub par une mise à jour ordinaire**. Essayez la nouvelle archive portable de confiance dans un dossier distinct et transférez uniquement préférences et plugins supplémentaires. Pour une nouvelle installation classique, sauvegardez d'abord les données et désinstallez l'ancienne installation gérée par son propre moteur **sans purge des fichiers utilisateur**, puis lancez le nouveau setup dans un dossier vide et restaurez les préférences. CyInstaller refuse un second enregistrement classique du même identifiant applicatif. Gardez la sauvegarde indépendante jusqu'à vérification. Ne remplacez pas reçu, moteur ou fichiers de confiance pour contourner cette protection.

## Rechercher et mettre à jour {#check}

Choisissez **Mises à jour → Rechercher une mise à jour**. Le logiciel demande au moteur de **cette installation ou copie portable, dans `_cyinstall/`**, de vérifier la distribution GitHub. **Ouvrir CyInstaller** ouvre sa fenêtre de mise à jour. Cela ne ferme pas Cy3DView : choisissez Plus tard pour continuer, ou acceptez la mise à jour dans cette fenêtre.

La release utilise explicitement le **mode GitHub** : dépôt configuré, HTTPS et empreintes SHA-256 assurent le téléchargement et le contrôle d'intégrité. Ce mode **ne comporte pas de signature de release Ed25519**. Aucun jeton GitHub n'est embarqué ni demandé par le logiciel. Procurez-vous le premier setup ou l'archive depuis une source de confiance.

CyInstaller vérifie les fichiers choisis, demande une fermeture normale, remplace les données gérées et relance la visionneuse. Exportez les modifications de scène avant d'accepter la fermeture. Un outil ou export en cours doit se terminer. Préférences et plugins supplémentaires non gérés sont conservés. Une installation .deb garde son format de paquet ; APT installe le paquet local GitHub vérifié, sans remplacer les fichiers du paquet depuis un ZIP.

```image
{"id":"update-dialog","src":"assets/updates.webp","alt":"Cy3DView présente son relais CyInstaller local et l'état de l'installation","controls":"minimal"}
```

## Copies portables {#portable}

Utilisez **Mises à jour** ou **CyInstallerUpdate** depuis le même dossier extrait. Déplacez le dossier entier avant de le rouvrir ; reçu et état sont relatifs à cette copie. Mises à jour et retour arrière préservent `Cy3DView.ini` et les dossiers utilisateur déclarés. Ils ne ciblent ni une autre copie portable ni une installation du même identifiant applicatif. Le moteur télécharge le `*-portable-payload.zip` ; utilisez le `*-portable.zip` complet pour la première extraction.

## Récupération et disponibilité {#recovery}

Après une mise à jour gérée, le démarrage n'est confirmé qu'après initialisation graphique et de l'interface. Des démarrages répétés en échec peuvent proposer la version précédente via CyInstaller. Un moteur ou reçu absent demande une réparation ou une archive complète connue, après sauvegarde des données. Ne fabriquez pas d'état d'updater. Les résultats en cache/hors ligne sont distingués d'une recherche récente ; une erreur ne signifie pas « à jour ».

La distribution applicative est publique sur GitHub et ses fichiers d'exécution ne demandent pas d'authentification. Si ces fichiers deviennent privés ou indisponibles, procurez-vous manuellement le paquet hors ligne de confiance ; le moteur ne stocke aucun identifiant d'accès. Windows/Linux x64 sont empaquetés ; macOS reste compilable depuis les sources. En cas d'erreur, suivez les [vérifications de mise à jour](doc:troubleshooting#updates-plugins).
