import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager

# CJK font support
zh_fonts = ['Microsoft YaHei', 'SimHei', 'SimSun', 'WenQuanYi Micro Hei']
for zf in zh_fonts:
    if zf in [f.name for f in font_manager.fontManager.ttflist]:
        plt.rcParams['font.sans-serif'] = [zf, 'DejaVu Sans']
        plt.rcParams['axes.unicode_minus'] = False
        break

OUT = os.path.join(os.path.dirname(__file__), "../figures/fig2_epoch_gated_convergence.png")

t = np.arange(0, 22, 0.01)

def clk(period, offset=0):
    return ((t - offset) % period < period / 2).astype(float)

clk_a    = clk(4.0, offset=0)
clk_b    = clk(3.0, offset=0.3)
clk_ref  = clk(1.5, offset=0)
signal_in = np.where(t >= 5.7, 1.0, 0.0)
primary_interim = np.where(t >= 6.3, 1.0, 0.0)
checker_interim = np.where(t >= 7.5, 1.0, 0.0)
epoch_pulse = np.where((t >= 15.0) & (t < 15.15), 1.0, 0.0)
primary_out = np.where(t >= 15.15, 1.0, 0.0)
checker_out = np.where(t >= 15.15, 1.0, 0.0)

signals = [
    (clk_a,           'clk_a\n(源域)',                '#1565C0'),
    (clk_b,           'clk_b\n(目标域)',              '#E65100'),
    (clk_ref,         'clk_dcls_ref\n(专用参考时钟)', '#37474F'),
    (signal_in,       'signal_in',                   '#2E7D32'),
    (primary_interim, 'Primary\n2-stage interim',     '#6A1B9A'),
    (checker_interim, 'Checker\n2-stage interim',     '#C62828'),
    (epoch_pulse,     'epoch_pulse\n(t=15ns)',        '#F57F17'),
    (primary_out,     'Primary\nOutput Reg (输出)',   '#00695C'),
    (checker_out,     'Checker\nOutput Reg (输出)',   '#1565C0'),
]

fig, axes = plt.subplots(len(signals), 1, figsize=(14, 11), sharex=True)
fig.patch.set_facecolor('#FAFAFA')
fig.suptitle(
    'Figure 2：B1 纪元门控确定性 CDC 同步器——双实例输出收敛\n'
    '(Epoch-Gated Output: Both Instances Capture at Identical Epoch Boundary)',
    fontsize=11, fontweight='bold', y=0.98
)

for ax, (sig, label, color) in zip(axes, signals):
    ax.step(t, sig, where='post', color=color, linewidth=1.8)
    ax.set_ylim(-0.3, 1.5)
    ax.set_yticks([0, 1])
    ax.set_yticklabels(['0', '1'], fontsize=7)
    ax.set_ylabel(label, fontsize=7.5, rotation=0,
                  ha='right', va='center', labelpad=90)
    ax.grid(True, alpha=0.25, linestyle='--')
    for spine in ['top', 'right']:
        ax.spines[spine].set_visible(False)

for ax in axes[4:6]:
    ax.axvspan(5.7, 7.5, alpha=0.10, color='red')

for ax in axes:
    ax.axvline(x=15.0, color='#F57F17', linestyle='--', linewidth=1.2, alpha=0.7)

axes[4].annotate('Primary 解析：t=6.3ns', xy=(6.3, 0.5), fontsize=7,
                 color='#6A1B9A', xytext=(8, 1.2),
                 arrowprops=dict(arrowstyle='->', color='#6A1B9A', lw=0.8))
axes[5].annotate('Checker 解析：t=7.5ns\n(差 1.2ns，不影响结果)', xy=(7.5, 0.5),
                 fontsize=7, color='#C62828', xytext=(9, 1.2),
                 arrowprops=dict(arrowstyle='->', color='#C62828', lw=0.8))
axes[7].annotate(
    '[OK] 两实例同时在 epoch 边沿输出\n  DCLS 一致性保证！',
    xy=(15.5, 0.5), fontsize=9, color='#1B5E20', fontweight='bold',
    bbox=dict(boxstyle='round,pad=0.3', facecolor='#E8F5E9', edgecolor='#1B5E20')
)

axes[-1].set_xlabel('时间 (ns)', fontsize=10)
plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig(OUT, dpi=150, bbox_inches='tight', facecolor='#FAFAFA')
print(f"Saved: {OUT}")
