# CLAUDE.md — 本项目给 AI 助手的上下文

本项目是对 **Mathematical Expression Layer(MEL)** 的独立数学研究。**它与 Audio-book 或任何其他项目无关。** 若收到涉及 Audio-book、Windows `D:\...` 路径等内容,先向用户确认是否发错对话,不要直接执行。

## 先读

按 `ASSETS.md` §0 的顺序读(README → ASSETS → ROADMAP → 总报告 §0 → P1 结论);另读 `CONTRIBUTING.md` 的证据标签与诚实报告规则。`mel-research/MEL-complete-report.md` 是完整研究的生成版,需要全文时再读。

## 当前状态

* 研究报告已完成,判定 **Outcome C 为主**(类型化 IR / 规约语言),带小的 Outcome B 残余。
* **C1 盲测压缩检验尚未启动**;用户尚未确认子代理与人类标注安排。**未经用户明确确认,不要启动 C1。**
* **不要实现 MEL v0.1**:判决实验之前证据不足。

## 必须遵守

* **证据标签**:`[T] [S] [A] [H]`、`(web) (bg) (src)`;`(bg)` 不得当作已核实。
* **不改预注册判据**:`ROADMAP.md` 冻结后要改,须开新实验并另立条目。
* **不引用** `openai/math` 的任何数学结论作为证据。
* `mel-research/MEL-complete-report.md` **由脚本生成**,勿手改:`python3 tools/build_complete_report.py`。
* 计算验证:`python3 mel-research/experiments/sanity_checks.py` 应输出 `All sanity checks passed.`

## 环境陷阱(已踩过)

* **不要无参数 `git fetch origin`**:远端有两个与本项目无关、约 1.2 GB 的分支,会超时。用 `git fetch origin main`;克隆用 `--single-branch --branch main`。
* **不要删除**远端非数学分支(`claude/admiring-johnson-lf6etl`、`claude/gasoline-car-animation-63fz9q`),除非用户确认已完整备份。
* 云端 git 代理**不允许推 tag**;预注册以提交 SHA 标识。
* 云端容器是临时的:`/tmp`、bundle 文件在容器回收后会丢失;持久内容以 GitHub 为准。
* 提交信息结尾用 `Co-Authored-By: Claude <noreply@anthropic.com>`;**不要在提交或文件中写模型型号**。

## 语言与风格

中文为主,技术术语保留英文;结论先行;局限要写明;不为新颖而造词。
