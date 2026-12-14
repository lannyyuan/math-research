# MIGRATION — 项目位置与迁移说明

> 最后更新:2026-12-14(迁移验收后)。本文件是**跨对话引用**与**换机迁移**的唯一入口;研究资产索引见 [`ASSETS.md`](ASSETS.md)。
> 依据:Owner 2026-12-14 指令(One Project, One Root;NUC 为主同步端;GitHub 为外部副本)。`2da6aaf` 版本文件中的 `~/Work/MEL-Research` 与"GitHub 为权威"已被取代,见 ASSETS §3 D-6。

## 1. 项目位置(单一事实来源)

| 角色 | 位置 | 状态(2026-12-14 验收) |
|---|---|---|
| **唯一活跃工作目录** | Mac `mac-M4`:`/Users/lanny/work/math-research` | 从 NUC 克隆,只跟踪 `main`;`.venv` 为 Python 3.11 |
| **主同步端(中央仓库)** | NUC:`ssh://lanny@192.168.50.11/home/lanny/repos/math-research.git`(bare) | `receive.denyNonFastForwards=true`、`receive.denyDeletes=true`;保存 `main` 与全部历史分支,见 §4 |
| 外部副本 | GitHub <https://github.com/lannyyuan/math-research>(公开) | `main` 由 Mac 快进推送,与 NUC 一致;仓库默认分支目前不是 `main`,见 ASSETS D-11 |
| 只读参考 | Windows `Asus-WIN`:`D:\Users\lanny\playground\math-research-main`(`main` 工作树)、`D:\Users\lanny\playground\math-research`(检出非数学分支) | 2026-12-14 起**不在此开发**;未删除 |
| 临时 | 云端会话容器 | 会被回收,不当作存储 |
| 待 Owner 处置 | Mac `/Users/lanny/work/MEL-Research` | 另一会话按旧版本文件建立的克隆,无本地修改;未删除,见 ASSETS D-10 |

## 2. 日常同步(Mac)

```bash
cd /Users/lanny/work/math-research
git pull --ff-only nuc main     # 开工前
# 修改、提交
git push nuc main               # 先推主同步端
git push github main            # 再同步外部副本(需要 GitHub 凭据,例如 gh 登录后的 credential helper)
```

* 两个 remote 都只跟踪 `main`。**不要**把 fetch 改成 `refs/heads/*`:NUC 与 GitHub 上都有合计约 1.2 GB 的非数学分支。
* NUC 拒绝非快进推送和删除分支。推送被拒说明别处有新提交:先 `git pull --ff-only` 或合并,**不要强推**。
* 不在局域网时:Mac 的 `~/.ssh/config` 有别名 `nuc-via-gz`(127.0.0.1:60022,依赖跳板隧道)。本次迁移没有使用它,未验证。

## 3. 新机器从零恢复

```bash
git clone --single-branch --branch main -o nuc ssh://lanny@192.168.50.11/home/lanny/repos/math-research.git math-research
cd math-research
git remote add github https://github.com/lannyyuan/math-research.git
git config remote.github.fetch +refs/heads/main:refs/remotes/github/main
uv venv --python 3.11 .venv && uv pip install --python .venv/bin/python -r requirements.txt
.venv/bin/python mel-research/experiments/sanity_checks.py   # 末行应为 All sanity checks passed.
```

连不上 NUC 时,可以从 GitHub 克隆,同样用 `--single-branch --branch main`。

## 4. 历史分支与备份(NUC)

| 分支 | 顶端 | 提交数 / 文件数 | 说明 | bundle(`/home/lanny/repos/_bundles/`) |
|---|---|---|---|---|
| `main` | 见 `git ls-remote nuc` | — | 数学主线 | 不需要 |
| `claude/admiring-johnson-lf6etl` | `2d01e91` | 30 / 218 | 非数学;与 GitHub 同名分支一致 | `admiring-johnson-lf6etl.20261214.bundle` |
| `claude/gasoline-car-animation-63fz9q` | `6459183` | 26 / 480 | 非数学;与 GitHub 同名分支一致 | `gasoline-car-animation-63fz9q.20261214.bundle` |
| `archive/windows-local/claude-admiring-johnson-lf6etl` | `dd486a8` | 15 / 218 | Windows 本地的平行历史,GitHub 上没有;顶端文件树与 `2d01e91` 相同(`3a8d25b`) | `windows-local-admiring-johnson-lf6etl.20261214.bundle` |
| `claude/trusting-hypatia-p7y44s` | `2da6aaf` | — | 数学;GitHub 端 agent 工作分支,已并入 `main` | 不需要 |

* 校验和:同目录 `SHA256SUMS.20261214`。三个 bundle 都已通过 `git bundle verify`;还原克隆后,顶端提交、文件树、提交数与源分支一致,`fsck` 通过。
* 非数学分支只保留,不并入主线,不删除。旧 bundle 的说明见 [`archive-non-math/README.md`](archive-non-math/README.md)。

## 5. 大型数据(不入 Git)

openai/math 语料(E01、E02)只是外部数据源,清单与恢复方式见 ASSETS §2.2;本次迁移没有重新下载。P1 的原始测量输出已在仓库内,继续研究不依赖语料副本。

## 6. 迁移验收(2026-12-14)

| 项 | 结果 |
|---|---|
| 迁移内容 | 提交 `ba6ee86`(树 `8966f2e`):Mac 克隆、NUC、GitHub、Windows 四端一致 |
| 关键文件 SHA-256 | 10 个关键文件在 Windows 与 Mac 上逐字节一致 |
| NUC | `git fsck --full` 通过;单分支克隆测试通过(51 个文件,工作区干净) |
| Mac 环境 | Python 3.11.15、numpy 2.4.6、scipy 1.17.1、sympy 1.14.0(与 `requirements.txt` 记录的测试环境相同) |
| `sanity_checks.py` | 全部通过。与入库输出相比只有 1 行浮点残差的末位不同(`1.3e-15` vs `1.2e-15`),属平台舍入,见 ASSETS D-12 |
| `build_complete_report.py` | 重新生成后与入库版本逐字节一致 |
| `p1_probe.py` | 在合成小样例上运行正确(未使用 openai/math 语料) |

注:在 Windows 上运行 `build_complete_report.py` 会写出 CRLF 换行;`core.autocrlf=input` 会在提交时规范化,提交内容不受影响。

## 7. 跨对话引用块

```
【项目:math-research(MEL 研究)】
- 工作目录(Mac mac-M4):/Users/lanny/work/math-research
- 中央仓库(NUC,主同步端):ssh://lanny@192.168.50.11/home/lanny/repos/math-research.git
- 外部副本:https://github.com/lannyyuan/math-research (main)
- Windows D:\Users\lanny\playground\math-research* 为只读参考
- 先读:ASSETS.md §0;约束见 CLAUDE.md
- 当前判定:Outcome C 为主;P1 完成(人工 ITF 代码层复用成立);下一步 C1 盲测,待 Owner 裁决 D1、D2,未启动
- 与 Audio-book 等项目无关
```
