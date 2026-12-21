# 星轮猎手 · 你已建好仓库，现在只需 2 步

你的仓库：`https://github.com/nanj3504-dotcom/-`（公开，默认分支 main）。
APK 已按这个仓库名内置好地址，**文件上传 + 开启 Pages 后立即生效，无需重装 APK**。

> 说明：本 AI 的 GitHub 集成账号只有读取权限，无法代你推送文件，所以上传这一步需要你本人操作（约 3 分钟）。

---

## 第 1 步：上传文件（6 个）

打开你的仓库页面 https://github.com/nanj3504-dotcom/- ，点 **Add file → Upload files**，
把下面 6 个文件传上去（都在 `星轮猎手_Pages仓库` 文件夹里）：

| 文件 | 作用 |
|---|---|
| `index.html` | 网页版游戏本体，也是用户端更新的下载源（820KB） |
| `leaderboard.json` | 持久排行榜数据（已含 12 条历史成绩） |
| `version.json` | 版本清单：版本号 / 下载地址 / MD5 校验值 |
| `aggregate_lb.py` | 定时聚合脚本：把 ntfy 成绩固化进 leaderboard.json |
| `.github/workflows/aggregate-lb.yml` | 定时配置：每 10 分钟自动跑一次聚合 |
| `README.md` | 本说明（可选上传） |

**注意 `.github/workflows/aggregate-lb.yml` 这个路径**：网页上传时，先进入 `.github` → `workflows` 目录再传，或用 Add file → Create new file，文件名直接填 `.github/workflows/aggregate-lb.yml`。这个定时任务就是排行榜"永久保存、全员互通"的关键，不能漏。

如果用电脑，最简单：把整个 `星轮猎手_Pages仓库` 文件夹直接拖进 Upload files 区域，目录结构会自动保留。

---

## 第 2 步：开启 GitHub Pages

仓库页面 → **Settings** → 左侧 **Pages** → Build and deployment：
- Source 选 **Deploy from a branch**
- Branch 选 **main**，目录选 **/(root)** → **Save**

等 1-2 分钟，用浏览器打开下面两个地址，能显示内容就成功了：
- `https://nanj3504-dotcom.github.io/-/version.json` → 显示版本信息
- `https://nanj3504-dotcom.github.io/-/leaderboard.json` → 显示榜单数组

两个都能打开 = 全部打通，APK 无需重装即可自动更新 + 排行榜全员互通。

**兜底**：如果 `/-/xxx` 地址一直 404（个别环境对纯 `-` 路径解析有差异），把仓库右上角 Settings → General → Repository name 改名为 `starhunter-lb`，然后告诉我，我把 APK 内置地址同步改成 `starhunter-lb` 重新打包给你（存档不丢）。

---

## 成功后自动发生什么

**排行榜持久互通**
- 玩家打完一局成绩先写入手机本地永久榜（永不丢）并上报 ntfy。
- GitHub Actions 每 10 分钟跑 `aggregate_lb.py`，把 ntfy 近 12 小时成绩合并进 `leaderboard.json` 并提交回仓库 —— 成绩从此永久固化，全员看到同一张榜。
- 游戏打开排行榜优先读这份 `leaderboard.json`，断网则读本地永久榜。

**用户端自动更新**
- APK 启动读取 `version.json`，发现新版本就自动下载 `index.html`、MD5 校验、原子替换，提示"立即进入"生效。

---

## 以后每次发版（无需重装 APK）
1. 改好游戏 HTML，覆盖仓库的 `index.html`
2. 更新 `version.json` 的 `version`（递增）、`md5`（新 HTML 的 MD5）、`url`
3. 提交 push，所有用户端下次启动自动更新

生成 version.json 可用命令：`md5sum index.html` 取哈希填入。

---

## 附带文件
- `一键部署.sh`：本地 git 一键推送辅助脚本（如果你在电脑上且装了 git，可用它替代网页上传；需要 GitHub Personal Access Token）
