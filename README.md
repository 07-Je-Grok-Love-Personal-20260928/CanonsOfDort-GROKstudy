# 🌷 CanonsOfDort-20261114-v4.1.0-GROKstudy

**主题：多特信经（Canons of Dort）深度研读 · 时间：2026-11-14（台北时间）· 版本：v4.1.0 · GROKstudy**

响应式静态学习网站：先从整本圣经与圣约神学看全局，再按**五项教义**逐条精读《多特信经》。v4.1 在保留 v4 三级可折叠、可拖动改宽目录的前提下，补完长文章页的滚动性能（目标约 58–60 fps、掉帧 &lt;2%）。

## 🔗 在线访问（v4.1.0）

| 平台 | 链接 |
|---|---|
| GitHub Pages | https://07-je-grok-love-personal-20260928.github.io/CanonsOfDort-GROKstudy/ |
| Surge | https://canonsofdort-20261114-v4-1-0-grokstudy.surge.sh |
| Netlify | https://canonsofdort-20261114-v4-1-0-grokstudy.netlify.app |
| 源代码仓库 | https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy |

## 🏷️ 版本历史

| 版本 | 日期（台北时间） | 链接 | 更新说明 |
|---|---|---|---|
| **v4.1.0** | 2026-11-14 | [Surge](https://canonsofdort-20261114-v4-1-0-grokstudy.surge.sh) · [Netlify](https://canonsofdort-20261114-v4-1-0-grokstudy.netlify.app) · [GitHub Pages](https://07-je-grok-love-personal-20260928.github.io/CanonsOfDort-GROKstudy/) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v4.1.0) | 滚动补完：去掉长列表滚动中的渐显绘制与天空飘移动画，列表/卡片阴影改轻，原文 mark 不再使用 box-decoration-break，文章卡片加 contain 并收紧 intrinsic size，取消昂贵的 text-wrap:pretty。v1–v4.0 站点与标签保留。 |
| v4.0.0 | 2026-11-14 | [Surge](https://canonsofdort-20261114-v4-0-0-grokstudy.surge.sh) · [Netlify](https://canonsofdort-20261114-v4-0-0-grokstudy.netlify.app) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v4.0.0) | 本页目录改为真正的三级层级（一/二/三编号，对应页面 h2/h3/h4），每一级可折叠；桌面可拖动改宽（触控板/平板亦可用），宽度写入本机；长标题自动换行而不截断。教义页「逐条精读」按类型分组，条文降为第四级标题。历史页增补代表团与会场表，地图册增补大会节奏与读图对照。 |
| v3.1.0 | 2026-11-14 | [Surge](https://canonsofdort-20261114-v3-1-0-grokstudy.surge.sh) · [Netlify](https://canonsofdort-20261114-v3-1-0-grokstudy.netlify.app) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v3.1.0) | 滚动性能专版：默认原生滚动、示意图与流程图改为视口内再挂载的 WebP、去掉顶栏 backdrop-filter。Lighthouse 总览 97 / 100。 |
| v3.0.0 | 2026-11-14 | [Surge](https://canonsofdort-20261114-v3-0-0-grokstudy.surge.sh) · [Netlify](https://canonsofdort-20261114-v3-0-0-grokstudy.netlify.app) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v3.0.0) | 地图册与六幅离线示意图；14 种底图自动回退。 |
| v2.0.0 | 2026-10-23 | [Surge](https://canonsofdort-20261023-v2-0-0-grokstudy.surge.sh) · [Netlify](https://canonsofdort-20261023-v2-0-0-grokstudy.netlify.app) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v2.0.0) | 性能重构、5 套主题、统一标记系统、内容精炼与图表。 |
| v1.0.0 | 2026-10-23 | [Surge](https://canonsofdort-20261023-v1-0-0-grokstudy.surge.sh) · [Netlify](https://canonsofdort-20261023-v1-0-0-grokstudy.netlify.app) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v1.0.0)（源码：`git checkout v1.0.0`） | 首个发布版。 |

## 📑 目录（v4）

- **三级层级：** 一级为页面大节（中文数字 一、二、三…），二级为分组（如「教义界定」「正面条文」），三级为具体条文。无更细标题的页面自然只有一、二级。
- **可折叠：** 每一级有展开/折叠按钮；滚动到当前节时会自动展开祖先并高亮。
- **可改宽：** 目录右侧拖动手柄（指针与触控），键盘左右方向键亦可；宽度限制 200–520 px（且不超过视口 70%），保存在 `localStorage`。目录仍可隐藏。
- **长标题：** 换行显示，不用省略号截断。

## ⚡ 性能

滚动测试：Playwright Chromium、4× CPU 限速、240 步 `scrollTo({behavior:'instant'})`，视口 1440×900 与 390×844。jank% 为帧时长 &gt;33.4 ms 的比例。对照基线是官方 **v3.1.0**（v4.0.0 当时无干净的全表测量）。**加粗**为本次重点页。

| 页面 | v3.1 1440 fps / 掉帧 | **v4.1 1440** | v3.1 390 | **v4.1 390** |
|---|---:|---:|---:|---:|
| index 总览 | 60.0 / 0% | 60.0 / 0% | 60.0 / 0% | 59.5 / 0% |
| **history 历史** | 54.1 / 2.9% | **58.1 / 0.4%** | 59.0 / 0.4% | **58.3 / 0.4%** |
| maps 地图册 | 57.3 / 0.5% | 58.2 / 0.9% | 58.8 / 0.4% | 59.0 / 0.4% |
| **head1 第一项** | 54.5 / 4.6% | **59.0 / 0.4%** | 55.1 / 2.1% | **59.5 / 0.4%** |
| head2 第二项 | 57.1 / 0.8% | 59.8 / 0% | 57.1 / 1.7% | 59.0 / 0.4% |
| head34 第三四项 | 59.0 / 0% | 58.3 / 0% | 56.4 / 1.7% | 58.1 / 0.4% |
| **head5 第五项** | 55.1 / 2.5% | **59.8 / 0%** | 59.3 / 0.4% | **59.0 / 0.4%** |
| compare 三项对比 | 57.2 / 1.7% | 59.3 / 0.6% | 60.0 / 0% | 60.0 / 0% |
| **texts-dort 多特原文** | 53.1 / 3.8% | **59.8 / 0%** | 60.0 / 0% | **59.5 / 0%** |
| texts-creeds 普世信经 | 60.0 / 0% | 59.2 / 0% | 60.0 / 0% | 59.6 / 0% |
| texts-belgic 比利时信条 | 60.0 / 0% | 59.8 / 0% | 60.0 / 0% | 59.3 / 0.4% |
| texts-heidelberg 海德堡 | 60.0 / 0% | 60.0 / 0% | 60.0 / 0% | 60.0 / 0% |
| memory 记忆训练 | 58.3 / 0.4% | 59.5 / 0.4% | 59.0 / 0.4% | 60.0 / 0% |
| sources 来源 | 60.0 / 0% | 60.0 / 0% | 58.8 / 0% | 60.0 / 0% |

四项重点页均达到约 58–60 fps、掉帧 &lt;2%。其余页面保持在同一区间，无明显回退。布局矩阵（360–1920，九档宽度，目录最小/最大宽，全部展开）0 溢出。

Lighthouse 性能分（本地，移动 / 桌面）：总览 100 / 100，第一项 100 / 100，多特原文 99 / 100，历史 96 / 100。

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
