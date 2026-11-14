# 🌷 CanonsOfDort-20261114-v4.0.0-GROKstudy

**主题：多特信经（Canons of Dort）深度研读 · 时间：2026-11-14（台北时间）· 版本：v4.0.0 · GROKstudy**

响应式静态学习网站：先从整本圣经与圣约神学看全局，再按**五项教义**逐条精读《多特信经》。v4 重点是**三级可折叠、可拖动改宽的本页目录**，并理顺标题层级；保留 v3.1 的滚动性能做法（默认原生滚动、视口内挂载示意图、外置流程图）。

## 🔗 在线访问（v4.0.0）

| 平台 | 链接 |
|---|---|
| GitHub Pages | https://07-je-grok-love-personal-20260928.github.io/CanonsOfDort-GROKstudy/ |
| Surge | https://canonsofdort-20261114-v4-0-0-grokstudy.surge.sh |
| Netlify | https://canonsofdort-20261114-v4-0-0-grokstudy.netlify.app |
| 源代码仓库 | https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy |

## 🏷️ 版本历史

| 版本 | 日期（台北时间） | 链接 | 更新说明 |
|---|---|---|---|
| **v4.0.0** | 2026-11-14 | [Surge](https://canonsofdort-20261114-v4-0-0-grokstudy.surge.sh) · [Netlify](https://canonsofdort-20261114-v4-0-0-grokstudy.netlify.app) · [GitHub Pages](https://07-je-grok-love-personal-20260928.github.io/CanonsOfDort-GROKstudy/) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v4.0.0) | 本页目录改为真正的三级层级（一/二/三编号，对应页面 h2/h3/h4），每一级可折叠；桌面可拖动改宽（触控板/平板亦可用），宽度写入本机；长标题自动换行而不截断。教义页「逐条精读」按类型分组，条文降为第四级标题。历史页增补代表团与会场表，地图册增补大会节奏与读图对照。目录在 360–1920 九档宽度下（含最小/最大宽度与全部展开）复查无溢出。v1–v3.1 站点与标签保留。 |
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

滚动性能以 **v3.1.0** 为基线（Playwright、4× CPU）。v4 未改回 Lenis 默认，也未把大示意图重新内联；目录为构建期嵌套列表，改宽只改 CSS 变量。完整 v3.0 → v3.1 对照表见 [v3.1.0 Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v3.1.0) 与该版 README。Lighthouse（v3.1，移动 / 桌面）：总览 97 / 100，第一项 94 / 100，多特原文 100 / 100，历史 96 / 100。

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
