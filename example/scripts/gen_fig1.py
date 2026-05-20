import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.font_manager import FontProperties

# 配置中文字体支持
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'WenQuanYi Micro Hei']
plt.rcParams['axes.unicode_minus'] = False

OUT = os.path.join(os.path.dirname(__file__), "../figures/fig1_traditional_divergence.png")

t = np.arange(0, 20, 0.01)

def clk(period, offset=0):
    return ((t - offset) % period < period / 2).astype(float)

clk_a = clk(4.0, offset=0)
clk_b = clk(3.0, offset=0.3)
signal_in = np.where(t >= 5.7, 1.0, 0.0)
primary_ff1 = np.where(t >= 6.3, 1.0, 0.0)
checker_ff1 = np.where(t >= 7.5, 1.0, 0.0)
primary_ff2 = np.where(t >= 9.0, 1.0, 0.0)
checker_ff2 = np.where(t >= 12.0, 1.0, 0.0)

signals = [
    (clk_a,       'clk_a\n(源域 250MHz)',         '#1565C0'),
    (clk_b,       'clk_b\n(目标域 333MHz)',        '#E65100'),
    (signal_in,   'signal_in\n(clk_a domain)',     '#2E7D32'),
    (primary_ff1, 'Primary\nFF1_out',              '#6A1B9A'),
    (checker_ff1, 'Checker\nFF1_out',              '#C62828'),
    (primary_ff2, 'Primary\nFF2_out (输出)',        '#00695C'),
    (checker_ff2, 'Checker\nFF2_out (输出)',        '#AD1457'),
]

fig, axes = plt.subplots(len(signals), 1, figsize=(14, 9), sharex=True)
fig.patch.set_facecolor('#FAFAFA')
fig.suptitle(
    'Figure 1：传统 2-stage CDC 同步器在 DCLS 场景下的时序分歧\n'
    '(Dual-Instance Divergence due to Non-Deterministic Metastability Resolution)',
    fontsize=11, fontweight='bold', y=0.98
)

for ax, (sig, label, color) in zip(axes, signals):
    ax.step(t, sig, where='post', color=color, linewidth=1.8)
    ax.set_ylim(-0.3, 1.5)
    ax.set_yticks([0, 1])
    ax.set_yticklabels(['0', '1'], fontsize=7)
    ax.set_ylabel(label, fontsize=7.5, rotation=0,
                  ha='right', va='center', labelpad=80)
    ax.grid(True, alpha=0.25, linestyle='--')
    for spine in ['top', 'right']:
        ax.spines[spine].set_visible(False)

for ax in axes[3:5]:
    ax.axvspan(5.7, 7.5, alpha=0.12, color='red')
    ax.text(6.6, 1.25, '亚稳态窗口', fontsize=7, color='red', ha='center')

axes[5].axvline(x=9.0, color='#00695C', linestyle='--', linewidth=1.2)
axes[6].axvline(x=12.0, color='#AD1457', linestyle='--', linewidth=1.2)
axes[6].annotate(
    '⚠ DCLS 输出分歧！\nPrimary@t=9ns vs Checker@t=12ns',
    xy=(10.5, 0.5), fontsize=8.5, color='#B71C1C', fontweight='bold',
    bbox=dict(boxstyle='round,pad=0.3', facecolor='#FFEBEE', edgecolor='#B71C1C')
)

axes[-1].set_xlabel('时间 (ns)', fontsize=10)
plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig(OUT, dpi=150, bbox_inches='tight', facecolor='#FAFAFA')
print(f"Saved: {OUT}")
