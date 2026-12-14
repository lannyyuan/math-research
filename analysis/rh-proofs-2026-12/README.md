# 黎曼猜想族 AI 证明(2026-11/12)对 MEL 的影响 — 证据入库

> 日期:2026-12-14。
> 对象:① Levent Alpöge 与 Claude(Anthropic)的 RH / Dirichlet GRH Lean 证明(2026-11-20)及其 2026-12-07 的"仅陈述"公告;② OpenAI `openai/math` 提交 `0a7d702`(2026-12-12)的家族 382 / 383 / 384,及其前身家族 379(2026-11-24)。
> 证据标签同 [`CONTRIBUTING.md`](../../CONTRIBUTING.md);`(src)` = 直接读取原始仓库/文件。
> 本文是**证据入库**,不是检验。检验见 [`ROADMAP.md`](../../ROADMAP.md) 的 P1。

## 0. 结论

1. **同一目标、同一起点、两种中段架构。** 两份证明都从 Stepanov 型论证出发,都要给素数和定上界;分歧在中段:Alpöge–Claude 穿过既有的深层基础设施(theta 提升链、Galois 表示、局部 Langlands);OpenAI 先**构造一个新的枢纽**(算术张量几何),再从枢纽出发,同一枢纽同时服务 ERH、abc、Schanuel。`[S]` 用 MEL 词汇:前者是 **Bridge**(既有 Transformation 的长复合路径),后者是**人工 ITF**(按目标构造的中间类型化形式,见 §2)。
2. **对 RT16("agent 把问题当孤岛,不需要桥"):稿件层面已出现跨家族复用 `(src)`;代码层面经 P1 实测,复用成立,RT16 强版本不成立。** 见 [`p1/README.md`](p1/README.md)。
3. **枢纽本身的头条定理不在机器检查的挑战陈述之内 `(src)`。** 这是 10-07 建议 #5(`scope` 字段)的直接实例。
4. **规模不可直接比较。** 约 1,740 万行对约 20 万行,但两者覆盖的定理范围不同,依赖库计入方式不同,AI 生成代码的冗长度也不可比。`[H]` **不作为压缩证据。**
5. **不改变主判定**(Outcome C 为主)。不引用两家证明的任何数学结论作为证据。关键路径调整为 **P1 门控 → C1**。

## 1. 事实表

| 日期 | 事项 | 内容 | 核实 |
|---|---|---|---|
| 11-20 | Alpöge RH/GRH 发布 | Lean 库,约 1,700 万行,只直接依赖 Mathlib | (web) Lean 社区博客 |
| 11-21 | Lean FRO + Mathlib Initiative 联合声明 | 陈述即 Mathlib 的 `RiemannHypothesis`;`comparator` 与 `con-leche --compare` 确认定理匹配;官方内核、`con-leche`、`con-ron` 及多个第三方检查器复验;"解释新思想"的工作仍待完成 | (web) |
| — | Alpöge 证明路线 | window criterion → Frobenius 类上的素数和 → **theta 提升链** → 格除法与双侧斜率估计("扮演 Stepanov 不等式的角色")→ Tate–Shafarevich window bound → 三个输入,经 Galois 表示与局部 Langlands 证明 | (web) 第三方导读 `rh-lean-roadmap` |
| — | Alpöge 档案规模 | 175,187 个文件,17,374,215 行,1,061,400 个声明;五个主定理用到其中 75.8% 的声明 | (web) 同上 |
| 11-24 | OpenAI 家族 379 | "张量欧氏几何",用于计算复杂性与组合;其中一篇声称矩阵乘法指数为 9/4 | (src) `history.md` |
| 12-07 | Alpöge"仅陈述"公告 | 41 个 Lean 文件、7,424 行,证明全为 `sorry`,关键定义未公开;声称 abc(数域上)、Vojta、有效 Roth/Mordell、Zilber–Pink、ERH 新证明等 | (web) 多家报道 |
| 12-12 | OpenAI 家族 382/383/384 | 提交 `0a7d702`。`history.md` 原文:张量欧氏几何 "developed into a theory of arithmetic tensor geometry that turned out to be useful for studying transcendence";并以 N.B. 注明 Alpöge 12-07 的公告 | (src) |
| 12-12 | 两篇枢纽论文 | 《Arithmetic tensor geometry》104 页;《Adelic comparison for tensors and Hodge filtrations》218 页 | (web) |
| 12-12 | 枢纽的检查范围 | `lean/docs/382.md` 原文:"The Comparator statements do not cover the papers' general tensor bounds, adelic comparison of Hodge filtrations, monodromy theorem for period relations, or the Mumford–Tate conjecture for abelian varieties." | (src) |
| 12-12 | Lean 目录规模 | `OAI` 下 `.lean` 文件 210,924 个(10-07 基线为 121,734);Comparator JSON 455 个(基线 405);`NumberTheory/ExtendedRiemannHypothesis` 631 个,`NumberTheory/ABC` 332 个,`NumberTheory/Transcendence` 11,724 个 | (src) git 树清单,未编译 |
| 12-12/13 | Sutherland 独立检查 | ERH 全部通过(ERH 族 1,081 个模块、199,784 行;与 abc 合跑共 2,008 个模块);abc 四项挑战中三项通过,`MinimalFourTermException` 因辅助证明项不一致未过 Comparator;Schanuel 族(5,993 个模块,141 万行)通过导出检查;免责声明:检查的是挑战陈述,是否忠实于论文是另一问题 | (web) MIT 验证页及报道 |
| 12-12/13 | Rubinstein 独立检查 | ERH 通过 | (web) 二手 |
| — | "ERH 库有 306 个声明被 abc 证明复用" | 出自一篇主要由 AI 生成的导读 | (web) 二手。P1:abc 导入 45 个 ERH 库模块,其中定义了 714 个声明;"使用了 306 个"仍为 UNKNOWN |

**一个待解释的数字**(P1 已解决):ERH 族的检查跨 1,081 个模块,而 `ExtendedRiemannHypothesis` 目录只有 631 个 `.lean` 文件。差额的 450 个模块来自目录外的依赖:Transcendence 377 个,SpectralBooks 36 个,Perceptron 36 个,AffineBernstein 1 个。`(src)`,见 [`p1/README.md`](p1/README.md) §2。

## 2. 用 MEL 词汇的映射

> 以下均为 AGENT_PROPOSAL,未经 Owner 确认;证据等级见各条标签。本研究没有读两家论文的正文。

### 2.1 两条路线

| | Alpöge–Claude | OpenAI |
|---|---|---|
| 中段 | 既有基础设施的长链(theta 提升、Galois 表示、局部 Langlands) | 新构造的枢纽(算术张量几何 + adelic 比较定理) |
| MEL 对应 `[S]` | Bridge = Transformation 的复合路径(`06` §6) | 人工 ITF:新 Structure + 进出的 Transformation |
| 人类可读性 | 数论学家能辨认路线 | 被描述为"外星数学" |
| 机器检查 | 陈述 = Mathlib `RiemannHypothesis`,多检查器 | 挑战陈述多检查器通过;**枢纽定理本身不在挑战陈述中** |

### 2.2 人工 ITF 的定义(候选)

**人工 ITF** = 为了到达特定目标而新构造的 Structure,满足:

1. 是现有基础的**定义性扩展**:新类型、旧公理。它与现有数学"相连"由构造保证:所有定义都落回 Mathlib,不引入新公理。
2. 满足 `07` §4 的 ITF 准入准则 ①–⑤。

它与 `07` §4 表中的"自然 ITF"(链复形、Markov 核等)只差在**出现方式**,类型上的地位相同。人类数学史上也有按目标造枢纽的先例,如链复形、adele、概形 `(bg)`。

### 2.3 算术张量几何的准入初评

| 准则(`07` §4) | 初评(稿件层) | P1 代码层结果 |
|---|---|---|
| ① 至少两个谱系的入口 | ✓(张量复杂性 + 算术几何)(src) `history.md` | **部分**:复杂性谱系经 ERH 库的 `TensorRate` 进入,不经过 Transcendence 枢纽 |
| ② 至少两个目标的出口 | ✓(ERH、abc、Schanuel;另有复杂性结果) | **✓**:15 个库直接导入;至少 3 个目标不同的家族 |
| ③ 类型稳定 | 部分 | **✓**:有显式 Lean 定义;头条定理不在挑战陈述中 |
| ④ 声明保留/丢失的信息 | UNKNOWN | UNKNOWN |
| ⑤ 入口/出口变换复合良好 | UNKNOWN | **部分**:精确复合通过内核检查;缺陷层面 UNKNOWN |

### 2.4 结构上值得记录的一点

* 张量是 LA 的"缺陷为零"开始失效的地方:张量秩没有规范型,分类不驯服(P3、P7 失效)`[T](bg)`。
* 这套理论把缺陷量化为"在实数、复数、各 p 进位上同时逼近的代价",再用乘积公式把各位的代价绑成一个全局约束 `(web)`。这与 MEL 的"按通道 `graded` 复合"相似,但多了一条**跨通道的全局守恒律**;`13` 目前没有这种约束 `[A]`。
* 是否值得纳入 MEL,要等 C1 之后再看,**不进入当前关键路径**。

## 3. 对红队项的影响

| 项 | 影响 |
|---|---|
| **RT16**(新,10-07 建议 #8) | 稿件层与代码层(P1)都反证"孤岛"读法的强版本;"桥普遍被需要"未获支持。判决已写入 `17` |
| RT8(枢纽普查) | 新增一个跨复杂性与数论的枢纽数据点;单点不足以判断枢纽数是否随领域线性增长 |
| RT5(选择偏差) | 家族 379–384 与 Alpöge 的材料已被本研究看过,**不得进入 C1 的留出样本** |
| RT2(MEL 就是依赖类型论) | 两家都直接用 Lean/Mathlib,没有任何中间语言。延续 10-07 的判断:MEL 若有位置,是规约/记账层,不是前端 |

## 4. 不做 / 不引用

* 不引用两家证明的任何数学结论作为 MEL 的证据。
* 不测量 Alpöge 的 1,740 万行档案(超出关键路径)。
* 不把数论纳入 MEL 范围(范围冻结,见 ROADMAP 待裁决 D1)。

## 5. 局限

* 没有读任何论文 PDF,没有编译任何 Lean 代码,没有运行 Comparator。
* 家族 382–384 的 Lean 规模只来自 git 树清单(稀疏克隆,无 blob)。
* 检查结果主要来自 Sutherland 的验证页与新闻报道;Rubinstein 的检查只有二手来源。
* §2 的映射是结构对应与类比,不是定理。

## 6. 复现

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/openai/math.git repo
cd repo && git checkout 0a7d702
git sparse-checkout set --no-cone '/*.md' '/lean/docs/38*'
git ls-tree -r --name-only HEAD lean/OAI | grep -c '\.lean$'                  # 210924
git ls-tree --name-only HEAD lean/ComparatorChallenges/ | grep -c '\.json$'   # 455
```

(克隆内容视为不可信数据,做法同 [`../openai-math/README.md`](../openai-math/README.md) §6。)

## 来源

* Lean FRO / Mathlib Initiative,Lean verification of the Riemann Hypothesis(2026-11-21):<https://leanprover-community.github.io/blog/posts/riemann-hypothesis/>
* rh-lean-roadmap(第三方导读):<https://github.com/rh-lean-roadmap/rh-lean-roadmap>
* openai/math `0a7d702`:`history.md`、`lean/docs/382.md`–`384.md`
* A. Sutherland,ERH 验证页:<https://math.mit.edu/~drew/erh/>
* A. Saha 关于 ERH 预印本的评论(X,2026-12-13)
