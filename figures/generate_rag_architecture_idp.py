"""Génère figures/rag_architecture_idp.png à partir de la même structure que
figures/rag_architecture_idp.drawio (architecture du chatbot IDP basé sur RAG :
indexation sentence-transformers/ChromaDB puis génération via Groq/Ollama).
Modifier le .drawio (app.diagrams.net) reste la source éditable; ce script ne
sert qu'à produire un rendu PNG de secours pour la compilation LaTeX.
"""

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Polygon

fig, ax = plt.subplots(figsize=(11, 7.8))
ax.set_xlim(0, 1100)
ax.set_ylim(0, 800)
ax.invert_yaxis()
ax.axis("off")

ax.text(550, 12, "Architecture du Chatbot IDP (RAG) — Indexation et traitement des requêtes",
        fontsize=14, fontweight="bold", color="#1F4E79", ha="center", va="top")

# ---------------------------------------------------------------------------
# Section containers
# ---------------------------------------------------------------------------
sections = [
    ("Indexation des données (hors ligne — au démarrage du serveur)",
     20, 30, 1060, 300, "#6c8ebf", "#1F4E79"),
    ("Traitement d'une requête utilisateur (en ligne)",
     20, 350, 1060, 410, "#b85450", "#990000"),
]

for label, x, y, w, h, edge, txtcolor in sections:
    rect = FancyBboxPatch((x, y), w, h, boxstyle="square,pad=0", linewidth=1.5,
                           edgecolor=edge, facecolor="none", linestyle=(0, (5, 4)))
    ax.add_patch(rect)
    ax.text(x + 10, y + 16, label, fontsize=12, fontweight="bold", color=txtcolor,
            va="top", ha="left")

# ---------------------------------------------------------------------------
# Boxes
# ---------------------------------------------------------------------------
boxes = {
    "idx1": ("Sources de données\n(transactions_risk.csv, supplier_risk.csv,\nContracts.csv, products/*.csv)",
             50, 100, 280, 110, "#dae8fc", "#6c8ebf", False),
    "idx2": ("Construction des documents\n(1 ligne = 1 document texte\n+ métadonnées : ID, score, risque, fournisseur...)",
             400, 100, 300, 110, "#dae8fc", "#6c8ebf", False),
    "idx3": ("Embeddings\nsentence-transformers\n(all-MiniLM-L6-v2, 384 dim.)",
             770, 70, 270, 80, "#d5e8d4", "#82b366", False),
    "idx4": ("ChromaDB\nIndex vectoriel persistant\n(collection p2p_copilot_v2, similarité cosinus)",
             770, 190, 270, 100, "#d5e8d4", "#82b366", True),

    "q1": ("Question utilisateur\n(IDP ChatBot — interface React)",
           50, 420, 220, 100, "#e1d5e7", "#9673a6", False),
    "q4": ("Embedding de la requête\n(sentence-transformers)",
           590, 420, 220, 100, "#d5e8d4", "#82b366", False),
    "q6": ("Génération de la réponse\nGroq LLM (cloud)\nou Ollama (local)",
           860, 420, 180, 100, "#ffe6cc", "#d79b00", True),
    "q3": ("Lookup exact\n(pandas — transactions_risk_table /\nsupplier_risk_table)",
           320, 590, 220, 100, "#f8cecc", "#b85450", False),
    "q5": ("Fusion du contexte\n(résultats exacts + sémantiques,\n≤ 12 documents, sources)",
           590, 590, 220, 100, "#f8cecc", "#b85450", False),
    "q7": ("Réponse + sources\naffichées dans IDP ChatBot",
           860, 590, 180, 100, "#e1d5e7", "#9673a6", False),
}

centers = {}
for key, (text, x, y, w, h, fill, edge, bold) in boxes.items():
    rect = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=8",
                           linewidth=1.5, edgecolor=edge, facecolor=fill)
    ax.add_patch(rect)
    ax.text(x + w / 2, y + h / 2, text, fontsize=10.5, ha="center", va="center",
            fontweight="bold" if bold else "normal", linespacing=1.4)
    centers[key] = (x, y, w, h)

# q2: decision diamond
q2_x, q2_y, q2_w, q2_h = 320, 410, 220, 120
diamond = Polygon(
    [(q2_x, q2_y + q2_h / 2), (q2_x + q2_w / 2, q2_y),
     (q2_x + q2_w, q2_y + q2_h / 2), (q2_x + q2_w / 2, q2_y + q2_h)],
    closed=True, linewidth=1.5, edgecolor="#d6b656", facecolor="#fff2cc")
ax.add_patch(diamond)
ax.text(q2_x + q2_w / 2, q2_y + q2_h / 2,
        "Extraction d'un ID ?\n(regex transaction_id /\nsupplier_id dans la question)",
        fontsize=10.5, ha="center", va="center", linespacing=1.4)
centers["q2"] = (q2_x, q2_y, q2_w, q2_h)

# ---------------------------------------------------------------------------
# Arrows
# ---------------------------------------------------------------------------

def arrow(src, dst, side_src="right", side_dst="left", frac_src=0.5, frac_dst=0.5):
    x, y, w, h = centers[src]
    points = {
        "right": (x + w, y + h * frac_src),
        "left": (x, y + h * frac_src),
        "bottom": (x + w * frac_src, y + h),
        "top": (x + w * frac_src, y),
    }
    p1 = points[side_src]
    x2, y2, w2, h2 = centers[dst]
    points2 = {
        "right": (x2 + w2, y2 + h2 * frac_dst),
        "left": (x2, y2 + h2 * frac_dst),
        "bottom": (x2 + w2 * frac_dst, y2 + h2),
        "top": (x2 + w2 * frac_dst, y2),
    }
    p2 = points2[side_dst]
    if side_src == "right" and side_dst == "left":
        path = [p1, p2]
    else:
        mid = ((p1[0] + p2[0]) / 2, p1[1])
        path = [p1, (p1[0], mid[1] + (p2[1] - p1[1]) / 2), (p2[0], mid[1] + (p2[1] - p1[1]) / 2), p2]
    return path


def draw_path(path, dashed=False, label=None):
    for i in range(len(path) - 1):
        is_last = i == len(path) - 2
        arr = FancyArrowPatch(path[i], path[i + 1],
                               arrowstyle="-|>" if is_last else "-",
                               mutation_scale=15, linewidth=1.8, color="#666666",
                               linestyle="dashed" if dashed else "solid")
        ax.add_patch(arr)
    if label:
        mx = sum(p[0] for p in path) / len(path)
        my = sum(p[1] for p in path) / len(path)
        ax.text(mx, my, label, fontsize=8.5, ha="center", va="center",
                color="#990000", style="italic",
                bbox=dict(facecolor="white", edgecolor="none", alpha=0.85, pad=1))


# Section 1: Indexation
draw_path(arrow("idx1", "idx2", "right", "left"))
draw_path(arrow("idx2", "idx3", "right", "left"))
draw_path(arrow("idx3", "idx4", "bottom", "top"))

# Section 2: Traitement d'une requête
draw_path(arrow("q1", "q2", "right", "left"))
draw_path(arrow("q2", "q3", "bottom", "top"), label="oui (ID trouvé)")
draw_path(arrow("q2", "q4", "right", "left"), label="non")

# Cross-section: requête <-> ChromaDB
draw_path(arrow("q4", "idx4", "top", "bottom", frac_src=0.3, frac_dst=0.3),
          dashed=True, label="top-k (cosinus)")
draw_path(arrow("idx4", "q5", "bottom", "top", frac_src=0.7, frac_dst=0.5),
          dashed=True, label="résultats top-k")

draw_path(arrow("q3", "q5", "right", "left"))
draw_path(arrow("q5", "q6", "right", "top", frac_dst=1.0), label="contexte")
draw_path(arrow("q6", "q7", "bottom", "top"))

# ---------------------------------------------------------------------------
# Annotations
# ---------------------------------------------------------------------------
ax.text(565, 715, "Récupération (Retrieval)", fontsize=11, fontweight="bold",
        color="#990000", ha="center", va="center", style="italic")
ax.text(950, 715, "Génération (Generation)", fontsize=11, fontweight="bold",
        color="#990000", ha="center", va="center", style="italic")

plt.tight_layout()
plt.savefig("rag_architecture_idp.png", dpi=200, bbox_inches="tight")
print("Saved rag_architecture_idp.png")
