# P1 结果:人工 ITF 的代码层实测

> 日期:2026-12-14。预注册方案见 [`ROADMAP.md`](../../../ROADMAP.md) 的 P1(提交 `3624f9f`,先于本测量提交)。
> 对象:`openai/math` 提交 `0a7d702`;基线为 [`../../openai-math`](../../openai-math/README.md)(`adc7f12`)。
> 全部数字为 `(src)`:在隔离目录中稀疏检出 `lean/OAI/`(210,925 个 `.lean` 文件,2.5 GB)后用文本方式读取导入行。**没有编译,也没有执行仓库中的任何代码。**

## 0. 判决

**复用成立。** 按冻结判据:存在一个非 Mathlib、非工具库的共享核心 `OAI.NumberTheory.Transcendence`,被三个目标不同的家族导入,分别是 382(Schanuel)、383(abc、Vojta、Zilber–Pink)和 384(ERH)。

* **RT16 的强版本被推翻**:在这次发布中,agent 不是把每个问题当孤岛来做。它在代码层面造了一个枢纽,并在至少三个目标上复用。
* **"桥普遍被需要"不被支持**:全库跨领域导入边只占 2.0%;复用集中在一个枢纽上;证据来自一个实验室的一次发布。
* **结论**:需求侧在"至少存在"的意义上成立 → 按决策树进入 **C1**。

## 1. 方法校准:三个外部数字被精确复现

| 量 | 本探针 | 外部来源 |
|---|---|---|
| ERH 族闭包 | 1,081 个模块,199,784 行 | Sutherland:1,081 个模块,199,784 行 |
| abc 四项挑战的并集 | 1,189 个模块,248,201 行 | 报道:1,189 个模块,248,201 行 |
| ERH ∪ abc | 2,008 个模块(共享 262 个) | Sutherland 合跑 2,008 个模块,"其中 927 个来自 abc";1,189 − 262 = 927 |

所以"解模块的传递导入闭包"与独立检查者实际构建的范围一致,下面的结论建立在同一口径上。Schanuel 挑战的闭包是 5,984 个模块、1,409,397 行,与报道的"5,993 个模块,141 万行"相差 9 个模块,可能是挑战文件本身的计数差异,未追究。

## 2. 度量结果

### P1-a 全库跨领域导入边(沿用 `census.py` / `cross.py` 口径)

| | 10-07 基线 `adc7f12` | 本次 `0a7d702` |
|---|---|---|
| `OAI` 下 `.lean` 文件 | 121,734 | 210,925 |
| 跨领域导入边占比 | 0.4%(985 / 276,599) | **2.0%**(10,126 / 499,664) |
| 头号跨领域目标家族 | — | **`OAI.NumberTheory.Transcendence`**,接收 1,533 条(`cross.py` 口径的 17%) |
| 前 5 / 前 15 个目标家族吸收 | 60% / 81% | 36% / 57% |

库规模几乎翻倍,新增了许多家族,所以占比上升**不能**全部归因于这一个枢纽。可以确认的是:在全库所有家族里,Transcendence 是被跨领域导入最多的一个。

### P1-b 家族之间的共享模块(非工具库)

| 家族对 | 共享模块 | 共享模块中定义的声明(文本计数) | 主要所在库 |
|---|---|---|---|
| 382 & 383 | 6,056 | 158,193 | Transcendence 6,025 |
| 382 & 384 | 314 | 10,153 | Transcendence 314 |
| 383 & 384 | 363 | 10,995 | Transcendence 318,ERH 库 45 |
| 379 & 384 | 73 | 1,122 | SpectralBooks 36,Perceptron 36,AffineBernstein 1 |
| 379 & 382、379 & 383 | 0 | 0 | — |

工具库(`OAI.Tactic`、`OAI.Internal`)在所有共享集合中出现 0 次,所以事先排除工具库的规定没有影响结果。

**ERH 与 abc 的共享核心(262 个模块)按子库拆分**:`Transcendence.Tensor` 116、`ExtendedRiemannHypothesis.Price` 45、`Transcendence.Arith` 42、`Transcendence.Schanuel` 38、`Transcendence.Shared` 16,其余 5 个。其中 152 个模块的路径带有 Tensor、Adelic、Height、Product、Comparison 等关键词,例如 `Transcendence.Arith.Adelic.Defs`、`Transcendence.Arith.Place.Product`、`Schanuel.TensorHeight.Comparison`、`ExtendedRiemannHypothesis.Price.TensorHeight`、`ExtendedRiemannHypothesis.Price.ProductFormula`。这是论文里"张量 + adelic + 乘积公式"在代码中的位置。

**枢纽的扇出**:全库在 Transcendence 之外有 1,326 个模块直接导入它,分布在 15 个库:`AlgebraicGeometry.ZilberPink` 826、`NumberTheory.Vojta` 206、`NumberTheory.ExtendedRiemannHypothesis` 116、`NumberTheory.EffectiveVojta` 73、`NumberTheory.ABC` 66,以及若干 Analysis、RingTheory、LinearAlgebra 等小库。

### P1-c ERH 族的 1,081 − 631 差额

ERH 族闭包的 1,081 个模块中,631 个在 ERH 自己的目录里(即该目录的全部文件),其余 450 个来自目录之外:

| 来源库 | 模块数 |
|---|---|
| `OAI.NumberTheory.Transcendence` | 377 |
| `OAI.LinearAlgebra.SpectralBooks`(属于 379 家族的闭包) | 36 |
| `OAI.Probability.Perceptron`(属于 379 家族的闭包) | 36 |
| `OAI.Analysis.AffineBernstein` | 1 |

差额来自跨库依赖,而不是计数口径不同。

### P1-d "306 个声明被 abc 复用"

* abc 的四个挑战都导入了同一组 ERH 库的模块:45 个,全部在 `ExtendedRiemannHypothesis.Price` 下,其中**定义**了 714 个声明(文本计数)。
* "其中有多少被**使用**"需要编译后的环境才能回答,超出 P1 的边界。**306 记为 UNKNOWN**:与"至多 714 个可用声明"不矛盾,但未核实。

### P1-e ITF 准入准则(代码层)

| 准则(`07` §4) | 代码层结果 | 说明 |
|---|---|---|
| ① 至少两个谱系的入口 | **部分** | 复杂性谱系确实进入了这套构造,但入口是 `ExtendedRiemannHypothesis.TensorRate.FlatLaw` 与 `.MeanWidth` 导入 `LinearAlgebra.SpectralBooks`,**不经过** Transcendence;Transcendence 自身对 379 家族的导入为 0。稿件层所说"张量欧氏几何发展为算术张量几何",在代码中表现为两条谱系在 ERH 库处汇合,而不是在一个枢纽库里继承 |
| ② 至少两个目标的出口 | **✓** | 15 个库直接导入;目标不同的家族至少 3 个(382、383、384) |
| ③ 类型稳定 | **✓(代码层)** | 有显式的 Lean 定义(如 `Arith.Adelic.Defs`、`TensorHeight`);但这些定理不在 Comparator 挑战陈述中(见 `../README.md` §1) |
| ④ 声明保留与丢失的信息 | UNKNOWN | 需要读正文或定义,P1 不做 |
| ⑤ 复合行为良好 | **部分** | 经由枢纽的精确复合通过了内核检查(Sutherland);缺陷层面(`graded` / `lax`)的复合 UNKNOWN |

## 3. 解释的强度

| 结论 | 强度 |
|---|---|
| 这次发布中,一个人工构造的中间库在代码层被多个目标复用 | **实测**,口径经三个外部数字校准 |
| RT16 的强版本("不需要桥")在这次发布中不成立 | **实测** |
| 这个库满足 ITF 准入准则 ②③,部分满足 ①⑤ | 实测 + UNKNOWN |
| 桥/枢纽是 AI 做数学的普遍需要 | **不支持**:单一发布、单一实验室;全库跨领域边仍只占 2.0% |
| 两条谱系(复杂性、算术几何)在一个"岛"上汇合 | **部分**:代码中汇合点在 ERH 库,不在 Transcendence 枢纽内 |

## 4. 边界与局限

* 文本解析导入行,没有编译;声明计数是"定义了多少",不是"用了多少"。
* "库"取二级目录;没有二级目录的领域(如 `OAI.Hierarchy`)整体算一个库。
* 只测了 OpenAI 的仓库。Alpöge 的档案按 ROADMAP 规定不测。
* 不引用任何数学结论作为证据。

## 5. 复现

```bash
# 在隔离目录中
git clone --depth 1 --filter=blob:none --sparse https://github.com/openai/math.git repo
cd repo && git checkout 0a7d702
git sparse-checkout set --no-cone '/*.md' '/lean/docs/' '/lean/ComparatorChallenges/*.json' '/lean/OAI/'
# 在仓库外运行
python3 -I analysis/openai-math/census.py repo/lean > census.0a7d702.out.txt
python3 -I analysis/openai-math/cross.py  repo/lean > cross.0a7d702.out.txt
python3 -I analysis/rh-proofs-2026-12/p1/p1_probe.py repo/lean analysis/rh-proofs-2026-12/p1/families.json > p1_probe.out.txt
```

`families.json` 从 `lean/docs/379.md`、`382.md`–`384.md` 中链接的 Comparator 挑战提取;每个挑战的解模块取自对应 JSON 的 `solution_module`。
