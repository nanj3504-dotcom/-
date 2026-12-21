#!/usr/bin/env bash
# 星轮猎手 · GitHub Pages 一键部署脚本
# 前提：你已在 GitHub 网页建好一个【公开】仓库，名字：starhunter-lb
# 用法：在"星轮猎手_Pages仓库"目录里执行  bash 一键部署.sh
set -e

REPO="-"
USER="nanj3504-dotcom"
echo "==================================================="
echo " 星轮猎手 · 部署到 https://$USER.github.io/$REPO/"
echo "==================================================="

if ! command -v git >/dev/null 2>&1; then echo "需要 git，请先安装"; exit 1; fi

# 若当前目录还不是 git 仓库，则克隆刚才建好的空仓库进来
if [ ! -d .git ]; then
  echo ">> 克隆你在网页建好的仓库…"
  git clone "https://github.com/$USER/$REPO.git" _repo 2>/dev/null || true
  if [ -d _repo ]; then
    cp -r _repo/. . 2>/dev/null || true
    rm -rf _repo
  fi
fi

echo ">> 复制文件…"
# 本脚本所在目录就是文件包，直接提交当前目录全部内容
git init -q 2>/dev/null || true
git add -A
git commit -m "deploy: 星轮猎手持久榜与更新分发 v50.22" 2>/dev/null || echo "（无新变更）"

echo ">> 推送…"
echo "   如果提示登录：用户名填 $USER，密码处填【Personal Access Token】"
git branch -M main
git remote remove origin 2>/dev/null || true
git remote add origin "https://github.com/$USER/$REPO.git"
git push -u origin main --force

echo ""
echo "✅ 推送完成！接下来在 GitHub 网页："
echo "   仓库 → Settings → Pages → Source 选 Deploy from a branch → main / root → Save"
echo "   几分钟后访问：https://$USER.github.io/$REPO/version.json 能打开即成功"
