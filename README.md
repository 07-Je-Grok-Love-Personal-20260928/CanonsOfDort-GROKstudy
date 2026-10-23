# 🌷 CanonsOfDort-20261023-v1.0.0-GROKstudy

**主题：多特信经（Canons of Dort）深度研读 · 时间：2026-10-23（台北时间）· 版本：v1.0.0 · GROKstudy**

一个响应式（手机 / 平板 / 电脑）静态学习网站：从整本圣经与圣约神学的视角，按**五项教义**逐条精读《多特信经》，并附历史时间线、故事线、地图、文化背景、三项联合信条深度对比、原文干净阅读版与背诵训练。

## 🔗 在线访问

| 平台 | 链接 |
|---|---|
| GitHub Pages | https://07-je-grok-love-personal-20260928.github.io/CanonsOfDort-GROKstudy/ |
| Surge | https://canonsofdort-20261023-v1-0-0-grokstudy.surge.sh |
| Netlify | https://canonsofdort-20261023-v1-0-0-grokstudy.netlify.app |
| 源代码仓库 | https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy |

## 📚 内容

| 页面 | 内容 |
|---|---|
| `index.html` 总览 | 整本圣经视角（救赎历史、三一神之工、救恩金链动画）、圣约神学、TULIP 与抗辩派五点对照、思维导图、多角度解读、常见误解 |
| `history.html` 历史·地理 | 1559–1648 时间线、六幕故事线、Leaflet 地图（会址与外国代表来源）、文化区域特征、人物、历史图像 |
| `head1/2/34/5.html` 五项教义 | 每项：抗辩派主张、为什么写、圣经神学、圣约神学、流程图；每条：原文 + 一句话核心 + 深度解析 + 应用；错谬反驳概括表 + 原文；信条互参（含威斯敏斯特准则） |
| `compare.html` | 比利时信条 / 海德堡要理问答 / 多特信经深度对比：异同、各自解决的问题、为什么需要三份、主题互参矩阵、普世信经、威斯敏斯特比较 |
| `texts-*.html` 干净阅读版 | 多特信经全文、三大普世信经、比利时信条37条、海德堡要理问答129问；脚注隐藏、关键词着色、填空背诵、遮盖背诵、朗读 |
| `memory.html` | 口诀、颜色编码、59张闪卡、18题测验、钥匙经文、七天计划 |
| `sources.html` | 参考网站、引用原则、图像授权、版本记录 |

## 📌 原文来源

所有信经/信条原文逐字抓取自 **https://ccifellowship.org**（基督教华人网络团契 · 敬拜手册），未作改写；并与《中国改革宗教会敬拜手册》（2015）PDF 抽样对照。讲解部分为 GROKstudy 原创研读笔记（欧陆改革宗立场）。

## 🛠️ 开发与重新部署

```bash
# 1) 可选：重新抓取原文（输出到 build/data/）
cd build && python3 crawl.py dort && python3 crawl.py creeds && python3 crawl.py belgic && python3 crawl.py heidelberg && python3 hc.py
# 2) 生成全部页面（输出到仓库根目录）
./build_all.sh && cd ..
# 3) 部署
git add -A && git commit -m "update" && git push            # GitHub Pages 自动更新（main 分支根目录）
surge . canonsofdort-<日期>-v<版本>-grokstudy.surge.sh       # Surge
netlify deploy --prod --dir . --site <site-id>               # Netlify
```
依赖：Python 3 + `requests` + `beautifulsoup4` + `lxml`。前端库（Mermaid 10.9.1、Leaflet 1.9.4）已放在 `vendor/`，无需联网 CDN。

## 🏷️ 版本说明

| 版本 | 日期（台北时间） | 说明 |
|---|---|---|
| **v1.0.0** | 2026-10-23 | 首个发布版：13 个页面；五项教义 59 条 + 34 条错谬反驳逐条讲解；三项联合信条对比；4 个原文干净阅读页；背诵模式、闪卡、测验；部署到 GitHub Pages、Surge、Netlify。Git 标签 `v1.0.0` 可随时恢复此版本：`git checkout v1.0.0`。 |

后续版本请在上表追加一行，并使用新的 Surge / Netlify 域名：`canonsofdort-<YYYYMMDD>-v<x-y-z>-grokstudy`。
