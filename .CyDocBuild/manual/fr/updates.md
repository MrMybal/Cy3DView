---
id: updates
title: Mettre Cy3DView à jour
description: Chercher les versions et télécharger un installeur Windows vérifié.
section: Référence
order: 31
sourceRevision: 1
---

## Rechercher et installer {#check}

Choisissez **Mises à jour → Rechercher une mise à jour**. L'application lit les versions GitHub publiées hors préversions ; elle ne vérifie rien automatiquement au démarrage. Les notes présentent la version disponible. Sous Windows, téléchargez l'installeur en suivant la progression. Vous pouvez annuler une recherche ou un téléchargement.

Avant d'autoriser l'installation, Cy3DView vérifie la taille et l'empreinte SHA-256 du téléchargement avec les métadonnées GitHub. Choisissez **Fermer l'application et installer** pour fermer la visionneuse et ouvrir l'installeur. La mise à jour conserve les préférences et plugins supplémentaires ; l'assistant peut relancer l'application. [Exportez](doc:export#convert) les scènes modifiées avant de fermer.

```image
{"id":"update-dialog","src":"assets/updates.webp","alt":"Le véritable dialogue de mise à jour avant toute recherche, avec vérification manuelle et accès aux versions GitHub","controls":"minimal"}
```

## Accès et autres plateformes {#access}

Le dépôt public ne nécessite aucune connexion. L'accès facultatif à un dépôt privé accepte un jeton GitHub avec accès Contents en lecture ; il reste en mémoire pendant la session et n'est pas enregistré. Ne placez jamais un jeton dans un modèle, une capture ou un ticket public.

Linux et macOS peuvent chercher les versions et ouvrir leur page, mais l'installation reste manuelle et dépend d'un paquet disponible. La version 0.6.0 propose des paquets Windows x64. Une erreur réseau ou de vérification laisse l'installation courante en place. Si un téléchargement échoue, réessayez ou utilisez **Versions GitHub**.
