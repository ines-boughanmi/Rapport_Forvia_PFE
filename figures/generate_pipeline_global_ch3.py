"""Génère figures/pipeline_global_ch3.png à partir de la même structure que
figures/pipeline_global_ch3.drawio (vue d'ensemble du pipeline du Chapitre 3).
Modifier le .drawio (app.diagrams.net) reste la source éditable; ce script ne
sert qu'à produire un rendu PNG de secours pour la compilation LaTeX.
"""

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

fig, ax = plt.subplots(figsize=(11, 7.6))
ax.set_xlim(0, 1100)
ax.set_ylim(0, 760)
ax.invert_yaxis()
ax.axis("off")

sections = [
    ("3.1 Acquisition des données", 20, 20, 1060, 160, "#6c8ebf", "#1F4E79"),
    ("3.2 Compréhension des données", 20, 200, 1060, 160, "#82b366", "#2E5E1E"),
    ("3.3 Prétraitement et ingénierie des features", 20, 380, 1060, 160, "#d79b00", "#9C6500"),
    ("3.4 Stockage et gestion des données", 20, 560, 1060, 160, "#9673a6", "#5B3A6E"),
]

for label, x, y, w, h, edge, txtcolor in sections:
    rect = FancyBboxPatch((x, y), w, h, boxstyle="square,pad=0", linewidth=1.5,
                           edgecolor=edge, facecolor="none", linestyle=(0, (5, 4)))
    ax.add_patch(rect)
    ax.text(x + 10, y + 16, label, fontsize=12, fontweight="bold", color=txtcolor,
            va="top", ha="left")

boxes = {
    "b1": ("SAP ERP — Table EKBE\n(FORVIA)", 50, 80, 260, 80, "#dae8fc", "#6c8ebf"),
    "b2": ("Palantir\n(Centralisation, nettoyage,\ntransformation)", 350, 80, 260, 80, "#dae8fc", "#6c8ebf"),
    "b3": ("Documents1.csv\nsrc/data/raw/\n294 722 transactions — 2 293 fournisseurs", 650, 80, 380, 80, "#dae8fc", "#6c8ebf"),

    "b4": ("Exploration des variables\n(identification, financières,\ntemporelles, catégorielles)", 50, 260, 320, 80, "#d5e8d4", "#82b366"),
    "b5": ("Statistiques descriptives &\nanalyse des corrélations\n(benchmark attendu vs réel)", 410, 260, 320, 80, "#d5e8d4", "#82b366"),
    "b6": ("Détection des problèmes\n(valeurs manquantes, outliers,\ndéséquilibre, doublons)", 770, 260, 260, 80, "#d5e8d4", "#82b366"),

    "b7": ("Nettoyage\n(agrégation PO/Item,\nimputation, outliers IQR)", 50, 440, 240, 80, "#ffe6cc", "#d79b00"),
    "b8": ("Ingénierie des features\n(+30 features,\n5 catégories)", 330, 440, 240, 80, "#ffe6cc", "#d79b00"),
    "b9": ("Labels proxy\n(Rule Engine)", 610, 440, 200, 80, "#ffe6cc", "#d79b00"),
    "b10": ("Normalisation (StandardScaler)\n+ Équilibrage (SMOTE)", 850, 440, 230, 80, "#ffe6cc", "#d79b00"),

    "b11": ("Stockage\n(processed/, rule_based_labels/,\nrisk_scores/, models/)", 50, 620, 300, 80, "#e1d5e7", "#9673a6"),
    "b12": ("Datasets de production\n(transactions_risk.csv,\nsupplier_risk.csv, monitoring_dataset.csv)", 390, 620, 340, 80, "#e1d5e7", "#9673a6"),
    "b13": ("API & Dashboard\nde monitoring IDP", 770, 620, 260, 80, "#fff2cc", "#d6b656"),
}

centers = {}
for key, (text, x, y, w, h, fill, edge) in boxes.items():
    rect = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=8",
                           linewidth=1.5, edgecolor=edge, facecolor=fill)
    ax.add_patch(rect)
    bold = key == "b13"
    ax.text(x + w / 2, y + h / 2, text, fontsize=10.5, ha="center", va="center",
            fontweight="bold" if bold else "normal", linespacing=1.4)
    centers[key] = (x, y, w, h)

def arrow(src, dst, side_src="right", side_dst="left"):
    x, y, w, h = centers[src]
    points = {
        "right": (x + w, y + h / 2),
        "left": (x, y + h / 2),
        "bottom": (x + w / 2, y + h),
        "top": (x + w / 2, y),
    }
    p1 = points[side_src]
    p2 = points[side_dst]
    if side_src == "right" and side_dst == "left":
        path = [p1, p2]
    else:
        mid = ((p1[0] + p2[0]) / 2, p1[1])
        path = [p1, (p1[0], mid[1] + (p2[1] - p1[1]) / 2), (p2[0], mid[1] + (p2[1] - p1[1]) / 2), p2]
    for i in range(len(path) - 1):
        is_last = i == len(path) - 2
        arr = FancyArrowPatch(path[i], path[i + 1],
                               arrowstyle="-|>" if is_last else "-",
                               mutation_scale=15, linewidth=1.8, color="#666666")
        ax.add_patch(arr)

flow = [
    ("b1", "b2", "right", "left"),
    ("b2", "b3", "right", "left"),
    ("b3", "b4", "bottom", "top"),
    ("b4", "b5", "right", "left"),
    ("b5", "b6", "right", "left"),
    ("b6", "b7", "bottom", "top"),
    ("b7", "b8", "right", "left"),
    ("b8", "b9", "right", "left"),
    ("b9", "b10", "right", "left"),
    ("b10", "b11", "bottom", "top"),
    ("b11", "b12", "right", "left"),
    ("b12", "b13", "right", "left"),
]
for src, dst, ss, sd in flow:
    arrow(src, dst, ss, sd)

plt.tight_layout()
plt.savefig("pipeline_global_ch3.png", dpi=200, bbox_inches="tight")
print("Saved pipeline_global_ch3.png")
