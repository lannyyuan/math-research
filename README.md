# math-research

对一个假设性的 **Mathematical Expression Layer(MEL)** 的独立研究:一种紧凑的、带类型的、可复合的语言,用于表达跨数学领域的结构与变换。

核心问题不是"一切数学能否塞进线性代数",而是:

> **为什么线性代数是如此强的表达层?它的设计方法论,在去掉线性性之后还剩什么可以迁移?**

## 当前状态(2026-12-14)

| 项 | 状态 |
|---|---|
| 研究报告 | **完成**(单一完整版 + 17 个分项附录) |
| 主要判定 | **Outcome C 为主**(类型化 IR / 规约语言),带一个小的 Outcome B 残余;未因新证据改变 |
| 新证据 | 2026-11/12 两家 AI 实验室的黎曼猜想族 Lean 证明:Alpöge–Claude 走既有路线;OpenAI 先构造一个跨家族共享的枢纽(人工 ITF)。见 [`analysis/rh-proofs-2026-12`](analysis/rh-proofs-2026-12/README.md) |
| P1(门控) | **完成**:人工枢纽在代码层被 3 个目标不同的结果族复用,RT16 强版本不成立。见 [`analysis/rh-proofs-2026-12/p1`](analysis/rh-proofs-2026-12/p1/README.md) |
| 关键证据缺口 | 压缩检验的**盲测判决实验尚未执行**;红队与被审对象同源;无形式化、无实现、无 LLM 实验 |
| 下一步 | **C1 盲测留出走廊**,待裁决 D1、D2(见 [`ROADMAP.md`](ROADMAP.md)) |
| MEL v0.1 | 仅为**待证伪的规约假设**,**不建议开始实现** |
| 工程位置 | Mac `/Users/lanny/work/math-research` 为唯一活跃目录;NUC 中央仓库为主同步端;GitHub 为外部副本;Windows 为只读参考。见 [`MIGRATION.md`](MIGRATION.md) |

一句话结论:LA 的强来自 FinVect 中一切"缺陷"(Tor/Ext、近似误差、信息损失、选择、假设)几乎为零;MEL 要做的是在缺陷不为零的地方把它们**显式声明并让它们沿复合传播**。其数学骨架几乎全是既有的范畴论 / MMT / 契约理论,可能的增量在于**规约纪律**,而非新数学。

## 交接(Research Context Handoff,2026-12-14)

* **到哪一步**:MEL 研究完成(Outcome C 为主);P1 完成(人工 ITF 在代码层被多目标复用);关键路径下一步是 C1,**未启动**。
* **等谁裁决**:Owner 裁决 `ROADMAP.md` 的 D1、D2 后才能启动 C1。另有待确认项:ASSETS D-8(C1 判据取 ≥4/6)、"ITF Synthesis"的映射(ASSETS §1)、D-10(Mac 上的重复克隆)、D-11(GitHub 默认分支)。
* **不要做**:未经确认启动 C1;实现 MEL;回到 Bridge Atlas;凭记忆重建 MISSING 资产(ASSETS §2.4);重新下载语料;修改预注册判据。
* **怎么恢复上下文**:按 [`ASSETS.md`](ASSETS.md) §0 读;工程位置与同步方式见 [`MIGRATION.md`](MIGRATION.md)。

## 从哪里开始读

| 你想… | 读 |
|---|---|
| **恢复完整研究上下文(Agent 启动从这里开始)** | [`ASSETS.md`](ASSETS.md) §0 的阅读顺序 |
| 15 分钟了解结论 | [`mel-research/MEL-complete-report.md`](mel-research/MEL-complete-report.md) 第一部分 |
| 看单一完整版(含全部附录) | [`mel-research/MEL-complete-report.md`](mel-research/MEL-complete-report.md) |
| 按主题查分项 | [`mel-research/README.md`](mel-research/README.md)(附录索引) |
| 看候选语法与五个示例 | [`mel-research/16-mel-v0.1-candidate.md`](mel-research/16-mel-v0.1-candidate.md) |
| 看最强的反对意见 | [`mel-research/17-red-team-review.md`](mel-research/17-red-team-review.md) |
| 知道接下来要做什么 | [`ROADMAP.md`](ROADMAP.md) |
| 查术语 | [`GLOSSARY.md`](GLOSSARY.md) |
| 换机 / 跨对话引用 | [`MIGRATION.md`](MIGRATION.md)、[`CLAUDE.md`](CLAUDE.md) |
| 参与/复核 | [`CONTRIBUTING.md`](CONTRIBUTING.md) |

## 仓库结构

```
.
├── README.md                    本文件
├── ROADMAP.md                   下一步与预注册实验协议
├── ASSETS.md                    研究资产索引、演化脉络、缺失资产、差异记录
├── MIGRATION.md                 项目位置、迁移步骤、跨对话引用块
├── CLAUDE.md                    给 AI 助手的项目上下文与已踩过的陷阱
├── GLOSSARY.md                  术语表(中英对照)
├── CONTRIBUTING.md              证据标签、写作与复核规范
├── requirements.txt             计算验证依赖
├── archive-non-math/            非数学分支的备份说明(bundle 文件不入库)
├── analysis/
│   ├── openai-math/             对 openai/math 的影响分析(2026-10,含探针脚本与输出)
│   └── rh-proofs-2026-12/       黎曼猜想族 AI 证明的证据入库(2026-12);p1/ 为 P1 实测
├── tools/
│   └── build_complete_report.py 重新生成单一完整版
├── templates/
│   ├── README.md
│   ├── corridor-template.md     新走廊文档模板
│   └── annotation-sheet.csv     盲标注表(压缩检验用)
└── mel-research/
    ├── README.md                附录索引
    ├── MEL-complete-report.md   单一完整版(由脚本生成,勿手改)
    ├── final-mel-research-report.md   总报告(单独版)
    ├── 01 … 17-*.md             分项研究
    └── experiments/
        ├── README.md
        ├── sanity_checks.py     重算报告中引用的具体例子
        └── sanity_checks.out.txt
```

## 复现计算验证

```bash
pip install -r requirements.txt
python3 mel-research/experiments/sanity_checks.py
```

(Mac 上的标准环境:`.venv`,Python 3.11,建法见 [`MIGRATION.md`](MIGRATION.md) §3。)

脚本重算报告中引用的具体例子(RP² 的 Tor 缺陷、随机游走的信息损失与聚合、矩阵规范作用、有限元条件数的基相关性、误差复合、观测量流),全部以断言形式给出。**它们是对具体有限实例的检查,不是证明。**

## 证据约定

全套文档使用统一标签,详见 [`CONTRIBUTING.md`](CONTRIBUTING.md):

* `[T]` 定理/标准事实 · `[S]` 结构对应 · `[A]` 类比 · `[H]` 本研究假设
* `(src)` 直接读取原始仓库/文件 · `(web)` 本次检索核实 · `(bg)` 凭背景知识、未复核

**请不要把 `(bg)` 与 `[H]` 当作已核实的结论。**

## 研究纪律(摘自原 prompt)

* 先找压缩,再谈覆盖;
* 向 LA 学设计,不学它的统治地位;
* 不为显得新颖而造词;不把一切都叫 morphism;不拿四个走廊推出普适性;
* 不拿 LLM 的"理解"当数学验证。

## 许可

**尚未选择许可证。** 在所有者决定之前,默认保留全部权利。
