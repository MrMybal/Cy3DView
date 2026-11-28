# Cy3DView 0.8.0

[English](VERSION.md) · [README](README.fr.md) · [Migration](docs/CYINSTALLER.md)

- Installeur Windows x64 hors ligne et ZIP portable autonome.
- Linux x64 : .run, .deb et ZIP portable autonome, ciblant Ubuntu 24.04 / glibc 2.39+.
- Moteur local CyInstaller 0.1.0 issu du commit de release 410d520, avec vérification GitHub explicite (HTTPS et SHA-256), sans signature de release ni identifiant embarqué.
- Chaque copie portable conserve son état relatif après déplacement, avec préservation des préférences et retour arrière indépendant.
- Les mises à jour Debian installent le .deb GitHub local vérifié par APT ; aucun dépôt APT éditeur n'est configuré. Les réglages personnels utilisent XDG.
- CyDoc 0.2.0 fournit les guides utilisateur, tutoriels et diagnostics complets en anglais/français.

Une installation de développement 0.7.0 déjà signée ne peut pas revenir au mode GitHub par mise à jour ordinaire. Essayez séparément la nouvelle distribution portable de confiance et transférez uniquement préférences/plugins supplémentaires. Pour une nouvelle installation classique, sauvegardez d'abord, désinstallez l'ancienne copie gérée sans purge des fichiers utilisateur, puis utilisez une destination vide et restaurez les préférences. Gardez la sauvegarde indépendante jusqu'à vérification. La version publique 0.6.0 utilisait l'ancien installeur et demande la même première migration manuelle.

Export FBX et import USD restent expérimentaux. Morph targets, tangentes CUBICSPLINE exactes, lobes PBR avancés et scènes splat dépassant la mémoire restent non pris en charge. Les passerelles Blender/Unreal demandent leurs applications externes. macOS ne dispose pas d'installeur empaqueté dans cette release.
