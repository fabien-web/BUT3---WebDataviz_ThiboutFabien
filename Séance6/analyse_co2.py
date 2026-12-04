"""Visualisations GoldenViz sur les émissions de CO₂ (données OWID fournies)."""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import pandas as pd


# 1 - Lecture et sélection des pays
DOSSIER = Path(__file__).resolve().parent
FIGURES = DOSSIER / "figures"
FIGURES.mkdir(exist_ok=True)

colonnes = ["country", "year", "iso_code", "co2", "co2_per_capita", "population"]
donnees = pd.read_csv(DOSSIER / "owid_co2.csv", usecols=colonnes)

# Les agrégats (World, continents, groupes de revenu...) ne sont pas des pays.
donnees = donnees[donnees["iso_code"].str.fullmatch(r"[A-Z]{3}", na=False)].copy()
donnees = donnees.dropna(subset=["co2", "co2_per_capita", "population"])
donnees = donnees[donnees["population"] > 0]

annee = 2025
classement = donnees[donnees["year"] == annee].nlargest(10, "co2").copy()
pays_comparables = classement["country"].tolist()

noms = {
    "China": "Chine", "United States": "États-Unis", "India": "Inde",
    "Russia": "Russie", "Japan": "Japon", "Iran": "Iran",
    "Indonesia": "Indonésie", "Saudi Arabia": "Arabie saoudite",
    "South Korea": "Corée du Sud", "Germany": "Allemagne",
}

# Même couleur par pays d'une figure à l'autre ; autres pays en gris neutre.
couleurs = {
    "China": "#166A82", "United States": "#D07B46",
    "India": "#368B70", "Saudi Arabia": "#8161A8",
    "Germany": "#7F8794",
}
def couleur(nom):
    return couleurs.get(nom, "#A8B5C2")

def format_nombre(n, decimales=0):
    return f"{n:,.{decimales}f}".replace(",", " ").replace(".", ",")

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11,
    "axes.titlesize": 17, "axes.titleweight": "bold",
    "axes.labelcolor": "#25364A", "text.color": "#25364A",
    "xtick.color": "#516171", "ytick.color": "#25364A",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.spines.left": False, "axes.spines.bottom": False,
    "savefig.facecolor": "white", "figure.facecolor": "white",
})


def finition_barres(ax, xmax, unite):
    ax.set_xlim(0, xmax * 1.22)
    ax.set_xlabel(unite, fontsize=11, labelpad=13)
    ax.set_axisbelow(True)
    ax.xaxis.grid(True, color="#E5EAF0", linewidth=0.9)
    ax.yaxis.grid(False)
    ax.tick_params(axis="both", length=0)


def enregistrer(fig, nom):
    fig.savefig(FIGURES / nom, dpi=190, bbox_inches="tight", pad_inches=0.28)
    plt.close(fig)


# 2 - Visualisation n°1 : émissions totales annuelles
volume = classement.sort_values("co2")
fig, ax = plt.subplots(figsize=(11.5, 6.7))
fig.subplots_adjust(left=0.20, right=0.93, top=0.82, bottom=0.18)
barres = ax.barh([noms[x] for x in volume["country"]], volume["co2"],
                 color=[couleur(x) for x in volume["country"]], height=0.69)
finition_barres(ax, volume["co2"].max(), "Émissions territoriales annuelles (millions de tonnes de CO₂)")
ax.xaxis.set_major_formatter(ticker.FuncFormatter(lambda x, _: format_nombre(x)))
for barre, val in zip(barres, volume["co2"]):
    ax.text(val + volume["co2"].max() * 0.014,
            barre.get_y() + barre.get_height() / 2,
            format_nombre(val), va="center", fontsize=10.5, fontweight="bold")
fig.text(0.06, 0.955, "01  |  En volume, la Chine est de loin le premier émetteur", fontsize=18, weight="bold")
fig.text(0.06, 0.908, "Les 10 pays aux émissions territoriales les plus élevées en 2025", fontsize=11, color="#556678")
fig.text(0.06, 0.035, "Source : Our World in Data, fichier owid_co2.csv · CO₂ fossile et industrie, hors changement d'usage des sols", fontsize=9, color="#67788A")
enregistrer(fig, "01_emissions_totales.png")


# 3 - Visualisation n°2 : exactement les mêmes pays, par habitant
par_habitant = classement.sort_values("co2_per_capita")
fig, ax = plt.subplots(figsize=(11.5, 6.7))
fig.subplots_adjust(left=0.20, right=0.93, top=0.82, bottom=0.18)
barres = ax.barh([noms[x] for x in par_habitant["country"]], par_habitant["co2_per_capita"],
                 color=[couleur(x) for x in par_habitant["country"]], height=0.69)
finition_barres(ax, par_habitant["co2_per_capita"].max(), "Émissions territoriales (tonnes de CO₂ par habitant)")
ax.xaxis.set_major_formatter(ticker.FuncFormatter(lambda x, _: format_nombre(x)))
for barre, val in zip(barres, par_habitant["co2_per_capita"]):
    ax.text(val + par_habitant["co2_per_capita"].max() * 0.014,
            barre.get_y() + barre.get_height() / 2,
            format_nombre(val, 2), va="center", fontsize=10.5, fontweight="bold")
fig.text(0.06, 0.955, "02  |  Par habitant, le classement s'inverse", fontsize=18, weight="bold")
fig.text(0.06, 0.908, "Les MÊMES 10 pays qu'en figure 01, classés selon leurs émissions par habitant en 2025", fontsize=11, color="#556678")
fig.text(0.06, 0.035, "Important : ce n'est pas le top 10 mondial par habitant. Source : Our World in Data, fichier fourni.", fontsize=9, color="#67788A")
enregistrer(fig, "02_emissions_par_habitant.png")


# 4 - Visualisation n°3 : changer de période et d'indicateur
selection = ["China", "United States", "India", "Germany"]
evolution = donnees[donnees["country"].isin(selection) & donnees["year"].between(1990, 2025)].copy()
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.6, 5.85), sharex=True)
fig.subplots_adjust(left=0.07, right=0.85, top=0.78, bottom=0.19, wspace=0.28)
for pays in selection:
    lignes = evolution[evolution["country"] == pays].sort_values("year")
    for ax, col in [(ax1, "co2"), (ax2, "co2_per_capita")]:
        ax.plot(lignes["year"], lignes[col], linewidth=2.6, color=couleur(pays))
        fin = lignes.iloc[-1]
        if pd.notna(fin[col]):
            ax.plot(fin["year"], fin[col], "o", ms=5, color=couleur(pays))
            ax.text(2026, fin[col], noms[pays], va="center", color=couleur(pays), fontsize=9.4, weight="bold")

for ax in (ax1, ax2):
    ax.set_xlim(1989, 2036)
    ax.set_ylim(bottom=0)
    ax.set_xticks([1990, 2000, 2010, 2020, 2025])
    ax.grid(axis="y", color="#E6EBF0", linewidth=0.9)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)
    ax.set_xlabel("Année", labelpad=10)
ax1.set_ylim(top=14000)
ax2.set_ylim(top=24)
ax1.set_ylabel("Millions de tonnes de CO₂")
ax2.set_ylabel("Tonnes de CO₂ par habitant")
ax1.yaxis.set_major_formatter(ticker.FuncFormatter(lambda x, _: format_nombre(x)))
ax1.set_title("Émissions totales", loc="left", fontsize=14, pad=13)
ax2.set_title("Émissions par habitant", loc="left", fontsize=14, pad=13)
fig.text(0.06, 0.950, "03  |  La période et l'indicateur changent le récit", fontsize=18, weight="bold")
fig.text(0.06, 0.899, "Quatre pays, deux indicateurs séparés, même période : 1990–2025", fontsize=11, color="#556678")
fig.text(0.06, 0.042, "Source : Our World in Data, fichier fourni · Pas de double axe : unités et échelles indépendantes.", fontsize=9, color="#67788A")
enregistrer(fig, "03_evolution_1990_2025.png")


# 5 - Comparaison pédagogique d'une échelle trompeuse et de sa correction
chine = donnees[(donnees["country"] == "China") & donnees["year"].isin([2024, 2025])].sort_values("year")
assert len(chine) == 2, "Les années 2024 et 2025 doivent être présentes pour la Chine."
valeurs = chine["co2"].to_numpy()
annees = ["2024", "2025"]
variation = (valeurs[1] / valeurs[0] - 1) * 100
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.7, 5.0))
fig.subplots_adjust(left=0.085, right=0.97, top=0.75, bottom=0.31, wspace=0.33)
for ax, titre in [(ax1, "À ÉVITER · Axe tronqué"), (ax2, "VERSION CORRIGÉE · Axe à zéro")]:
    ax.barh(annees, valeurs, color=["#8CB8C5", "#166A82"], height=0.57)
    ax.invert_yaxis()
    ax.set_title(titre, fontsize=13, loc="left", pad=15,
                 color="#AC453C" if ax == ax1 else "#23745B")
    ax.tick_params(length=0)
    ax.grid(axis="x", color="#E6EBF0")
    ax.set_axisbelow(True)
    ax.set_xlabel("Millions de tonnes de CO₂", fontsize=10)
    ax.xaxis.set_major_formatter(ticker.FuncFormatter(lambda x, _: format_nombre(x)))
    for i, val in enumerate(valeurs):
        ax.text(0.98, 1 - (i + 0.5)/2, format_nombre(val),
                transform=ax.transAxes, ha="right", va="center", fontsize=10,
                weight="bold", bbox={"facecolor": "white", "edgecolor": "none", "alpha": .85, "pad": 2})
ax1.set_xlim(12380, 12440)
ax2.set_xlim(0, 13500)
fig.text(0.085, 0.105, "La différence paraît importante : l'axe commence à 12 380 Mt.",
         fontsize=10, color="#AC453C")
fig.text(0.56, 0.105, "L'axe part de zéro : variation de faible amplitude.",
         fontsize=10, color="#23745B")
fig.text(0.055, 0.953, "04  |  Un axe tronqué amplifie artificiellement une faible variation", fontsize=17, weight="bold")
fig.text(0.055, 0.889, f"Chine, 2024 et 2025 : +{format_nombre(variation, 2)} % seulement. Les deux panneaux montrent les mêmes valeurs.", fontsize=11, color="#556678")
fig.text(0.055, 0.035, "L'illustration de gauche est volontairement trompeuse et ne doit pas servir à communiquer le résultat.", fontsize=9, color="#67788A")
enregistrer(fig, "04_echelle_trompeuse_vs_corrigee.png")

print("Figures enregistrées dans :", FIGURES)
print("Top 10 en volume, 2025 :")
print(classement[["country", "co2", "co2_per_capita"]].to_string(index=False))
print("Part du top 10 dans le total mondial en 2025 : à calculer avec la ligne World du CSV")
print("Variation Chine 2024-2025 :", round(variation, 3), "%")
