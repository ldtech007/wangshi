# 编程网事干货站

微信公众号「编程网事」的干货沉淀站：<https://wangshi.ldtiger.com>

面试通关、跳槽算账、校招计划、每日一题、AI实战、打工避坑——能直接抄的清单，替打工人算账。
干货先在公众号发，这里存档成能搜到的长尾页；本仓库同时是干货 Markdown 的沉淀源。

![关注公众号「编程网事」](public/qrcode-gzh.png)

微信扫码关注公众号「编程网事」，每天 3 篇：热点焦虑、纯干货、纯八卦。

## 结构

- `content/posts/` 干货原文（Markdown，带 frontmatter）
- `public/` 二维码、robots.txt、llms.txt、文章配图（`public/images/<日期-slug>/`）
- `src/` Astro 页面（首页、分类页、文章页），每页挂公众号二维码
- 构建：`npm run build` 输出 `dist/`，部署到腾讯云服务器 nginx 静态目录

## 每日干货同步方式

1. 把当天干货文存为 `content/posts/<YYYYMMDD>-<slug>.md`，frontmatter 格式：

   ```yaml
   ---
   title: "对准搜索词的标题"
   description: "一句话摘要，含关键词"
   date: "2026-12-18"
   category: "zhichang-qingdan"   # mianshi-huashu / tanxin-tiaocao / xiaozhao / suanfa / ai-ganhuo / zhichang-qingdan
   tags: ["关键词"]
   ---
   ```

   正文图片放 `public/images/<YYYYMMDD>-<slug>/`，文中用绝对路径 `/images/<YYYYMMDD>-<slug>/xxx.png` 引用。
2. 本地构建验证：`npm run build`
3. 推 GitHub 沉淀：`python3 scripts/push-main.py`（只传改过的文件）
4. 部署服务器：`bash scripts/deploy.sh`（构建后 rsync dist/ 到服务器静态目录）
