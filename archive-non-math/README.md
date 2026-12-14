# archive-non-math — 非数学分支的完整备份

本目录存放与数学研究**无关**的两个远端分支的**完整历史备份**(git bundle)。
bundle 文件体积大,**不进入 `main` 的 git 历史**(见 `.gitignore`);这里只提交说明与校验和。

| 分支 | 内容 | 备份文件 | 大小 | 提交数 / 文件数 | 顶端提交 |
|---|---|---|---|---|---|
| `claude/admiring-johnson-lf6etl` | 电影/拼音类项目(`snow-lamp-film` 等) | `admiring-johnson-lf6etl.bundle` | 451,572,146 B | 30 / 218 | `2d01e914cc90d3632f4378d6057edce246f7ad10` |
| `claude/gasoline-car-animation-63fz9q` | 儿童科普视频与演示稿(`kids-science-video`) | `gasoline-car-animation-63fz9q.bundle` | 745,976,403 B | 26 / 480 | `6459183870d7f67a85f244ad29663a3863db87a3` |

`SHA256SUMS` 记录了两个 bundle 的校验和。

## 验证记录(2026-11-22)

对每个 bundle:`git bundle verify`(报告"完整历史")→ 克隆到空目录 → 与远端分支比对:

| 比对项 | 结果 |
|---|---|
| 顶端提交 SHA | 一致 |
| 顶端文件树 SHA | 一致 |
| 提交数 | 30/30、26/26 |
| 文件数 | 218/218、480/480 |
| 工作区 | clean |
| `git fsck --full` | 通过 |

## 还原

```bash
sha256sum -c SHA256SUMS
git clone gasoline-car-animation-63fz9q.bundle restored-gasoline
cd restored-gasoline
git checkout -B restored refs/remotes/origin/claude/gasoline-car-animation-63fz9q
```

(bundle 按分支名保存,没有 `HEAD`,所以直接 clone 后不会自动检出,需要上面最后一步。)
要还原回远端分支:在还原出的仓库里 `git push <url> restored:claude/gasoline-car-animation-63fz9q`。

## ⚠️ 备份的持久性

* bundle 文件**只在当前云端容器的磁盘上**,容器会被回收。**在把它们下载/拷到你自己的存储之前,不能视为持久备份。**
* 当前**真正持久**的副本是 GitHub 上这两个远端分支,**它们没有被删除**。
* 因此:**请在确认已拿到 bundle(或已自行完整备份整个仓库)之后,再删除这两个远端分支。**
* GitHub 单文件上限 100 MB,且两个 bundle 合计约 1.2 GB,所以没有把它们提交进仓库。

## 状态更新(2026-12-14,追加,不修改上文)

* 上文两个 bundle 文件**已随云端容器回收而丢失**,未被下载;`SHA256SUMS` 中的校验和保留作为历史记录。
* 两个分支在 GitHub 上仍然完整(顶端 `2d01e91`、`6459183`,与上表一致)。
* 2026-12-14 起,NUC 中央仓库 `/home/lanny/repos/math-research.git` 也保存这两个分支,以及 Windows 本地的一条平行历史 `archive/windows-local/claude-admiring-johnson-lf6etl`(顶端 `dd486a8`,15 个提交,GitHub 上没有;顶端文件树与 `2d01e91` 相同)。
* 新 bundle 在 NUC `/home/lanny/repos/_bundles/*.20261214.bundle`,校验和见同目录 `SHA256SUMS.20261214`。打包方式不同,所以字节与上文旧 bundle 不同。内容已按顶端提交、文件树、提交数 / 文件数(30/218、26/480;平行历史 15/218)核对一致,`git bundle verify` 与还原后 `fsck` 均通过。详见 [`../MIGRATION.md`](../MIGRATION.md) §4。
