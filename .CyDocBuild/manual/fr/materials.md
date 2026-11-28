---
id: materials
title: Matériaux et éclairage
description: Examiner les textures PBR et régler l'éclairage de studio.
section: Examiner une scène
order: 12
sourceRevision: 2
parent: formats
kind: guide
previous: formats
next: animation
---

## Studio et réglages des matériaux {#studio}

Choisissez **Matériaux PBR** dans le panneau droit. Ajustez exposition, intensité et rotation de la lumière de studio pour examiner la surface. L'environnement intégré fournit l'éclairage diffus et des reflets dépendant de la rugosité. **Textures**, **Relief des textures** et **Occlusion des matériaux** peuvent être activés séparément. Les vues argile, normales et filaire facilitent l'examen de la géométrie.

```image
{"id":"pbr","src":"assets/materials.webp","alt":"Dix-huit sphères de démonstration comparent métal et rugosité sous le studio intégré","controls":"minimal"}
```

glTF est le format d'échange privilégié pour le PBR métal/rugosité. Couleur de base et émission utilisent sRGB ; normales, occlusion, rugosité et métal utilisent des données linéaires. La visionneuse accepte UV0/UV1, transformations de textures, alpha mask/blend et matériaux sans éclairage. Les textures manquantes produisent un diagnostic ; conservez les images externes aux chemins référencés par le modèle.

## Limites actuelles du rendu {#limits}

Clearcoat, transmission, sheen, anisotropie et specular/glossiness ne sont pas reproduits fidèlement. Il n'y a pas d'environnement HDR personnel, d'ombres portées ni de SSAO. L'occlusion provient des textures. Les instances transparentes sont triées par leur centre : les surfaces entrecroisées peuvent être incorrectes. Les tangentes personnalisées ne sont pas conservées ; celles des normal maps sont reconstruites à partir des dérivées UV. UV2 et les canaux supérieurs sont rejetés avec un diagnostic.

Les anciens matériaux diffus reçoivent un métal nul et une rugosité estimée depuis leur brillance si elle existe. Un changement d'aspect après [conversion FBX ou OBJ](doc:export#formats) peut provenir des matériaux plus simples du format de destination.
