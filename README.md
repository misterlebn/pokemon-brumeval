# Pokémon : L'Éveil des Monarques

Aventure en 2,5D sur navigateur (WebGL 2) : 6 régions en 3D, personnages en pixels, 493 Pokémon, captures en exploration, quatre Monarques aux combats tous différents, 10 grandes quêtes à étapes, 50 missions, un personnage à ton nom (femme ou homme), un rival, 16 intérieurs à visiter, 12 badges à gagner dans les villages, une Guilde et son Maître, une aventure en 6 chapitres contre la Team Rocket, une maison et un jardin à décorer, un champ, la pêche, des courses et des trésors cachés. Après l'histoire : revanches des Champions, souvenirs des Monarques et Tour de combat.

Version V00.12. Jouer : https://misterlebn.github.io/pokemon-eveil-des-monarques/ ou ouvrir `index.html` dans un navigateur récent, en gardant les dossiers `combat/` et `film/` à côté. Aucune installation.

- **Bouger** : ZQSD ou flèches, Maj (courir), Espace (agir ou sauter), X (rouler), C (s'accroupir), V (monture).
- **Capturer** : la souris vise, clic ou F lance la Ball. R change de Ball, B lance une baie, T change de baie. Au doigt, toucher le Pokémon.
- **Combattre** : talents, objets tenus, météo, statuts et attaques signature. Les 4 attaques et l'objet se choisissent dans le menu, Équipe.
- **Champions** : un par village. Battre ses deux élèves, puis lui. Les badges sont dans le menu, Guilde.
- **Capacités** : chaque Monarque apaisé en donne une (Éclate-Roc, Surf, Escalade, Vol). Vol : un Pokémon Vol. Escalade : une silhouette humaine. Surf : un Pokémon Eau qui ne vole pas.
- **Maison** : à acheter au sud de Clairval (15 000 ₽). Jardin, enclos et garde-robe dans le menu, Maison.
- **Intérieurs** : approcher d'une porte et appuyer sur Espace (labo, Guilde, école, phare, forge, auberge, sanctuaire...).
- **Difficulté** : Tranquille, Normale ou Corsée, dans les options.
- `combat/` : sprites de combat animés (Noir 2 et Blanc 2), chargés pendant le jeu. Option pour revenir aux sprites fixes.
- `src/` : code du jeu. `faire.sh` : construit `index.html`. `pack3.py` à `pack8.py`, `teinte.py` et `tuiles.py` : préparent les images (planches d'origine non fournies). `test/` : robots de test.

Jeu de fan non officiel, sans but commercial. Pokémon et les personnages associés appartiennent à Nintendo, Creatures Inc. et GAME FREAK. Sprites : Pokémon Essentials, PokeAPI, smogon/sprites et pret/pokeemerald. Animations d'attaque : planches de la communauté Pokémon Essentials (dont PRAS), planches RPG Maker XP et pack « Effect and Bullet 16x16 ».
