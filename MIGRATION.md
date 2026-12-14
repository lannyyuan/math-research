# MIGRATION — 项目位置与迁移说明

> 最后更新:2026-12-14。本文件是**跨对话引用**与**换机迁移**的唯一入口。

## 1. 项目位置(单一事实来源)

| 位置 | 路径 / 地址 | 说明 |
|---|---|---|
| **GitHub(持久,权威)** | <https://github.com/lannyyuan/math-research> | 稳定分支 `main` |
| 云端会话(临时) | `/home/user/math-research` | 容器会被回收,**不要当作持久存储** |
| **Mac(计划迁入)** | `~/Work/MEL-Research` | 设备 `mac-M4`;**尚未迁入**(迁移时该设备离线) |

> `~/Work` 的实际路径以 Mac 上为准(可能是 `~/Work` 或 `~/Documents/Work`),迁移前先确认。

## 2. 迁移到 Mac(在 Mac 终端执行)

**务必使用 `--single-branch`**:远端还有两个与本项目无关、合计约 1.2 GB 的分支,全量克隆会把它们一起拉下来(此前正是因此导致 `git fetch` 超时)。

```bash
mkdir -p ~/Work && cd ~/Work
git clone --single-branch --branch main https://github.com/lannyyuan/math-research.git MEL-Research
cd MEL-Research
git log --oneline -3          # 期望看到最新提交
```

可选:复现计算验证。

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python3 mel-research/experiments/sanity_checks.py      # 期望: All sanity checks passed.
```

**不要**在该目录下运行 `git fetch origin`(无参数)或 `git clone` 不带 `--single-branch`。需要更新时:

```bash
git pull --ff-only origin main
```

## 3. 迁移后的验收清单

- [ ] `~/Work/MEL-Research` 存在,`git branch` 显示 `main`
- [ ] `git status` 干净,`git log -1` 与 GitHub 上 `main` 的最新提交一致
- [ ] `mel-research/MEL-complete-report.md` 存在
- [ ] (可选)`sanity_checks.py` 通过
- [ ] 目录总体积在 MB 级别(若达到 GB 级,说明误拉了非数学分支)

## 4. 不随迁移带走的东西

| 项 | 状态 |
|---|---|
| `archive-non-math/*.bundle`(两个非数学分支的备份) | **旧容器已丢失**;仅 `README.md`、`SHA256SUMS` 在仓库里 |
| 两个非数学分支(`claude/admiring-johnson-lf6etl`、`claude/gasoline-car-animation-63fz9q`) | 仍在 GitHub 远端,**未删除**;在你自行完整备份前不要删 |
| `/tmp` 下的 `openai/math` 克隆 | 已丢失;可按 `analysis/openai-math/README.md` §6 重新克隆 |

## 5. 跨对话引用块(复制到新对话)

```
【项目:MEL-Research(math-research)】
- GitHub:https://github.com/lannyyuan/math-research (分支 main)
- Mac 路径(迁入后):~/Work/MEL-Research
- 云端临时路径:/home/user/math-research
- 先读:CLAUDE.md(项目约束)→ README.md → ROADMAP.md
- 完整研究:mel-research/MEL-complete-report.md
- 当前判定:Outcome C 为主;下一步 C1 盲测(尚未启动)
- 与 Audio-book 项目无关,请勿混淆
```
