---
name: patent-workflow
description: |
  Use when a chip/hardware engineer wants to mine patent ideas from existing technical work,
  or needs to write a formal Chinese patent disclosure document (技术交底书).
  Triggers: "挖掘专利", "写专利", "专利交底书", "技术交底书", "专利挖掘",
  "patent idea", "patent disclosure", or any request combining chip/hardware design with IP filing.
metadata:
  version: "1.0.0"
  released: "2026-05-20"
  domain: "chip functional safety, hardware IP, patent"
---

# 芯片专利挖掘与交底书工作流

## 概述

从"我有一个工程问题"到"可以提交给代理人的技术交底书"的完整四阶段工作流。
适用于硬件/芯片领域，重点支持功能安全（ISO 26262）、总线、时序、电路设计类专利。

---

## 阶段一：专利挖掘（技术探索）

**使用 `superpowers:brainstorming` 技能驱动**，按以下顺序逐一提问：

### 步骤 1.1 — 确定技术领域

先列出用户已有的技术资产，例如：
- AI 自动化工具（FMEA 生成、HSM 推荐、FMEDA）
- 硬件模块（Bus、CRG、FUSA 设计）
- 流程方法（Bug 知识蒸馏、多 Agent 协同）

提问方向（单选，一次一问）：
1. 想挖哪个方向？（方法类 / 装置类 / 系统类）
2. 核心痛点是什么？（不能用现有技术解决的问题）
3. 你们遇到的具体工程场景是什么？

### 步骤 1.2 — 提炼创新点

收到工程问题描述后，引导用户区分：
- **现有技术的缺陷**（必须说清楚，这是背景技术）
- **你的解法的独特性**（这是发明点）
- **解法带来的效果**（这是有益效果）

### 步骤 1.3 — 提出 2-3 个方案并推荐

```
方案 A：[一句话说明思路] — 优：XX；劣：XX
方案 B：[一句话说明思路] — 优：XX；劣：XX
方案 C：[一句话说明思路] — 优：XX；劣：XX（推荐）

推荐 C，理由：[专利保护范围最宽/技术最成熟/独立权利要求最干净]
```

---

## 阶段二：方案深化与权利要求草拟

### 步骤 2.1 — 深挖选定方案

针对选定方案，逐步确认：
- **独立权利要求 1（装置/系统）**：包含哪些必要技术特征？
- **独立权利要求 2（方法）**：几个步骤？每步的输入/输出是什么？
- **从属权利要求方向**：可编程参数、防护机制、应用场景扩展

### 步骤 2.2 — 新颖性分析

对比现有技术，填写区别表：

| 现有技术 | 本发明区别点 |
|----------|-------------|
| 标准方案 A | ... |
| 方案 B | ... |

### 步骤 2.3 — 权利要求草稿格式

独立权利要求用"一种…，包括：(a)…；(b)…；其中…"结构。
从属权利要求用"根据权利要求 X 所述的…，其中…"结构。

---

## 阶段三：图表生成

专利交底书需要三类图，根据类型选择工具：

### 时序图 / 波形图

**工具：Python + matplotlib**（最精确，适合数字波形）

```python
# output/patent-xxx/scripts/gen_figN.py
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os

OUT = os.path.join(os.path.dirname(__file__), "../figures/figN.png")
t = np.arange(0, 20, 0.01)

# 定义各信号（示例）
clk_a = ((t % 4.0) < 2.0).astype(float)
signal = (t >= 5.7).astype(float)

fig, axes = plt.subplots(2, 1, figsize=(14, 4), sharex=True)
for ax, (sig, label) in zip(axes, [(clk_a, 'clk_a'), (signal, 'signal_in')]):
    ax.step(t, sig, where='post', linewidth=1.8)
    ax.set_ylabel(label, rotation=0, ha='right')
    ax.set_ylim(-0.3, 1.5)

axes[-1].set_xlabel('时间 (ns)')
plt.tight_layout()
plt.savefig(OUT, dpi=150, bbox_inches='tight')
print(f"Saved: {OUT}")
```

输出后用 `lark-cli docs +media-insert` 嵌入飞书文档。

### 架构图 / Block Diagram

**工具：Mermaid + 飞书画板**

关键原则：
- 用 `[方形节点]` 不用 `(圆形节点)` — 更像工程框图
- 用 `subgraph` 划分功能层次
- 所有箭头标注信号名（如 `-->|"epoch_pulse"|`）
- 用 `style` 给不同功能块上不同颜色

```mermaid
flowchart TB
    subgraph MODULE ["模块名"]
        A["子块 A\n端口：D/Q/CLK"]
        B["子块 B\n端口：EN/Q"]
        A -->|"信号名"| B
    end
    style MODULE fill:#E8F5E9,stroke:#2E7D32,stroke-width:2px
```

上传到飞书画板：
```bash
# 先 cd 到 .mmd 文件所在目录（lark-cli 要求相对路径）
cd /path/to/mmd/files
lark-cli whiteboard +update \
  --whiteboard-token "<TOKEN>" \
  --source "@./diagram.mmd" \
  --input_format mermaid \
  --idempotent-token "patent-wb-$(date +%s)" \
  --overwrite --yes --as user
```

> **注意：** lark-cli 在 Windows 上可能需要完整路径（通过 `npx lark-cli` 或 npm 全局安装路径调用）。

### 电路图

同上，使用 Mermaid `flowchart LR`，重点展示：
- 三类端口：数据输入、时钟输入、控制输入
- 各 FF/寄存器的 D/CLK/Q/EN 端口
- 用两个 `subgraph` 分隔原有部分和新增部分

---

## 阶段四：飞书交底书生成

### 步骤 4.1 — 读取公司模板

```bash
lark-cli docs +fetch --api-version v2 \
  --doc "<公司模板URL或doc_id>" --doc-format markdown
```

解析模板结构，确认必填章节：背景技术、2.1~2.4、3. 关键点、4. 发散思维、5. 缩略语、6. 标准文档。

### 步骤 4.2 — 创建文档骨架

一次性创建带所有章节标题和占位表格的骨架：

```bash
lark-cli docs +create --api-version v2 \
  --title "技术交底书——<发明名称>" \
  --content '<h1>技术交底书</h1><table>...</table><h1>1. 背景技术</h1>...'
```

返回 `document_id`，后续所有操作都用这个 ID。

### 步骤 4.3 — 并行填写各章节

用 `block_insert_after` 逐章追加内容，可并行 Agent 加速：
- Agent A：背景技术 + 2.1 系统架构
- Agent B：2.3 技术问题表 + 2.4 实施例
- Agent C：3. 关键点表 + 4. 发散思维 + 5. 缩略语 + 6. 标准文档

```bash
lark-cli docs +update --api-version v2 --doc "<DOC_ID>" \
  --command block_insert_after --block-id "<HEADING_BLOCK_ID>" \
  --content '<p>正文内容...</p>' --as user
```

### 步骤 4.4 — 插入图表

**① 创建空白画板并记录 token：**
```bash
lark-cli docs +update --api-version v2 --doc "<DOC_ID>" \
  --command block_insert_after --block-id "<ANCHOR_BLOCK_ID>" \
  --content '<whiteboard type="blank"></whiteboard>'
# 返回 data.new_blocks[0].block_token
```

**② 向画板写入 Mermaid 图：**
```bash
cd /path/to/mmd/files
lark-cli whiteboard +update --whiteboard-token "<TOKEN>" \
  --source "@./diagram.mmd" --input_format mermaid \
  --idempotent-token "<唯一串>" --overwrite --yes --as user
```

**③ 插入 PNG 波形图（需先 cd 到图片目录）：**
```bash
cd /path/to/figures
lark-cli docs +media-insert \
  --doc "<DOC_ID>" \
  --file "figN.png" \
  --align center --as user
```

**④ 给每张图加标题段落：**
```bash
lark-cli docs +update --api-version v2 --doc "<DOC_ID>" \
  --command block_insert_after --block-id "<图前面的块ID>" \
  --content '<p align="center"><b>图N  图表标题</b></p>'
```

### 步骤 4.5 — 设置文档标题

```bash
lark-cli docs +update --doc "<DOC_ID>" \
  --new-title "技术交底书——<发明名称>" \
  --mode append --markdown " " --as user
```

---

## 收尾检查（必做）

每次完成后扫描空画板和重复图片：

```bash
lark-cli docs +fetch --api-version v2 --doc "<DOC_ID>" \
  --detail with-ids --jq ".data.document.content" | python3 -c "
import sys, re
raw = sys.stdin.read()
wbs = re.findall(r'<whiteboard[^>]*>', raw)
imgs = re.findall(r'<img[^/]*/>', raw)
print('WB count:', len(wbs))
for w in wbs:
    typ = re.search(r'type=\"([^\"]+)\"', w)
    tok = re.search(r'token=\"([^\"]+)\"', w)
    print('  type:', typ.group(1) if typ else 'EMPTY ← 需删除',
          '| token:', tok.group(1)[:16] if tok else '?')
print('IMG count:', len(imgs))
img_names = re.findall(r'name=\"([^\"]+)\"', raw)
from collections import Counter
for name, cnt in Counter(img_names).items():
    print(f'  {name}: {cnt}x' + (' ← 重复' if cnt > 1 else ''))
"
```

**清理项目清单：**
- [ ] 删除所有 `type=EMPTY` 的空画板（`block_delete`）
- [ ] 删除重复图片（保留一张，删多余的）
- [ ] 删除"待填写"和空段落占位块
- [ ] 确认每张图前面有标题段落
- [ ] 确认文档标题不是 "Untitled"

---

## 内容风格指引（去掉 AI 味）

### 避免的写法
- "本发明提出一种…本发明…本发明…"（重复"本发明"）
- "该方案具有显著的有益效果"（空话）
- "现有技术均未能…"（套话）

### 推荐的写法
- **背景技术**：像工程师给同行讲问题，直接说"麻烦在哪"
- **发明内容**：先说思路（"方案的核心是…"），再展开细节
- **改进点**：每条改进直接说清楚"改了什么""带来什么变化"
- 把"本发明"改成"方案"/"这个设计"/"我们的实现"

---

## 常见错误与解决

| 问题 | 原因 | 解决 |
|------|------|------|
| 画板是空的 | 创建时没有写入内容 | 用 `whiteboard +update` 补写；无用空画板直接 `block_delete` |
| 图片重复 | 多次 `media-insert` | 扫描 name 重复的 img block，`block_delete` 删多余的 |
| 图标题没有 | 忘记加 | `block_insert_after` 在图前面加 `<p align="center"><b>图N...</b></p>` |
| 文档标题是 Untitled | 没设置 | `docs +update --new-title "..."` 配合 `--mode append --markdown " "` |
| Mermaid 圆角节点不像框图 | 用了 `()` 节点 | 改用 `[]` 方形节点，subgraph 分区，箭头标注信号名 |
| PlantUML timing diagram 报错 | 飞书不支持 `clock`/`binary` 语法 | 改用 Mermaid `sequenceDiagram` 或直接插 PNG 波形图 |
| `npx whiteboard-cli` 不可用 | 环境没有 npx/npm | 用 `lark-cli whiteboard +update --input_format mermaid` 直接上传，无需 whiteboard-cli |
| `str_replace` 失败 | 段落有 `<b>` 标签导致文本匹配失败 | 用 `--scope keyword` 定位 block_id，改用 `block_replace` |
| `lark-cli` 找不到 | PATH 未配置 | 通过 `npm install -g @larksuite/cli` 安装，或使用 `npx lark-cli` |
| `docs +media-insert` 报 Usage | 未 cd 到图片目录 | 先 `cd` 到图片所在目录，再用相对路径 `--file figN.png` |

---

## 环境配置

```bash
# 安装 lark-cli
npm install -g @larksuite/cli

# 登录飞书账号
lark-cli auth login

# 安装 Python 依赖（图表生成）
pip install matplotlib numpy python-docx
```

lark-cli 配置参考：[飞书开放平台文档](https://open.feishu.cn/document/home/develop-a-bot-within-2-minutes/create-an-app)
