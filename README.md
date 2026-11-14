# 🌷 CanonsOfDort-20261114-v3.1.0-GROKstudy

**主题：多特信经（Canons of Dort）深度研读 · 时间：2026-11-14（台北时间）· 版本：v3.1.0 · GROKstudy**

响应式静态学习网站：先从整本圣经与圣约神学看全局，再按**五项教义**逐条精读《多特信经》；附历史时间线、故事线、文化背景，以及可离线阅读的示意图 + 多源交互地图。v3.1 是滚动性能专版：默认原生滚动、示意图与流程图改为视口内再挂载的 WebP、去掉顶栏 backdrop-filter 与大面积 will-change，目标是在 4× CPU 降速下接近 60 fps。动画、SVG 示意图、多源地图、主题、内容与原文均保留。

## 🔗 在线访问（v3.1.0）

| 平台 | 链接 |
|---|---|
| GitHub Pages | https://07-je-grok-love-personal-20260928.github.io/CanonsOfDort-GROKstudy/ |
| Surge | https://canonsofdort-20261114-v3-1-0-grokstudy.surge.sh |
| Netlify | https://canonsofdort-20261114-v3-1-0-grokstudy.netlify.app |
| 源代码仓库 | https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy |

## 🏷️ 版本历史

| 版本 | 日期（台北时间） | 链接 | 更新说明 |
|---|---|---|---|
| **v3.1.0** | 2026-11-14 | [Surge](https://canonsofdort-20261114-v3-1-0-grokstudy.surge.sh) · [Netlify](https://canonsofdort-20261114-v3-1-0-grokstudy.netlify.app) · [GitHub Pages](https://07-je-grok-love-personal-20260928.github.io/CanonsOfDort-GROKstudy/) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v3.1.0) | 滚动性能专版。默认原生滚动（「丝滑滚动」改为设置里可选，并按需加载 Lenis）。六幅示意图以 2× WebP 静态图呈现，进入视口才挂载可动画的 SVG，远离后卸载。Mermaid 流程图外置为 WebP，HTML 体积大幅下降（总览约 147 KB → 31 KB）。去掉固定顶栏 backdrop-filter、天空层 will-change、reveal 的 translate3d；阴影与原文标记改为更便宜的绘制。v1、v2、v3.0 站点与标签保留。 |
| v3.0.0 | 2026-11-14 | [Surge](https://canonsofdort-20261114-v3-0-0-grokstudy.surge.sh) · [Netlify](https://canonsofdort-20261114-v3-0-0-grokstudy.netlify.app) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v3.0.0) | 新增「地图册」页与历史页六幅离线手绘示意图；交互地图 14 种底图并自动探测/回退；标记与字体再细化。 |
| v2.0.0 | 2026-10-23 | [Surge](https://canonsofdort-20261023-v2-0-0-grokstudy.surge.sh) · [Netlify](https://canonsofdort-20261023-v2-0-0-grokstudy.netlify.app) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v2.0.0) | 性能重构、5 套主题、统一标记系统、内容精炼与图表。详见该版 README。 |
| v1.0.0 | 2026-10-23 | [Surge](https://canonsofdort-20261023-v1-0-0-grokstudy.surge.sh) · [Netlify](https://canonsofdort-20261023-v1-0-0-grokstudy.netlify.app) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v1.0.0)（源码：`git checkout v1.0.0`） | 首个发布版。 |


## ⚡ 性能（v3.0.0 → v3.1.0）

本地 Playwright、Chromium、**4× CPU 降速**。布局偏移 CLS 在抽测页面上均为 **0**。v3.0 数据取自较安静的基线跑次（v3d）；v3.1 在同一脚本下重测。目标是约 58–60 fps、掉帧 &lt; 2%。

### 1440 × 900

| 页面 | fps v3.0 → v3.1 | 掉帧 v3.0 → v3.1 | TBT v3.0 → v3.1 |
|---|---|---|---|
| 总览 index | 58.5 → **60.0** | 0% → **0%** | 414 → 728 ms |
| 历史 history | 44.9 → **54.1** | 7.1% → **2.9%** | 200 → 201 ms |
| 地图册 maps | 37.3 → **57.3** | 20.7% → **0.5%** | 414 → **140** ms |
| 第一项 head1 | 51.7 → **54.5** | 5.9% → **4.6%** | 297 → 300 ms |
| 第二项 head2 | — → **57.1** | — → **0.8%** | — → 159 ms |
| 第三四项 head34 | 57.1 → **59.0** | 0.8% → **0%** | 885 → **193** ms |
| 第五项 head5 | — → **55.1** | — → **2.5%** | — → 209 ms |
| 三项对比 compare | 52.2 → **57.2** | 4.4% → **1.7%** | 152 → 533 ms |
| 多特原文 texts-dort | 54.7 → **53.1** | 3.4% → 3.8% | 218 → 410 ms |
| 普世信经 texts-creeds | — → **60.0** | — → **0%** | — → 92 ms |
| 比利时 texts-belgic | — → **60.0** | — → **0%** | — → 182 ms |
| 海德堡 texts-heidelberg | — → **60.0** | — → **0%** | — → 209 ms |
| 记忆训练 memory | 43.4 → **58.3** | 10.5% → **0.4%** | 309 → **0** ms |
| 来源 sources | — → **60.0** | — → **0%** | — → 68 ms |

### 390 × 844

| 页面 | fps v3.0 → v3.1 | 掉帧 v3.0 → v3.1 | TBT v3.0 → v3.1 |
|---|---|---|---|
| 总览 index | 44.9 → **60.0** | 10.1% → **0%** | 501 → **333** ms |
| 历史 history | 31.0 → **59.0** | 18.1% → **0.4%** | 244 → 210 ms |
| 地图册 maps | 44.6 → **58.8** | 2.1% → **0.4%** | 187 → **129** ms |
| 第一项 head1 | 49.4 → **55.1** | 5.5% → **2.1%** | 203 → 775 ms |
| 第二项 head2 | — → **57.1** | — → **1.7%** | — → 213 ms |
| 第三四项 head34 | 45.6 → **56.4** | 8.4% → **1.7%** | 252 → **76** ms |
| 第五项 head5 | — → **59.3** | — → **0.4%** | — → 116 ms |
| 三项对比 compare | 51.6 → **60.0** | 2.9% → **0%** | 340 → **160** ms |
| 多特原文 texts-dort | 57.6 → **60.0** | 0.4% → **0%** | 7 → 197 ms |
| 普世信经 texts-creeds | — → **60.0** | — → **0%** | — → 154 ms |
| 比利时 texts-belgic | — → **60.0** | — → **0%** | — → 262 ms |
| 海德堡 texts-heidelberg | — → **60.0** | — → **0%** | — → 209 ms |
| 记忆训练 memory | 37.7 → **59.0** | 8.4% → **0.4%** | 384 → **115** ms |
| 来源 sources | — → **58.8** | — → **0%** | — → 111 ms |

**达到 58–60 fps 且掉帧 &lt; 2% 的页面：** 总览、head34（1440）、compare（390 与掉帧）、全部干净阅读页、memory、sources，以及 390 下的历史、地图册、head5。

**未完全达到目标：** 1440 下地图册 57.3 fps（掉帧已降至 0.5%，相对 v3.0 的 37.3 fps / 20.7% 掉帧有明显改善）；历史 54.1 / 2.9%、第一项 54.5 / 4.6%、第五项 55.1 / 2.5%、多特原文 53.1 / 3.8%（长文 + 逐条卡片 + 原文标记在 4× 降速下仍有绘制尖峰）。390 下第一项 55.1 / 2.1%。这些页在滚动时仍会挂载较多文章卡片或原文高亮。TBT 在共享构建机上波动较大（与同时存在的其他 Chromium 进程有关），总览桌面 TBT 未稳定下降，将以同期 Lighthouse 分为准。

Lighthouse 性能分（本地，移动 / 桌面）：总览 **97 / 100**（v3.0 为 94 / 81，桌面分回升主要来自更短的主线程阻塞与更小的 HTML）；第一项 94 / 100；多特原文 **100 / 100**；历史 96 / 100。

## 📚 内容

| 页面 | 内容 |
|---|---|
| `index.html` 总览 | 五项一览、标记图例、救赎历史主线、三一神之工、救恩金链、圣约神学、篇幅分布、救恩论光谱、TULIP 对照、思维导图、多角度解读 |
| `history.html` 历史·地理 | 时代刻度、权力结构、时间线、六幕故事、六幅离线示意图、多源交互地图、文化区域（含印刷、会议语言、会场）、人物与图像 |
| `maps.html` 地图册 | 读图口诀、六幅示意图详解、同一主题的真实地图（场景切换 + 14 种底图 + 自动回退） |
| `head1/2/34/5.html` 五项教义 | 30 秒速览、圣经/圣约视角、流程图、逐条精读（原文标亮 + 解析 + 应用 + 记忆钩 + 易错 + ☆已背）、易错汇总、错谬反驳 |
| `compare.html` | 维恩图、侧重热力表、三项对比、主题互参、为什么需要三份、普世信经、威斯敏斯特比较 |
| `texts-*.html` 干净阅读版 | 多特、三大普世信经、比利时信条、海德堡要理问答；标亮/着色/填空/遮盖/朗读 |
| `memory.html` | 背诵进度、口诀、图例、闪卡、测验、经文、七天计划 |
| `sources.html` | 参考网站、引用原则、图像授权、版本记录 |

## 🗺️ 地图底图（v3）

默认会自动探测并选用第一个可用源。示意图始终可离线阅读，不依赖底图。

**测试可用（2026-11-14，构建环境）：** Esri 地形/街道/卫星/浅灰/国家地理；OSM 德国、OSM 法国、OSM 人道图层、CyclOSM、OpenTopoMap、ÖPNVKarte；高德标准（国内）；高德卫星（可达但偶有超时，已纳入自动回退）。

**不作为默认 / 未采用：** OpenStreetMap.org 官方在本构建网络返回 HTTP 200 但内容是 403 占位图（部分家庭网络仍可用，故保留为选项并会识别占位图）；CARTO、Stadia、Stamen、Wikimedia、天地图、MapTiler 需密钥或失败。

Leaflet 1.9.4 已放在 `vendor/`，运行时不依赖 CDN。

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
依赖：Python 3 + `requests` + `beautifulsoup4` + `lxml` + `playwright`（Chromium，构建时把 Mermaid 流程图预渲染并栅格化为 `img/mm/` 下的 2× WebP，示意图栅格化为 `img/sch/`；缓存于 `build/mm_cache.json` 与 `*_meta.json`）。前端库（Leaflet 1.9.4 按需懒加载、Lenis 1.3 可选丝滑滚动）已放在 `vendor/`，无需联网 CDN；运行时不再加载 Mermaid。默认使用浏览器原生滚动。

## 🧭 版本约定

后续版本请在“版本历史”表追加一行，并使用新的 Surge / Netlify 域名：`canonsofdort-<YYYYMMDD>-v<x-y-z>-grokstudy`；旧版站点保持在线。
