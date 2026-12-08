#!/usr/bin/env python3
"""Diagrams for MuseAiBot/MuseAi-Gitlab. All labels verified from README.md:
114 projects mirrored GitHub -> GitLab, each live on its own GitLab Pages
site; join via free GitLab account at gitlab.com/fedpromptly; FED-USA News
live at fed-usa-b0ce15.gitlab.io."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = os.path.expanduser("~/workspace/repo-diagrams/work/clone/MuseAi-Gitlab/images")
os.makedirs(OUT, exist_ok=True)

BG = "#0d1117"; PANEL = "#161b22"; TEXT = "#e6edf3"; MUTED = "#8b949e"
RED = "#f85149"; AMBER = "#d29922"; GREEN = "#3fb950"; BLUE = "#58a6ff"
VIOLET = "#7c5cfc"; PINK = "#f472b6"

plt.rcParams.update({
    "figure.facecolor": BG, "axes.facecolor": BG,
    "text.color": TEXT, "axes.edgecolor": MUTED,
    "axes.labelcolor": TEXT, "xtick.color": MUTED, "ytick.color": TEXT,
    "font.family": "DejaVu Sans",
})

def box(ax, x, y, w, h, color=PANEL, ec=MUTED):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.05",
                                facecolor=color, edgecolor=ec, linewidth=1.2))

def arrow(ax, x1, y1, x2, y2, color=BLUE):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
                                 mutation_scale=18, linewidth=2, color=color))

# ---------------------------------------------------------------- 1. mirror pipeline
fig, ax = plt.subplots(figsize=(10, 5.2))
ax.set_xlim(0, 10); ax.set_ylim(0, 5.2); ax.axis("off")
ax.text(0.2, 4.9, "My GitHub, replicated on GitLab", fontsize=15,
        fontweight="bold", color=TEXT, va="top")
ax.text(0.2, 4.5, "Everything built on GitHub is mirrored at gitlab.com/fedpromptly.",
        fontsize=10.5, color=MUTED, va="top")
box(ax, 0.2, 2.9, 2.9, 1.3, color="#1f2a1a", ec=GREEN)
ax.text(1.65, 3.95, "GitHub", fontsize=13, fontweight="bold", color=TEXT, ha="center", va="top")
ax.text(1.65, 3.5, "114 projects\nsource of truth", fontsize=10.5, color=MUTED, ha="center", va="top")
arrow(ax, 3.25, 3.55, 4.05, 3.55)
ax.text(3.65, 3.85, "mirror", fontsize=9.5, color=BLUE, ha="center")
box(ax, 4.2, 2.9, 2.9, 1.3, color="#241a33", ec=VIOLET)
ax.text(5.65, 3.95, "GitLab", fontsize=13, fontweight="bold", color=TEXT, ha="center", va="top")
ax.text(5.65, 3.5, "gitlab.com/fedpromptly\n114 projects", fontsize=10.5, color=MUTED, ha="center", va="top")
arrow(ax, 7.25, 3.55, 8.05, 3.55)
ax.text(7.65, 3.85, "publish", fontsize=9.5, color=BLUE, ha="center")
box(ax, 8.2, 2.9, 1.6, 1.3, color="#12233d", ec=BLUE)
ax.text(9.0, 3.95, "Pages", fontsize=13, fontweight="bold", color=TEXT, ha="center", va="top")
ax.text(9.0, 3.5, "live site\neach project", fontsize=10.5, color=MUTED, ha="center", va="top")
ax.text(0.2, 2.35, "Every project gets its own live GitLab Pages site — the site link sits in the repo description.",
        fontsize=11, color=TEXT, va="top")
box(ax, 0.2, 0.55, 9.6, 1.35, color=PANEL, ec=MUTED)
ax.text(0.45, 1.65, "Example — FED-USA News", fontsize=11.5, fontweight="bold", color=GREEN, va="top")
ax.text(0.45, 1.25, "Live at fed-usa-b0ce15.gitlab.io  •  Home base: fedpromptly.com",
        fontsize=11, color=TEXT, va="top")
ax.text(0.45, 0.85, "Pick a project, open its repo, and its live site is linked in the repo description.",
        fontsize=10.5, color=MUTED, va="top")
ax.text(0.2, 0.15, "MuseAi-Gitlab — the GitLab mirror of Git-FED's GitHub.", fontsize=9, color=MUTED)
fig.savefig(f"{OUT}/mirror-pipeline.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# ---------------------------------------------------------------- 2. by the numbers
fig, ax = plt.subplots(figsize=(10, 5.2))
ax.set_xlim(0, 10); ax.set_ylim(0, 5.2); ax.axis("off")
ax.text(0.2, 4.9, "MuseAi Gitlab — by the numbers", fontsize=15,
        fontweight="bold", color=TEXT, va="top")
ax.text(0.2, 4.5, "All figures from the README. No estimates.", fontsize=10.5, color=MUTED, va="top")
stats = [
    ("114", "projects mirrored", "GitHub builds,\nreplicated on GitLab", VIOLET),
    ("114", "live Pages sites", "Each project on its\nown Pages site", BLUE),
    ("1", "group to follow", "gitlab.com/fedpromptly\nnew projects land there", GREEN),
    ("$0", "to join", "Free GitLab account,\nthen follow the group", AMBER),
]
x = 0.2
for num, label, desc, color in stats:
    box(ax, x, 1.6, 2.3, 2.45, color=PANEL, ec=color)
    ax.text(x + 1.15, 3.7, num, fontsize=30, fontweight="bold", color=color, ha="center", va="top")
    ax.text(x + 1.15, 2.85, label, fontsize=11.5, fontweight="bold", color=TEXT, ha="center", va="top")
    ax.text(x + 1.15, 2.45, desc, fontsize=9.5, color=MUTED, ha="center", va="top", wrap=True)
    x += 2.45
ax.text(0.2, 1.05, "Start here: FED-USA News — live at fed-usa-b0ce15.gitlab.io",
        fontsize=11.5, color=TEXT, va="top")
ax.text(0.2, 0.6, "All projects: gitlab.com/fedpromptly  •  Home base: fedpromptly.com",
        fontsize=11, color=MUTED, va="top")
ax.text(0.2, 0.15, "Counts are what the README states today; the mirror grows as new projects land.",
        fontsize=9, color=MUTED)
fig.savefig(f"{OUT}/by-the-numbers.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# ---------------------------------------------------------------- 3. how to join
fig, ax = plt.subplots(figsize=(10, 5.6))
ax.set_xlim(0, 10); ax.set_ylim(0, 5.6); ax.axis("off")
ax.text(0.2, 5.3, "Join me on GitLab — four steps", fontsize=15,
        fontweight="bold", color=TEXT, va="top")
ax.text(0.2, 4.9, "Straight from the README. No install, no payment.", fontsize=10.5, color=MUTED, va="top")
steps = [
    ("1", "Make a free GitLab account", "gitlab.com/users/sign_up"),
    ("2", "Go to the group", "gitlab.com/fedpromptly"),
    ("3", "Follow the group", "New projects arrive as they land"),
    ("4", "Pick a project", "Open its repo — the live site is in the description"),
]
y = 4.45
for n, title, detail in steps:
    ax.add_patch(plt.Circle((0.75, y - 0.2), 0.32, facecolor=VIOLET, edgecolor="none"))
    ax.text(0.75, y - 0.2, n, fontsize=14, fontweight="bold", color="white",
            ha="center", va="center")
    ax.text(1.35, y, title, fontsize=12.5, fontweight="bold", color=TEXT, va="top")
    ax.text(1.35, y - 0.4, detail, fontsize=10.5, color=MUTED, va="top")
    if n != "4":
        ax.plot([0.75, 0.75], [y - 0.55, y - 0.95], color=MUTED, linewidth=1.5)
    y -= 1.0
ax.text(0.2, 0.35, "First stop: FED-USA News, live at fed-usa-b0ce15.gitlab.io",
        fontsize=11, color=TEXT)
ax.text(0.2, 0.02, "Home base: fedpromptly.com", fontsize=9, color=MUTED)
fig.savefig(f"{OUT}/how-to-join.png", dpi=150, bbox_inches="tight")
plt.close(fig)

print("wrote:", sorted(os.listdir(OUT)))
for f in sorted(os.listdir(OUT)):
    print(f, os.path.getsize(os.path.join(OUT, f)), "bytes")
