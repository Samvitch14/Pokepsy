# Sac à dos 0-1 — recherche aléatoire et softmax

Projet de groupe d'algorithmique avancée en M1.

**Dépôt :** <https://github.com/Samvitch14/Pokepsy>  
**Adresse renseignée dans le formulaire de rendu :** Oui

## Membres et responsabilités

| Membre | Compte GitHub | Responsabilité principale |
|---|---|---|
| RAKOTOZANAKA Aurelien | [@AurelienRktz](https://github.com/AurelienRktz) | Coordination, chargement des instances, validation, tentative uniforme et solveur à budget |
| RAZAFINDRAJERY Andriane Saphah Diane | [@Saphah](https://github.com/Saphah)| Qualités, glouton, softmax et vérification du tirage pondéré |
| ANDRIAMANOHISOA Somaya Tahiry | [@maya069](https://github.com/maya069) | Protocole expérimental, CSV et agrégation des résultats |
| MAROLAHY Sammy Frederic | [@Samvitch14](https://github.com/Samvitch14) | Tests complémentaires, cas limites et interface en ligne de commande |
| MAHATANA Steeven Chris | [@Neveets-chris](https://github.com/Neveets-chris) | Courbe, analyse des résultats et compte rendu final |

## État du projet

Ce premier jalon contient la contribution d'Aurélien pour la partie 1 :

- chargement et validation des dix instances JSON ;
- validation d'une sélection d'objets ;
- construction d'une tentative uniforme depuis un sac vide ;
- solveur à budget avec verdict `OUI` ou `INCONNU` ;
- tests déterministes de cette partie.

Les stratégies gloutonne et softmax, les expériences complètes, les CSV, la courbe et le compte rendu final seront ajoutés dans les contributions suivantes des autres membres.

## Vérification

Depuis la racine du dépôt :

```powershell
py -m unittest discover -s tests -v
```

Les tests vérifient notamment les décisions manuelles de `cours_3`, les indices invalides, les doublons, la reproductibilité de la tentative uniforme et le verdict `INCONNU` sur `impossible_3`.

## Transparence sur l'usage de l'IA

OpenAI Codex a été utilisé pour analyser l'énoncé, structurer le projet, générer une première version du code et préparer les tests. Chaque membre doit relire, vérifier et pouvoir expliquer sa contribution avant le rendu.
