# patent-workflow

芯片/硬件专利挖掘与技术交底书（专利交底书）生成工作流。

## 适用场景

- 芯片/硬件工程师想从已有技术工作中提炼专利创新点
- 需要生成符合公司模板的中文技术交底书（可直接提交给专利代理人）
- 支持功能安全（ISO 26262）、总线、时序、电路设计等硬件领域

## 工作流概览

```
阶段一：专利挖掘     → 访谈探索 → 提炼创新点 → 2-3 方案推荐
阶段二：方案深化     → 确定权利要求特征 → 新颖性分析 → 草稿格式
阶段三：图表生成     → matplotlib 波形图 + Mermaid 框图/电路图
阶段四：交底书生成   → 读取模板 → 并行填写 → 插图 → 收尾核查
```

## 目录结构

```
patent-workflow/
├── SKILL.md               # 工作流主文档（Claude Code skill）
├── README.md              # 本文件
└── example/               # DCLS CDC 同步器专利示例
    ├── figures/           # 生成的专利附图（PNG）
    │   ├── fig1_traditional_divergence.png
    │   ├── fig2_epoch_gated_convergence.png
    │   └── fig3_architecture.png
    ├── scripts/           # 附图生成脚本（Python）
    │   ├── gen_fig1.py
    │   ├── gen_fig2.py
    │   ├── gen_fig3.py
    │   └── gen_disclosure.py
    └── patent_disclosure.docx   # 完整专利交底书示例（Word）
```

## 快速使用

### 1. 安装依赖

```bash
# lark-cli（飞书文档操作）
npm install -g @larksuite/cli
lark-cli auth login

# Python 图表生成
pip install matplotlib numpy python-docx
```

### 2. 生成示例附图

```bash
cd example/scripts
python gen_fig1.py   # 传统 CDC 时序分歧图
python gen_fig2.py   # 纪元门控收敛图
python gen_fig3.py   # 系统架构图
```

### 3. 在 Claude Code 中使用 Skill

将 `SKILL.md` 放入 `~/.claude/skills/patent-workflow/` 目录，
然后在 Claude Code 中输入"挖掘专利"或"写专利交底书"即可触发。

## 示例专利

本示例基于以下发明：

**发明名称：** 用于多时钟域模块双核锁步的可编程纪元门控确定性时钟域穿越同步系统

**技术领域：** 芯片功能安全（ISO 26262 ASIL D）

**发明点：** 传统 DCLS 改造多时钟域模块时必须重划时钟域，代价极高。
本发明通过引入共享纪元脉冲（epoch_pulse）统一触发两实例 CDC 同步器的输出更新，
消除亚稳态解析时间差异对 DCLS 一致性的影响，且无需修改模块内部时钟域划分。

## 许可证

MIT
