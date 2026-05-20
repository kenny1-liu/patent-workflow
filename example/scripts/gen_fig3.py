import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch

OUT = os.path.join(os.path.dirname(__file__), "../figures/fig3_architecture.png")

fig, ax = plt.subplots(1, 1, figsize=(16, 11))
fig.patch.set_facecolor('#F8F9FA')
ax.set_facecolor('#F8F9FA')
ax.set_xlim(0, 16)
ax.set_ylim(0, 11)
ax.axis('off')
ax.set_title(
    'Figure 3: B1 Deterministic Epoch-Gated CDC Synchronizer System - Architecture\n'
    'Programmable Epoch-Gated Deterministic CDC Synchronizer System',
    fontsize=12, fontweight='bold', pad=15
)

def box(ax, x, y, w, h, label, sublabel='', fc='#E3F2FD', ec='#1565C0', lw=1.5, fs=9):
    rect = FancyBboxPatch((x, y), w, h,
                          boxstyle="round,pad=0.1",
                          facecolor=fc, edgecolor=ec, linewidth=lw)
    ax.add_patch(rect)
    if sublabel:
        ax.text(x + w/2, y + h*0.65, label, ha='center', va='center',
                fontsize=fs, fontweight='bold', color='#0D47A1')
        ax.text(x + w/2, y + h*0.3, sublabel, ha='center', va='center',
                fontsize=7, color='#37474F')
    else:
        ax.text(x + w/2, y + h/2, label, ha='center', va='center',
                fontsize=fs, fontweight='bold', color='#0D47A1')

def arrow(ax, x1, y1, x2, y2, label='', color='#37474F'):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle='->', color=color, lw=1.5))
    if label:
        mx, my = (x1+x2)/2, (y1+y2)/2
        ax.text(mx+0.15, my, label, fontsize=7.5, color=color, va='center')

# Epoch Generator
box(ax, 5.5, 8.8, 5, 1.8,
    'Epoch Generator IP',
    'clk_dcls_ref -> [N-bit Counter] -> epoch_pulse\nepoch_period_reg (programmable)',
    fc='#FFF8E1', ec='#F57F17', lw=2.0, fs=10)

ax.annotate('', xy=(6.5, 9.5), xytext=(5.0, 9.5),
            arrowprops=dict(arrowstyle='->', color='#37474F', lw=1.5))
ax.text(4.0, 9.55, 'clk_dcls_ref\n(dedicated ref clk)', fontsize=8, color='#37474F',
        ha='center', va='center')

# Distribution Network
box(ax, 4.5, 6.8, 7, 1.2,
    'Epoch Distribution Network',
    'Balanced Buffer Tree  |  skew < epoch_period / 4',
    fc='#F3E5F5', ec='#6A1B9A', lw=1.5, fs=9.5)

arrow(ax, 8.0, 8.8, 8.0, 8.0, 'epoch_pulse', '#F57F17')

# Primary Instance
box(ax, 0.5, 1.0, 6.5, 5.5, '', fc='#E8F5E9', ec='#2E7D32', lw=1.8)
ax.text(3.75, 6.3, 'Primary Instance', ha='center', fontsize=10,
        fontweight='bold', color='#1B5E20')

box(ax, 0.8, 4.2, 5.9, 1.5,
    'DCLS-Aware Sync x M',
    '(one instance per CDC path)',
    fc='#C8E6C9', ec='#388E3C', fs=8.5)

box(ax, 0.8, 2.8, 2.5, 1.0, '2-stage FF\n(metastability)', fc='#DCEDC8', ec='#558B2F', fs=7.5)
box(ax, 3.8, 2.8, 2.5, 1.0, 'epoch-gated\nOutput Reg', fc='#DCEDC8', ec='#558B2F', fs=7.5)

arrow(ax, 2.05, 2.8, 3.8, 3.3, 'interim', '#388E3C')
ax.text(3.75, 1.8, 'signal_out (Primary)', ha='center', fontsize=7.5,
        color='#1B5E20', style='italic')
ax.annotate('', xy=(5.05, 2.0), xytext=(5.05, 2.8),
            arrowprops=dict(arrowstyle='->', color='#1B5E20', lw=1.2))

arrow(ax, 5.0, 6.8, 3.0, 5.7, 'epoch_pulse', '#6A1B9A')

# Checker Instance
box(ax, 9.0, 1.0, 6.5, 5.5, '', fc='#FBE9E7', ec='#BF360C', lw=1.8)
ax.text(12.25, 6.3, 'Checker Instance', ha='center', fontsize=10,
        fontweight='bold', color='#BF360C')

box(ax, 9.3, 4.2, 5.9, 1.5,
    'DCLS-Aware Sync x M',
    '(symmetric to Primary)',
    fc='#FFCCBC', ec='#E64A19', fs=8.5)

box(ax, 9.3, 2.8, 2.5, 1.0, '2-stage FF\n(metastability)', fc='#FFE0B2', ec='#E65100', fs=7.5)
box(ax, 12.3, 2.8, 2.5, 1.0, 'epoch-gated\nOutput Reg', fc='#FFE0B2', ec='#E65100', fs=7.5)

arrow(ax, 10.55, 2.8, 12.3, 3.3, 'interim', '#E64A19')
ax.text(12.25, 1.8, 'signal_out (Checker)', ha='center', fontsize=7.5,
        color='#BF360C', style='italic')
ax.annotate('', xy=(13.55, 2.0), xytext=(13.55, 2.8),
            arrowprops=dict(arrowstyle='->', color='#BF360C', lw=1.2))

arrow(ax, 11.0, 6.8, 12.5, 5.7, 'epoch_pulse', '#6A1B9A')

# Comparator
box(ax, 5.5, 0.2, 5, 0.9, 'Comparator', fc='#FCE4EC', ec='#880E4F', fs=10)

arrow(ax, 5.05, 2.0, 6.5, 1.1, '', '#1B5E20')
arrow(ax, 13.55, 2.0, 9.5, 1.1, '', '#BF360C')
ax.text(8.0, 0.0, 'Mismatch -> Safety Interrupt', ha='center', fontsize=8,
        color='#880E4F', fontweight='bold')

legend_items = [
    mpatches.Patch(facecolor='#FFF8E1', edgecolor='#F57F17', label='Epoch Generator'),
    mpatches.Patch(facecolor='#F3E5F5', edgecolor='#6A1B9A', label='Distribution Network'),
    mpatches.Patch(facecolor='#C8E6C9', edgecolor='#388E3C', label='DCLS-Aware Sync'),
    mpatches.Patch(facecolor='#FCE4EC', edgecolor='#880E4F', label='Comparator'),
]
ax.legend(handles=legend_items, loc='lower right', fontsize=8, framealpha=0.9)

plt.tight_layout()
plt.savefig(OUT, dpi=150, bbox_inches='tight', facecolor='#F8F9FA')
print(f"Saved: {OUT}")
