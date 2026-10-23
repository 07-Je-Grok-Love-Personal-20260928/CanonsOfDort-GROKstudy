# 🌷 CanonsOfDort-20261023-v2.0.0-GROKstudy

**主题：多特信经（Canons of Dort）深度研读 · 时间：2026-10-23（台北时间）· 版本：v2.0.0 · GROKstudy**

响应式（手机 / 平板 / 电脑）静态学习网站：先从整本圣经与圣约神学看全局，再按**五项教义**逐条精读《多特信经》；附历史时间线、故事线、地图、文化背景、三项联合信条深度对比、原文干净阅读版与背诵训练。v2 重点：**丝滑性能、5 套主题配色、统一的笔记标记系统、精炼内容与更多图表**。

## 🔗 在线访问（v2.0.0）

| 平台 | 链接 |
|---|---|
| GitHub Pages | https://07-je-grok-love-personal-20260928.github.io/CanonsOfDort-GROKstudy/ |
| Surge | https://canonsofdort-20261023-v2-0-0-grokstudy.surge.sh |
| Netlify | https://canonsofdort-20261023-v2-0-0-grokstudy.netlify.app |
| 源代码仓库 | https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy |

## 🏷️ 版本历史

| 版本 | 日期（台北时间） | 链接 | 更新说明 |
|---|---|---|---|
| **v2.0.0** | 2026-10-23 | [Surge](https://canonsofdort-20261023-v2-0-0-grokstudy.surge.sh) · [Netlify](https://canonsofdort-20261023-v2-0-0-grokstudy.netlify.app) · [GitHub Pages](https://07-je-grok-love-personal-20260928.github.io/CanonsOfDort-GROKstudy/) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v2.0.0) | ⚡ 性能重构：去掉大面积动态模糊与全站 backdrop-filter，流程图构建时预渲染为 SVG（运行时不再加载 Mermaid），IntersectionObserver 目录高亮/进场动画/懒加载，构建时生成目录（CLS→0），content-visibility，rAF 节流被动监听，可选 Lenis 丝滑滚动（尊重“减少动态效果”）；🎨 5 套主题配色 × 亮/暗；🏷️ 统一标记系统与图例（核心/重点/难点/经文/易错/记忆钩/淡化 + 原文标亮）；✂️ 内容精炼：每项“30 秒速览”（三句话核心、条文地图、类型分布）、逐条一句话核心 + 解析 + 应用 + 记忆钩 + 易错、易错汇总表；📊 新图表：维恩图、侧重热力表、时代刻度、权力结构图、救恩论光谱、篇幅分布、背诵进度环。 |
| v1.0.0 | 2026-10-23 | [Surge](https://canonsofdort-20261023-v1-0-0-grokstudy.surge.sh) · [Netlify](https://canonsofdort-20261023-v1-0-0-grokstudy.netlify.app) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v1.0.0)（源码：`git checkout v1.0.0`） | 首个发布版：13 个页面；五项教义 59 条 + 34 条错谬反驳逐条讲解；三项联合信条对比；4 个原文干净阅读页；背诵模式、闪卡、测验。 |

## ⚡ 性能对比（v1 → v2，本地 Playwright，Chromium 4× CPU 降速，1440 px）

| 页面 | 滚动帧率 fps | 掉帧比例 | 主线程阻塞 TBT | 布局偏移 CLS |
|---|---|---|---|---|
| 总览 index | 20.8 → **57.6** | 68.2% → **0.5%** | 2283 → **408** ms | 0.208 → **0** |
| 第一项 head1 | 17.5 → **58.8** | 93.3% → **0.4%** | 1514 → **242** ms | 0.204 → **0** |
| 第三四项 head34 | 15.3 → **59.3** | 95.4% → **0%** | 1688 → **163** ms | 0.207 → **0** |
| 多特原文 | 15.3 → **60.0** | 97.1% → **0%** | 280 → **245** ms | 0.176 → **0** |
| 海德堡原文 | 15.7 → **60.0** | 98.3% → **0%** | 250 → **197** ms | 0.369 → **0** |

Lighthouse 性能分（移动 / 桌面）：总览 46/62 → **98/100**；第一项 51/56 → **96/100**；多特原文 99/90 → **100/100**；历史 93/90 → **98/100**。

## 📚 内容

| 页面 | 内容 |
|---|---|
| `index.html` 总览 | 五项一览、标记图例、救赎历史主线、三一神之工、救恩金链、圣约神学（含圣约历史图）、篇幅分布图、救恩论光谱表、TULIP 对照、思维导图、多角度解读、常见误解 |
| `history.html` 历史·地理 | 时代刻度、权力结构图、1559–1648 时间线、六幕故事线、Leaflet 地图（懒加载）、文化区域特征、人物、历史图像 |
| `head1/2/34/5.html` 五项教义 | 30 秒速览（三句话核心 + 条文地图 + 类型分布）、为何写 / 圣经神学 / 圣约神学、逻辑流程图、逐条精读（原文标亮 + 解析 + 应用 + 记忆钩 + 易错 + ☆已背）、易错汇总、错谬反驳、信条互参与应用 |
| `compare.html` | 维恩图、侧重热力表、总体对比、相同点、主题互参矩阵、为什么需要三份、普世信经、威斯敏斯特比较 |
| `texts-*.html` 干净阅读版 | 多特信经全文（可开关重点标亮）、三大普世信经、比利时信条 37 条、海德堡要理问答 129 问；隐藏脚注号、关键词着色、填空、遮盖背诵、朗读 |
| `memory.html` | 背诵进度、口诀与记忆钩、标记图例、59 张闪卡、18 题测验、钥匙经文、七天计划 |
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
依赖：Python 3 + `requests` + `beautifulsoup4` + `lxml` + `playwright`（Chromium，仅用于构建时把 Mermaid 流程图预渲染为静态 SVG，缓存于 `build/mm_cache.json`）。前端库（Leaflet 1.9.4 按需懒加载、Lenis 1.3 可选丝滑滚动）已放在 `vendor/`，无需联网 CDN；运行时不再加载 Mermaid。

## 🧭 版本约定

后续版本请在“版本历史”表追加一行，并使用新的 Surge / Netlify 域名：`canonsofdort-<YYYYMMDD>-v<x-y-z>-grokstudy`；旧版站点保持在线。
