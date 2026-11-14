# 🌷 CanonsOfDort-20261114-v3.0.0-GROKstudy

**主题：多特信经（Canons of Dort）深度研读 · 时间：2026-11-14（台北时间）· 版本：v3.0.0 · GROKstudy**

响应式静态学习网站：先从整本圣经与圣约神学看全局，再按**五项教义**逐条精读《多特信经》；附历史时间线、故事线、文化背景，以及可离线阅读的示意图 + 多源交互地图。v3 重点：**地图在网络不稳时仍可读、多源底图自动回退、标记与字体再细化、滚动保持流畅**。

## 🔗 在线访问（v3.0.0）

| 平台 | 链接 |
|---|---|
| GitHub Pages | https://07-je-grok-love-personal-20260928.github.io/CanonsOfDort-GROKstudy/ |
| Surge | https://canonsofdort-20261114-v3-0-0-grokstudy.surge.sh |
| Netlify | https://canonsofdort-20261114-v3-0-0-grokstudy.netlify.app |
| 源代码仓库 | https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy |

## 🏷️ 版本历史

| 版本 | 日期（台北时间） | 链接 | 更新说明 |
|---|---|---|---|
| **v3.0.0** | 2026-11-14 | [Surge](https://canonsofdort-20261114-v3-0-0-grokstudy.surge.sh) · [Netlify](https://canonsofdort-20261114-v3-0-0-grokstudy.netlify.app) · [GitHub Pages](https://07-je-grok-love-personal-20260928.github.io/CanonsOfDort-GROKstudy/) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v3.0.0) | 新增「地图册」页与历史页六幅离线手绘示意图（七省、会场情景、欧洲代表路线、两派地理、八十年战争、世界传播；动画仅用 transform/opacity，离开视口暂停）。交互地图支持 14 种底图并自动探测/回退（默认优先 Esri 与 OSM 德国/法国镜像；高德面向国内网络；能识别 OSM.org 的 403 占位图）。标记系统加强底纹与下划线间距；在 360–1920 九档宽度（含展开目录、详情、主题、图例、地图切换后）复查无溢出。v1、v2 站点与标签保留。 |
| v2.0.0 | 2026-10-23 | [Surge](https://canonsofdort-20261023-v2-0-0-grokstudy.surge.sh) · [Netlify](https://canonsofdort-20261023-v2-0-0-grokstudy.netlify.app) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v2.0.0) | 性能重构、5 套主题、统一标记系统、内容精炼与图表。详见该版 README。 |
| v1.0.0 | 2026-10-23 | [Surge](https://canonsofdort-20261023-v1-0-0-grokstudy.surge.sh) · [Netlify](https://canonsofdort-20261023-v1-0-0-grokstudy.netlify.app) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v1.0.0)（源码：`git checkout v1.0.0`） | 首个发布版。 |


## ⚡ 性能（v2 → v3）

本地 Playwright、Chromium、4× CPU 降速。布局偏移 CLS 在抽测页面上均为 **0**。

| 页面 | 1440 px 滚动帧率 | 掉帧 | TBT | 说明 |
|---|---|---|---|---|
| 总览 index | 57.6 → **58.5** fps | 0.5% → **0%** | 408 → **414** ms | 与 v2 持平，接近 60 fps |
| 第一项 head1 | 58.8 → **51.7** fps | 0.4% → 5.9% | 242 → 297 ms | 仍流畅；标记底纹略增绘制成本 |
| 第三四项 head34 | 59.3 → **57.1** fps | 0% → 0.8% | — | 滚动接近 60 fps |
| 多特原文 | 60.0 → **54.7** fps | 0% → 3.4% | 245 → 218 ms | |
| 历史 history | 55.6 → **44.9** fps | 1.7% → 7.1% | 238 → 200 ms | 新增地图入口与说明卡；完整示意图放到地图册以免拖慢本页 |
| 地图册 maps（新） | — → **37.3** fps | — | 414 ms | 六幅动画示意图 + 可见时才加载的 Leaflet；离开视口即暂停动画。手机端 390 px 约 45–57 fps |

Lighthouse 性能分（本地，移动 / 桌面）：总览 94 / 81（v2 为 98 / 100，桌面分下降主要来自主线程阻塞）；第一项 **99 / 100**；多特原文 **100 / 100**；历史 96 / 100。交互地图仅在面板进入视口或点击「加载真实地图」后初始化。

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
依赖：Python 3 + `requests` + `beautifulsoup4` + `lxml` + `playwright`（Chromium，仅用于构建时把 Mermaid 流程图预渲染为静态 SVG，缓存于 `build/mm_cache.json`）。前端库（Leaflet 1.9.4 按需懒加载、Lenis 1.3 可选丝滑滚动）已放在 `vendor/`，无需联网 CDN；运行时不再加载 Mermaid。

## 🧭 版本约定

后续版本请在“版本历史”表追加一行，并使用新的 Surge / Netlify 域名：`canonsofdort-<YYYYMMDD>-v<x-y-z>-grokstudy`；旧版站点保持在线。
