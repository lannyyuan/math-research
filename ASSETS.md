# 研究资产索引(ASSETS)

> 用途:后续 Agent 以最小上下文恢复完整研究状态。**本文件只做索引与权威性映射,不复制内容**;结论以被引用的原文为准。
> 建立:2026-12-14。证据标签同 [`CONTRIBUTING.md`](CONTRIBUTING.md);知识标签:`OWNER_CONFIRMED` / `AGENT_PROPOSAL` / `HISTORICAL_FACT` / `UNKNOWN` / `PENDING_OWNER`。

## 0. 恢复上下文:按此顺序读

| 步 | 读什么 | 得到什么 | 约耗时 |
|---|---|---|---|
| 1 | [`README.md`](README.md) 当前状态表 | 项目是什么、到哪一步 | 2 分钟 |
| 2 | 本文件 §1–§3 | 演化脉络、资产在哪、哪些缺失 | 5 分钟 |
| 3 | [`ROADMAP.md`](ROADMAP.md) 关键路径 + 待裁决 | 下一步做什么、等谁裁决 | 5 分钟 |
| 4 | [`mel-research/final-mel-research-report.md`](mel-research/final-mel-research-report.md) §0 | MEL 主判定与核心发现 | 10 分钟 |
| 5 | [`analysis/rh-proofs-2026-12/p1/README.md`](analysis/rh-proofs-2026-12/p1/README.md) §0 | 最新实测结论及证据边界 | 5 分钟 |

需要细节时再按 §2 的路径深入;**不要**先读 `MEL-complete-report.md`(它是生成物,约 15 万字节)。Agent 另须遵守 [`CLAUDE.md`](CLAUDE.md) 的约束与环境陷阱。

## 1. 演化脉络

```
MIP / 7 元组 MI(早期,原文 MISSING)
  └─ 32 条 Bridge Atlas(早期,原文 MISSING;因"无压缩即无理论"暂停)
       └─ MEL 研究 01–17(2026-10-01):LA 方法论 → 缺陷账本 → Transformation 契约 → ITF → 复合 → 红队
            ├─ openai/math 影响分析(2026-10-07):RT16 被提出
            └─ 黎曼猜想族 AI 证明入库(2026-12-14)
                 ├─ P1 实测(2026-12-14,Windows 端):人工 ITF 在代码层被多目标复用 → RT16 强版本不成立
                 ├─ 同日 GitHub 端修订(`64c1471`):两关决策树、C1 判据收紧、契约增加 witness/scope
                 └─ 两端合并(`cddaec5`,2026-12-14)
                      └─ 下一步 C1(未启动,待 Owner 裁决 D1、D2)
```

| 阶段 | 核心问题 | 结局 | 证据 |
|---|---|---|---|
| MIP / MI | 能否用 7 元组 $MI(op,A,q,E,L,\widetilde{op},W)$ 描述跨领域接口 | **降级**:不是废弃,而是成为 MEL 契约的一个特例 | `06` §5;`GLOSSARY` |
| Bridge Atlas | 逐条编目领域之间的桥(32 条) | **暂停**:桥只是 Transformation 的复合路径,不独立编目;无压缩即无理论 | `06` §6;`ROADMAP` 明确不做;`final-mel-research-report` §6 |
| 早期"LA 当 IR" | 能否把一切塞进线性代数作为中间表示 | **失败**,原因之一是混淆了"表达层"与"汇点"两种角色 | `01` §5 附近 |
| MEL | LA 为什么强;其方法论去掉线性性后还剩什么 | **Outcome C 为主**:有用的产物是类型化 IR / 规约纪律,不是新数学 | `final-mel-research-report` §0 |
| ITF | 规范型之外的"中间类型化形式"枢纽 | 准入准则 ①–⑤;自然 ITF 为知识性枚举,未系统计数 | `07` §4 |
| ITF Synthesis / 人工 ITF | 按目标构造的新枢纽 | **候选概念**:算术张量几何在代码层满足 ②③,部分满足 ①⑤ | `07` §4.1;`p1` |

> "ITF Synthesis"一词来自 Owner 的 2026-12-14 指令;此处把它映射到 `07` §4.1"人工 ITF"与 P1,属 `AGENT_PROPOSAL`,`PENDING_OWNER` 确认。

## 2. 资产表

权威性:**CANONICAL** = 研究结论以此为准 · **DERIVED** = 由脚本从 CANONICAL 生成 · **COPY** = 与仓库某版本逐字节相同的副本 · **EXTERNAL** = 仓库外的数据源 · **MISSING** = 已检索、未找到,不得凭记忆重建。

### 2.1 仓库内(CANONICAL / DERIVED)

| ID | 资产 | 路径 | 首次提交 | 最近修改提交 | 权威性 |
|---|---|---|---|---|---|
| A10 | MEL 专题 01–17 | `mel-research/01-…md` – `17-…md` | `e55fbcf` 2026-10-01 | `07`:`bc5f9f3`;`16`:`64c1471`;`17`:`cddaec5`(均 2026-12-14) | CANONICAL |
| A11 | MEL 总报告 | `mel-research/final-mel-research-report.md` | `e55fbcf` | `e55fbcf` | CANONICAL |
| A12 | MEL 单一完整版 | `mel-research/MEL-complete-report.md` | `fb2d67e` 2026-10-01 | `cddaec5` | DERIVED(`tools/build_complete_report.py`) |
| A13 | 计算验证 | `mel-research/experiments/sanity_checks.py` 及输出 | `e55fbcf` | `e55fbcf` | CANONICAL |
| A14 | 项目文档 | `README` `ROADMAP` `GLOSSARY` `CONTRIBUTING` `templates/` `tools/` | `e3d0b9f` 2026-10-01 | 见各文件;`ROADMAP`:`cddaec5` | CANONICAL |
| A15 | 迁移说明、AI 助手约束 | `MIGRATION.md`、`CLAUDE.md` | `2da6aaf` 2026-12-14 | 2026-12-14 迁移提交 | CANONICAL(工程说明);已按 Owner 指令与迁移实测更新,见 §3 D-6、D-9 |
| A20 | openai/math 影响分析 | `analysis/openai-math/` | `e1738a2` 2026-10-07 | `e1738a2` | CANONICAL |
| A30 | 黎曼猜想族 AI 证明证据入库 | `analysis/rh-proofs-2026-12/README.md` | `3624f9f` 2026-12-14 | `bc5f9f3` | CANONICAL |
| A31 | P1 探针、原始数据、结论 | `analysis/rh-proofs-2026-12/p1/` | `bc5f9f3` 2026-12-14 | `bc5f9f3` | CANONICAL |
| A40 | 非数学分支说明与校验和 | `archive-non-math/` | `bcf48bd` 2026-11-22 | `bcf48bd` | CANONICAL(说明);bundle 本体见 §2.3 |

### 2.2 仓库外的副本与数据(COPY / EXTERNAL)

| ID | 资产 | 位置 | 对应仓库版本 | 权威性 |
|---|---|---|---|---|
| C01 | MEL 单一完整版(下载副本) | Windows `D:\Users\lanny\Downloads\MEL-complete-report.md`,152,385 B,2026-10-01 | = `fb2d67e` / `e3d0b9f` 版(git blob `dd954f9`);已被 `bc5f9f3` 的重新生成版取代 | COPY(旧版) |
| C02 | P1 结论 | Mac `~/Downloads/math-research-P1-results-20261214.md` | = `analysis/rh-proofs-2026-12/p1/README.md` @ `bc5f9f3`(SHA-256 `97fe8658…`) | COPY |
| C03 | ROADMAP | Mac `~/Downloads/math-research-ROADMAP-20261214.md` | = `ROADMAP.md` @ `bc5f9f3`(SHA-256 `d4c6fd8e…`) | COPY(旧版;已被 `cddaec5` 的合并版取代) |
| C04 | 证据入库 | Mac `~/Downloads/math-research-rh-proofs-2026-12.md` | = `analysis/rh-proofs-2026-12/README.md` @ `bc5f9f3`(SHA-256 `7e56cda6…`) | COPY |
| E01 | openai/math 语料(10 月基线) | <https://github.com/openai/math> @ `adc7f12`,稀疏检出 `lean/`,约 1.8 GB | — | EXTERNAL;本地无持久副本 |
| E02 | openai/math 语料(P1) | 同上 @ `0a7d702`,稀疏检出 `lean/OAI/` 等,2.5 GB,210,925 个 `.lean` 文件 | — | EXTERNAL;本地无持久副本 |

E01、E02 **不入 Git 历史**。恢复方式见 `analysis/openai-math/README.md` §6 与 `analysis/rh-proofs-2026-12/p1/README.md` §5;P1 的原始测量输出已入库,复现不是继续研究的前提。

### 2.3 主线以外的分支与历史(只保留,不并入主线)

| ID | 内容 | 持久副本 | 状态 |
|---|---|---|---|
| N01 | `claude/admiring-johnson-lf6etl`(GitHub 版,顶端 `2d01e91`,30 个提交) | GitHub;NUC 同名分支;NUC bundle | 保留 |
| N02 | `claude/gasoline-car-animation-63fz9q`(顶端 `6459183`,26 个提交) | GitHub;NUC 同名分支;NUC bundle | 保留 |
| N03 | Windows 本地 `claude/admiring-johnson-lf6etl`(顶端 `dd486a8`) | Windows 本地;NUC `archive/windows-local/claude-admiring-johnson-lf6etl`;NUC bundle | 与 GitHub 版分叉;15 个提交都不在 GitHub 上(11 个非数学提交 + 4 个与 MEL 早期提交同信息的平行提交);顶端文件树与 `2d01e91` 相同。见 §3 D-1、D-2 |
| N04 | 2026-11-22 生成的两个 bundle | 曾在已回收的云端容器 | **MISSING**;校验和仍在 `archive-non-math/SHA256SUMS`。2026-12-14 已在 NUC 重新生成 bundle,并按内容核对一致,见 `MIGRATION.md` §4 |
| N05 | `claude/trusting-hypatia-p7y44s`(数学;GitHub 端 agent 工作分支,顶端 `2da6aaf`) | GitHub;NUC 同名分支 | 内容已经由 `cddaec5` 并入 `main`;保留,不删 |

### 2.4 已检索、未找到(MISSING)

检索范围(2026-12-14):GitHub `lannyyuan/math-research` 全部引用(54 个提交、2,058 个路径);Windows `math-research` 本地 22 个提交;Windows `D:\Users\lanny` 文件名检索(中途因设备离线未完成);Mac Spotlight;NUC `/home/lanny`;Notion;Google Drive;claude.ai 历史对话;GitHub 账户下全部仓库(只有本仓库与数学相关)。

| ID | 资产 | 仓库内残留痕迹 |
|---|---|---|
| M01 | 早期 MIP(Mathematical Interface Primitive)研究原文 | `06` §5"旧 7 元组 MI 的归位";`GLOSSARY` "Interface / MI" |
| M02 | `02-domain-hub-bridge-taxonomy.md`(领域 / Hub / Bridge 分类) | `ROADMAP` "32 条 Bridge Atlas";`17` RT8 "项目早期结论 2.1";`06` §6 |
| M03 | 208 项数学操作对应关系及 "Multi-Hub Required" 结论 | **无** |
| M04 | `final-synthesis.md` | 无 |
| M05 | `final-scope-recommendation.md` | 无 |
| M06 | `调研报告-LA解释性接口审计.md` | `01`"项目早期把 LA 当 IR 失败" 可能相关,未证实 |
| M07 | 驱动 MEL 研究的原始 prompt(各文档引用为 "prompt §3–§25") | MEL 各文档的 "prompt §N" 引用 |

**处理规则**:以上资产不得凭记忆或推测重建。若 Owner 在其他位置(其他电脑、其他 AI 工具的会话、云盘)找到原文,作为 HISTORICAL 资产放入 `archive-research/`,原样入库并记录来源与 SHA-256,不修改其中结论。

## 3. 冲突与差异(只记录,不裁决)

| # | 差异 | 现状 |
|---|---|---|
| D-1 | Windows 本地有一条与 GitHub 平行的历史:MEL 根提交 `6266321` / `e2a79ad` / `0783840` / `434bf6c`,与 GitHub 的 `e55fbcf` / `fb2d67e` / `e3d0b9f` / `e1738a2` 提交信息相同、SHA 不同 | **已核实:逐对文件树 SHA 相同**(`4825f47`、`6cc6849`、`ec36c74`、`e601525`),只是提交元数据不同;研究内容无分歧。两条线都保留 |
| D-2 | `claude/admiring-johnson-lf6etl`:本地 `dd486a8` 与 GitHub `2d01e91` 分叉 | 两者都保留:本地版以 `archive/windows-local/…` 推到 NUC,不覆盖 GitHub 版。**实测两者顶端文件树相同**(`3a8d25b`),只是历史不同 |
| D-3 | Schanuel 族模块数:P1 测得 5,984,报道为 5,993 | 未追究,见 `p1` §1 |
| D-4 | "306 个声明被 abc 复用":P1 只能确认 714 个"被定义" | UNKNOWN,见 `p1` §2 P1-d |
| D-5 | `main` 同日在两端分叉(共同祖先 `bcf48bd`):GitHub `64c1471`、`2da6aaf` vs Windows `3624f9f`、`bc5f9f3` | 两父合并 `cddaec5`,不强推、不改写历史;冲突逐段拼接,双方判据与论据全部保留;合并结果的文件树在两端独立复算一致(`e5b24b6`) |
| D-6 | `MIGRATION.md`(`2da6aaf`)写 Mac 路径 `~/Work/MEL-Research`、GitHub 为权威;Owner 2026-12-14 指令为 `/Users/lanny/work/math-research`、NUC 为主同步端、GitHub 为外部副本 | 以 Owner 指令为准(`OWNER_CONFIRMED`);`MIGRATION.md` 已在迁移验收后按实测改写 |
| D-7 | RT16 判决:`64c1471`"未决"(10 月数据)vs `bc5f9f3`"强版本不成立"(P1 实测) | 不互相覆盖:`17` RT16 合并为一节,按时间保留判决历史;P1 只覆盖代码层,证明思路层仍未测 |
| D-8 | C1 判据:`3624f9f` 记"C1 判据不变"(指旧的非 LA ≥3/6);同日 `64c1471` 改为 ≥4/6 且非 LA 子集单独达标 | 合并采用 `64c1471` 的较严判据,`3624f9f` 只作增补(`AGENT_PROPOSAL`)。C1 尚未冻结,Owner 可在启动前裁决(`PENDING_OWNER`) |
| D-9 | `CLAUDE.md`(`2da6aaf`):"先读"顺序与本文件 §0 不同;"持久内容以 GitHub 为准";遇 Windows `D:\...` 路径先确认是否发错对话。三点都早于 Owner 的迁移指令 | "先读"改为指向本文件 §0(单一阅读顺序);其余两点已在迁移提交中更新:持久内容以 NUC 为准,Windows 本项目目录列为例外 |
| D-10 | Mac `/Users/lanny/work/MEL-Research`:2026-12-14 14:07(UTC+8)由另一个会话按 `2da6aaf` 版 `MIGRATION.md` 从 GitHub 克隆,14:09 添加 remote `nuc`(`nuc-via-gz`)并 fetch。与本次迁移并发发生 | 无本地修改、无独有提交;未删除、未修改。建议 Owner 确认后删除,并停止该会话的迁移操作(`PENDING_OWNER`) |
| D-11 | GitHub 仓库的默认分支是 `claude/trusting-hypatia-p7y44s`,不是 `main` | 未改动(仓库设置属 Owner 权限)。建议改为 `main`(`PENDING_OWNER`) |
| D-12 | `sanity_checks.py` 在 Mac(arm64)上的输出与入库的 `sanity_checks.out.txt` 有 1 行不同:Galerkin 正交性残差 `1.3e-15` vs `1.2e-15` | 全部检查通过;平台浮点舍入差异,不是结果变化。不改入库输出 |

## 4. 工程位置

工程位置与同步拓扑以 [`MIGRATION.md`](MIGRATION.md) §1 为准(迁移验收后按实测更新),本文件不重复。
