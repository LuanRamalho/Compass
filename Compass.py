import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Polygon, FancyArrowPatch
import matplotlib.patheffects as pe

# Ângulo da direção indicada pela bússola
angle = np.pi / 3  # 60°

# -----------------------------
# Configuração da figura
# -----------------------------
fig, ax = plt.subplots(figsize=(8, 8), dpi=140)
fig.patch.set_facecolor("#f5f7fb")
ax.set_facecolor("#f5f7fb")
ax.set_aspect("equal")
ax.axis("off")

# Espaço para deixar o título mais acima sem encostar na letra N
ax.set_xlim(-1.85, 1.85)
ax.set_ylim(-1.85, 1.95)
fig.subplots_adjust(top=0.88, bottom=0.06)

# Título mais alto e com mais respiro
fig.suptitle(
    "Bússola Avançada - Direções Completas",
    fontsize=22,
    fontweight="bold",
    color="#2c3e50",
    y=0.97
)

# -----------------------------
# Estrutura da bússola
# -----------------------------
# Sombra suave externa
shadow = Circle((0.02, -0.02), 1.06, facecolor="none", edgecolor="#b8c2cc",
                linewidth=18, alpha=0.18, zorder=0)
ax.add_patch(shadow)

# Disco principal
main_disk = Circle((0, 0), 1.03, facecolor="#ffffff", edgecolor="#2c3e50",
                   linewidth=3.5, zorder=2)
ax.add_patch(main_disk)

# Anel interno
inner_ring = Circle((0, 0), 0.78, facecolor="none", edgecolor="#d5dbe3",
                    linewidth=1.2, zorder=3)
ax.add_patch(inner_ring)

# Pequeno disco central
center_disk = Circle((0, 0), 0.14, facecolor="#eef2f7", edgecolor="#9aa5b1",
                     linewidth=1.0, zorder=5)
ax.add_patch(center_disk)

# -----------------------------
# Marcas de graus
# -----------------------------
for deg in range(0, 360, 5):
    rad = np.deg2rad(deg)
    if deg % 30 == 0:
        r0, r1, lw, alpha = 0.92, 1.03, 1.8, 0.9
        color = "#657786"
    elif deg % 10 == 0:
        r0, r1, lw, alpha = 0.95, 1.03, 1.0, 0.6
        color = "#8b97a3"
    else:
        r0, r1, lw, alpha = 0.975, 1.03, 0.7, 0.35
        color = "#aab4bf"

    ax.plot(
        [r0 * np.cos(rad), r1 * np.cos(rad)],
        [r0 * np.sin(rad), r1 * np.sin(rad)],
        color=color,
        linewidth=lw,
        alpha=alpha,
        zorder=4
    )

# -----------------------------
# Rosa dos ventos central
# -----------------------------
rose_colors = ["#1f3b57", "#9aa5b1"]
for i, rad in enumerate(np.deg2rad(np.arange(0, 360, 45))):
    r_out = 0.46 if i % 2 == 0 else 0.30
    ax.plot([0, r_out * np.cos(rad)], [0, r_out * np.sin(rad)],
            color=rose_colors[i % 2], linewidth=1.15, alpha=0.8, zorder=4)

# Diamante central
diamond = Polygon(
    [[0, 0.20], [0.055, 0], [0, -0.20], [-0.055, 0]],
    closed=True, facecolor="#dfe6ee", edgecolor="#92a0ad", linewidth=0.8, zorder=6
)
ax.add_patch(diamond)

# -----------------------------
# Seta indicadora
# -----------------------------
arrow_len = 0.98
end_x = arrow_len * np.cos(angle)
end_y = arrow_len * np.sin(angle)

# sombra da seta
shadow_arrow = FancyArrowPatch(
    (0.03, -0.03), (end_x + 0.03, end_y - 0.03),
    arrowstyle="-|>", mutation_scale=42,
    linewidth=4.5, color="#8e9aa7", alpha=0.25, zorder=6
)
ax.add_patch(shadow_arrow)

# corpo metálico da seta
body_arrow = FancyArrowPatch(
    (0, 0), (end_x, end_y),
    arrowstyle="-|>", mutation_scale=42,
    linewidth=2.6, color="#c0392b", zorder=8,
    shrinkA=0, shrinkB=0
)
body_arrow.set_path_effects([
    pe.SimpleLineShadow(offset=(1, -1), alpha=0.15),
    pe.Normal()
])
ax.add_patch(body_arrow)

# pequeno brilho central
glow = Circle((0, 0), 0.035, facecolor="#ffffff", edgecolor="none", alpha=0.9, zorder=9)
ax.add_patch(glow)

# -----------------------------
# Direções cardeais
# -----------------------------
def add_label(text, angle_deg, radius, color, size, weight="bold"):
    rad = np.deg2rad(angle_deg)
    t = ax.text(
        radius * np.cos(rad),
        radius * np.sin(rad),
        text,
        ha="center",
        va="center",
        fontsize=size,
        fontweight=weight,
        color=color,
        zorder=10
    )
    t.set_path_effects([pe.withStroke(linewidth=3, foreground="#f5f7fb")])

# Principais
add_label("N", 90, 1.28, "#1a5276", 18)
add_label("E", 0, 1.28, "#1a5276", 18)
add_label("S", 270, 1.28, "#1a5276", 18)
add_label("W", 180, 1.28, "#1a5276", 18)

# Intercardeais
add_label("NE", 45, 1.28, "#196f3d", 15, weight="normal")
add_label("NW", 135, 1.28, "#196f3d", 15, weight="normal")
add_label("SW", 225, 1.28, "#196f3d", 15, weight="normal")
add_label("SE", 315, 1.28, "#196f3d", 15, weight="normal")

plt.show()
