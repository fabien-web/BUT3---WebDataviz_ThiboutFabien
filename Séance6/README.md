# Émissions de CO₂ : une même donnée, plusieurs interprétations

**BUT 3 Science des données — Data Visualization — Séance 6**  
**Source :** [Our World in Data — CO₂ Data](https://github.com/owid/co2-data) · **Référence graphique :** [GoldenViz, Wajdi Ben Saad](https://goldenviz.org/fr/)

## Objectif

**Quels pays contribuent le plus aux émissions de CO₂, et comment notre interprétation change-t-elle selon les indicateurs et les représentations utilisés ?**

Pour répondre à cette question, on compare les émissions annuelles de CO₂ de plusieurs pays. On s'intéresse surtout à la manière dont le choix d'un indicateur, d'une période ou d'une échelle peut modifier le message transmis par un graphique. L'objectif n'est donc pas de multiplier les figures, mais de comprendre ce qu'elles permettent réellement d'affirmer.

## Données et choix méthodologiques

On utilise le fichier `owid_co2.csv` de *Our World in Data*, avec les colonnes `country`, `year`, `co2`, `co2_per_capita`, `population` et `iso_code`. On conserve uniquement les pays, en excluant les regroupements tels que les continents et les catégories de revenus.

Les valeurs correspondent aux **émissions territoriales de CO₂ issues des combustibles fossiles et de l'industrie**, hors changement d'usage des sols. La colonne `co2` est exprimée en **millions de tonnes (Mt)**, tandis que `co2_per_capita` est exprimée en **tonnes par habitant**.

Pour comparer les deux indicateurs sans changer de population étudiée, on retient d'abord **les dix pays ayant les émissions totales les plus élevées en 2025**. On représente ensuite **ces mêmes dix pays** avec l'indicateur par habitant. Il ne faut donc pas interpréter le deuxième graphique comme un classement mondial des dix premiers pays par habitant.

## 1. Émissions totales : qui émet le plus ?

![Classement des émissions totales de CO₂ en 2025](01_emissions_totales.png)

En 2025, la Chine arrive nettement en tête avec environ **12 417 Mt de CO₂**, devant les États-Unis (**5 036 Mt**) et l'Inde (**3 203 Mt**). Avec cet indicateur, on identifie les pays qui contribuent le plus au **volume annuel** des émissions étudiées.

Ce classement est pertinent si l'on cherche où se concentrent les émissions totales. En revanche, il dépend notamment de la population, du niveau d'activité industrielle et de la structure énergétique des pays. On ne peut donc pas l'utiliser directement pour comparer les émissions moyennes par habitant.

## 2. Émissions par habitant : le classement change

![Classement par habitant des mêmes dix pays en 2025](02_emissions_par_habitant.png)

Lorsqu'on remplace les émissions totales par les émissions par habitant, le classement évolue fortement. **Parmi les dix pays retenus**, l'Arabie saoudite arrive en tête avec **18,46 t/hab**, suivie des États-Unis (**14,50 t/hab**). La Chine se situe à **8,77 t/hab** et l'Inde à **2,19 t/hab**.

On obtient donc deux lectures différentes **sans changer les pays ni l'année**. Dans le premier graphique, on mesure la contribution absolue aux émissions annuelles. Dans le second, on rapporte cette contribution à la population. Les deux résultats ne se contredisent pas : ils ne répondent simplement pas à la même question.

Il faut également garder à l'esprit que l'indicateur par habitant est une **moyenne nationale**, et non la mesure des émissions personnelles de chaque résident.

## 3. Le choix de la période modifie aussi la lecture

![Évolution du CO₂ total et par habitant de 1990 à 2025](03_evolution_1990_2025.png)

Un classement sur une seule année ne permet pas de décrire une trajectoire historique. On représente donc l'évolution de la Chine, des États-Unis, de l'Inde et de l'Allemagne entre **1990 et 2025**.

On constate notamment que les émissions totales de la Chine, inférieures à celles des États-Unis en 1990, leur sont largement supérieures en 2025. De son côté, l'Allemagne présente une diminution importante sur cette période. Les courbes par habitant racontent également une autre histoire que les seuls volumes totaux : elles montrent, par exemple, la diminution du niveau américain par habitant sur le long terme.

On utilise volontairement **deux panneaux séparés**, car les indicateurs n'ont pas la même unité. Un double axe aurait pu suggérer des rapprochements visuels trompeurs entre les séries.

## 4. Une échelle trompeuse et sa correction

![Comparaison d'un axe tronqué et d'un axe démarrant à zéro](04_echelle_trompeuse_vs_corrigee.png)

Pour illustrer directement l'importance des choix graphiques, on reprend les émissions de la Chine en **2024 et 2025**. Elles passent d'environ **12 401 à 12 417 Mt**, soit une hausse de seulement **0,13 %**.

À gauche, on tronque volontairement l'axe horizontal : la différence semble très importante. À droite, on conserve exactement les mêmes valeurs, mais on fait commencer l'axe à zéro. L'augmentation apparaît alors pour ce qu'elle est : **une variation très faible par rapport au volume total**.

Le panneau de gauche est un **contre-exemple pédagogique**, et non une représentation à utiliser seule pour communiquer un résultat. Le panneau de droite est la version corrigée.

## 5. Règles GoldenViz appliquées

On s'appuie sur les règles du cours (https://goldenviz.org/fr/), en particulier celles qui protègent la lisibilité et l'intégrité de la comparaison.

| Règle | Application dans notre analyse |
|---|---|
| **17 — Échelle appropriée** | Les diagrammes en barres destinés à l'analyse partent de zéro. La figure 4 montre le risque d'un axe tronqué. |
| **18 — Type de graphique** | On utilise des barres pour classer les pays et des lignes pour représenter l'évolution annuelle. |
| **20 — Éviter les doubles axes** | Les deux indicateurs temporels sont séparés dans deux panneaux, chacun avec son unité. |
| **22 — Rapport hauteur/largeur cohérent** | On garde des dimensions proches pour les deux classements afin de ne pas accentuer artificiellement les différences. |
| **24 — Couleurs catégorielles cohérentes** | Un même pays conserve la même couleur entre les figures ; les autres restent dans des tons neutres. |
| **1 à 3 — Informations essentielles** | Les titres, les axes, les années, les unités et la source sont indiqués pour rendre chaque graphique compréhensible. |

On a aussi limité le nombre de pays affichés, trié les barres et conservé des étiquettes lisibles. Ces choix facilitent les comparaisons sans surcharger les figures.

## 6. Limites de l'analyse

Nos graphiques portent sur le **CO₂ territorial**. Ils ne représentent ni l'ensemble des gaz à effet de serre, ni les émissions attribuées à la consommation des habitants : les émissions liées aux biens importés restent comptabilisées dans les territoires où ces biens sont produits. L'indicateur par habitant ne doit pas non plus être interprété comme une responsabilité individuelle.

Les chiffres de 2025 sont ceux du fichier utilisé pour cet exercice et peuvent être révisés. Enfin, on étudie ici les **émissions annuelles**, et non les émissions historiques cumulées. Pour discuter des responsabilités sur le long terme, il faudrait compléter l'analyse avec d'autres indicateurs.

## Conclusion

Cette comparaison montre qu'**une visualisation peut être correcte sans raconter toute l'histoire**. La Chine domine les émissions totales en 2025, mais le classement change sensiblement quand on rapporte ces émissions au nombre d'habitants. De même, une comparaison limitée à une seule année ne raconte pas la même chose qu'une évolution sur plusieurs décennies.

On retient surtout que le choix des **indicateurs, des périodes, des échelles et des catégories comparées** doit découler de la question posée. Une bonne visualisation ne cherche pas à produire l'effet le plus impressionnant : elle doit permettre au lecteur de comprendre les données sans exagérer les écarts.

## Reproduire les figures

Le dossier contient `owid_co2.csv`, le script `analyse_co2.py`, ce README et les quatre images PNG. Pour régénérer les figures, on installe `pandas` et `matplotlib`, puis on lance le script depuis le dossier de l'exercice :

```bash
pip install pandas matplotlib
python analyse_co2.py
```

Les quatre PNG sont enregistrés **dans le même dossier que le README**, ce qui permet leur affichage direct sur GitHub.

**Références :** [Données OWID](https://github.com/owid/co2-data) · [Documentation des sources OWID](https://ourworldindata.org/co2-dataset-sources) · [GoldenViz — Les 25 règles d'or](https://goldenviz.org/fr/)

