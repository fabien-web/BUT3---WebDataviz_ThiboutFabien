# Une même donnée, plusieurs interprétations — Émissions de CO₂

**Data Visualization · Séance 6 · Our World in Data / GoldenViz**

## Problématique

**Quels pays contribuent le plus aux émissions de CO₂ et comment l'interprétation change-t-elle selon les indicateurs, les échelles et les périodes ?**

Un pays peut être le premier émetteur de CO₂ en volume sans être celui qui émet le plus par habitant. Les deux affirmations ne se contredisent pas : elles répondent à **deux questions différentes**. Le travail compare volontairement deux représentations construites à partir du même fichier, puis examine l'effet du choix de la période et d'une échelle trompeuse.

## Données et méthode

- **Source :** [Our World in Data — CO₂ and Greenhouse Gas Emissions](https://github.com/owid/co2-data).
- **Fichier utilisé :** `owid_co2.csv` (copie fournie pour l'exercice, données disponibles jusqu'en **2025**).
- **Année du classement :** **2025** ; **analyse temporelle : 1990–2025**.
- **Indicateurs :** `co2` (millions de tonnes de CO₂ par an), `co2_per_capita` (tonnes de CO₂ par habitant et par an), `population`, `country`, `year`, `iso_code`.
- **Périmètre :** émissions territoriales de CO₂ liées aux combustibles fossiles et à l'industrie, **hors changement d'usage des sols**. Ce ne sont ni l'ensemble des gaz à effet de serre, ni les émissions attribuées à la consommation finale.

Les regroupements (« World », continents, groupes de revenu…) sont exclus en ne retenant que les codes pays à trois lettres présents dans le fichier, avec des indicateurs et une population renseignés. Les **dix pays** de la première figure sont sélectionnés selon leurs **émissions totales en 2025** ; on conserve **exactement ces mêmes dix pays** dans la deuxième figure. Cette condition est essentielle pour isoler l'effet du changement d'indicateur. Ce choix **ne constitue pas** un classement mondial des dix premiers pays par habitant.

## 1. Comparer les émissions totales

![Classement des dix plus gros émetteurs en volume, 2025](figures/01_emissions_totales.png)

**Lecture :** en 2025, la Chine émet environ **12 417 millions de tonnes** de CO₂, contre **5 036 millions** pour les États-Unis et **3 203 millions** pour l'Inde. Dans cet indicateur, la Chine arrive nettement en tête, avec un volume environ **2,47 fois** supérieur à celui des États-Unis.

Le classement traduit la **contribution absolue annuelle** au CO₂ territorial. Il est donc pertinent pour identifier les pays dont les émissions représentent le volume le plus important. En revanche, il est influencé par la taille de la population, l'industrialisation et la structure économique ; il ne dit pas, à lui seul, combien émet un habitant moyen.

## 2. Comparer les émissions par habitant — mêmes pays, autre conclusion

![Classement par habitant des mêmes dix pays, 2025](figures/02_emissions_par_habitant.png)

**Lecture :** parmi **ces dix mêmes pays**, l'Arabie saoudite passe en tête, avec **18,46 tonnes par habitant**, devant les États-Unis (**14,50**). La Chine descend à **8,77**, tandis que l'Inde se situe à **2,19 tonnes par habitant**. L'Arabie saoudite présente donc une valeur par habitant environ **8,44 fois** supérieure à celle de l'Inde au sein de ce groupe.

**Pourquoi l'interprétation change :** les émissions totales mesurent un **volume de CO₂** ; les émissions par habitant rapportent ce volume à la **population**. La première mesure répond à « qui contribue le plus au total annuel ? », la seconde à « où les émissions territoriales moyennes par habitant sont-elles les plus élevées ? ». Elles sont complémentaires, pas interchangeables.

**Précaution :** la figure 2 ne montre pas les dix premières valeurs *mondiales* par habitant. Le périmètre reste celui des dix plus gros émetteurs en volume, choisi pour rendre la comparaison équitable et explicite.

## 3. L'effet de la période : de 1990 à 2025

![Évolution comparée des émissions totales et par habitant, 1990–2025](figures/03_evolution_1990_2025.png)

Les séries historiques renforcent la différence de lecture :

- **Chine :** les émissions totales passent d'environ **2 488 Mt en 1990** à **12 417 Mt en 2025**. En 1990, elles étaient inférieures à celles des États-Unis ; en 2025, elles leur sont supérieures.
- **États-Unis :** les émissions totales passent de **5 130 Mt** à **5 036 Mt** sur ces deux dates, soit une variation de **−1,8 %**, tandis que les émissions par habitant passent de **20,25** à **14,50 t/hab**.
- **Inde :** les émissions totales passent d'environ **584 Mt** à **3 203 Mt** ; pourtant, les émissions par habitant en 2025 (**2,19 t/hab**) restent nettement inférieures à celles des autres pays représentés.
- **Allemagne :** ses émissions totales diminuent d'environ **45,6 %** entre 1990 et 2025, et ses émissions par habitant passent de **13,23** à **6,82 t/hab**.

Il serait donc trompeur de déduire une trajectoire historique d'un simple classement réalisé sur une année. **Une année décrit une situation ; une série temporelle décrit une évolution.** Les deux indicateurs sont présentés dans des panneaux distincts : leurs unités ne justifient pas un double axe.

## 4. Une représentation trompeuse, puis sa correction

![Exemple pédagogique d'axe tronqué et de graphique corrigé](figures/04_echelle_trompeuse_vs_corrigee.png)

Cette dernière figure reprend **exactement les mêmes données** pour la Chine en 2024 et 2025 : environ **12 401 Mt**, puis **12 417 Mt**. La variation n'est que de **+0,13 %**.

- **À gauche, version volontairement trompeuse :** l'axe commence à **12 380 Mt**. La longueur visible des barres accentue artificiellement le faible écart. **Ce graphique sert uniquement à montrer le piège et ne doit pas être publié isolément comme une analyse.**
- **À droite, version améliorée :** l'axe repart de **zéro**. La différence apparaît à sa juste échelle, avec des étiquettes numériques permettant de la lire.

Cette démonstration applique directement la **règle 17 — Échelle appropriée** : la longueur d'une barre est un encodage proportionnel, qui perd son sens lorsque son origine est tronquée.

## 5. Règles GoldenViz appliquées

Les règles sont issues du cours [**Les 25 règles d'or de la visualisation de données**](https://goldenviz.org/fr/) de Wajdi Ben Saad.

| Règle | Application concrète | Risque évité |
|---|---|---|
| **1 — Titre clair** | Chaque figure annonce l'indicateur et le message principal. | Confondre volume total et moyenne par habitant. |
| **2 — Étiquettes d'axes** | Axes explicitement intitulés ; les courbes précisent l'année. | Lire des valeurs sans savoir ce qu'elles représentent. |
| **3 — Clarté des unités** | Distinction entre **Mt CO₂/an** et **t CO₂/hab/an**. | Assimiler deux unités incompatibles. |
| **7 — Étiquettes lisibles** | Noms entiers, graduations espacées, chiffres arrondis. | Faire dépendre la lecture de notations scientifiques ou d'étiquettes illisibles. |
| **11 — Trop de catégories** | Dix pays maximum dans les classements ; quatre dans les courbes. | Rendre les résultats impossibles à comparer visuellement. |
| **12 — Trier les barres catégorielles** | Classements ordonnés selon l'indicateur présenté. | Cacher les écarts et l'inversion des positions. |
| **17 — Échelle appropriée** | Toutes les barres analytiques commencent à zéro ; un contre-exemple est annoté. | Exagérer visuellement une différence faible. |
| **18 — Type de graphique** | Barres pour classer les pays ; courbes pour suivre les années. | Suggérer une continuité entre des pays qui ne sont pas ordonnés. |
| **20 — Éviter les doubles axes** | Deux graphiques temporels séparés, un par unité. | Insinuer une relation créée par le réglage de deux échelles. |
| **22 — Rapport hauteur/largeur** | Formats équilibrés et identiques pour les deux classements. | Amplifier ou aplatir artificiellement les différences perçues. |
| **24 — Couleurs catégorielles cohérentes** | Un pays mis en évidence conserve sa couleur d'une figure à l'autre. | Faire passer un changement de couleur pour un changement de groupe. |

## 6. Limites de l'analyse

1. **Territorial ≠ consommation.** Les émissions associées aux importations de biens ne sont pas réattribuées au consommateur final ; les exportations restent comptées dans les territoires où elles sont produites.
2. **CO₂ ≠ ensemble des gaz à effet de serre.** Les émissions liées au changement d'usage des sols ne sont pas incluses dans cet indicateur.
3. **Par habitant ≠ responsabilité individuelle.** Il s'agit d'une moyenne nationale qui reflète notamment les activités industrielles et énergétiques du territoire, et non les émissions personnelles de chaque résident.
4. **Une année récente peut être révisée.** Les chiffres de 2025 sont ceux de la copie du fichier utilisée pour cet exercice, et peuvent être mis à jour dans des éditions ultérieures de la base.
5. **Choix du groupe de pays.** La comparaison par habitant porte seulement sur les dix plus gros émetteurs en volume. D'autres pays pourraient se situer au-dessus si l'on construisait un classement mondial par habitant.
6. **Le passé cumulé n'est pas analysé.** Les émissions annuelles de 2025 ne mesurent pas la responsabilité historique accumulée depuis l'industrialisation ; un autre indicateur serait nécessaire pour traiter cette question.

## Conclusion

**La réponse dépend de la question statistique.** La Chine domine les émissions territoriales **en volume** en 2025, mais elle n'est pas en tête **par habitant** dans le même groupe de pays. Comparer les deux indicateurs avec les mêmes catégories, puis observer leurs évolutions historiques, évite de réduire la contribution au CO₂ à un seul classement.

L'exercice illustre aussi qu'une visualisation peut être numériquement exacte tout en étant trompeuse : **tronquer l'origine des barres** peut amplifier une variation de seulement 0,13 %. L'intégrité graphique repose donc sur les indicateurs choisis, le périmètre comparé et les décisions de représentation.

## Reproduire les graphiques

Le dossier contient le **CSV original**, un script Python et les quatre images PNG déjà générées. **GitHub affiche directement les images intégrées ci-dessus dans ce README**, sans lancer Python ni héberger une application web.

Prérequis : Python 3, puis installation des bibliothèques :

```bash
pip install pandas matplotlib
```

Depuis le dossier contenant le script et le CSV :

```bash
python analyse_co2.py
```

Les figures sont automatiquement enregistrées dans `figures/`. Aucune application Shiny ou Streamlit n'est nécessaire pour consulter le rendu.

**Sources :** [Our World in Data — Dépôt CO₂](https://github.com/owid/co2-data) · [Méthode OWID](https://ourworldindata.org/co2-dataset-sources) · [GoldenViz](https://goldenviz.org/fr/).
