# 🌷 CanonsOfDort-20270101-v8.0.0-GROKstudy

**主题：多特信经（Canons of Dort）深度研读 · 时间：2027-01-01（UTC+8）· 版本：v8.0.0 · GROKstudy**

响应式静态学习网站（v5.0.1 为 v5.0 的性能补丁版）：先从整本圣经与圣约神学看全局，再按**五项教义**逐条精读《多特信经》。v5.0 把来源与方法说明统一移到页底，为全部经文引用加上可离线使用的和合本修订版（2010）弹窗，并补强历史地理可视化与目录/主题启动器。

## 🔗 在线访问（v8.0.0）

| 平台 | 链接 |
|---|---|
| GitHub Pages | https://07-je-grok-love-personal-20260928.github.io/CanonsOfDort-GROKstudy/ |
| Surge | https://canonsofdort-20270101-v8-0-0-grokstudy.surge.sh |
| Netlify | https://canonsofdort-20270101-v8-0-0-grokstudy.netlify.app |
| 源代码仓库 | https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy |

v1.0–v7.1.0 的标签、Release 与已冻结的 Surge / Netlify 站点均保留，互不覆盖。

## 🏷️ 版本历史

| 版本 | 日期（UTC+8） | 链接 | 更新说明 |
|---|---|---|---|
| **v8.0.0** | 2027-01-01 | [Surge](https://canonsofdort-20270101-v8-0-0-grokstudy.surge.sh) · [Netlify](https://canonsofdort-20270101-v8-0-0-grokstudy.netlify.app) · [GitHub Pages](https://07-je-grok-love-personal-20260928.github.io/CanonsOfDort-GROKstudy/) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v8.0.0) | 全面吸收海德堡 v15 与圣经总览 v20/v21 精华：① **100% 经文弹出（含单节/跨章/单章/多章标签页）+ 6 个可切换圣经来源**（本地离线 RCUV 2010 主源 + FHL RCUV/CUV/TCV/吕振中 + Bolls CUVS，全自动回退本地，565 键含 11 整章、777 处引用、0 失败、0 嵌套）；② **右上角统一设置按钮（`🎨`）**：整合 **16 套精选主题**（12 浅色 + 4 深色，默认「晨曦米白」，每钮以自身色底呈现）、**12 套语义标记体系 × 12 套独立标记配色（144 种组合 + 纯净无标）**、`linear-gradient(to bottom)` + `box-decoration-break: clone` 跨行不断裂、6 个圣经来源、字号/行距/字距/专注阅读标尺/进度条/背诵遮盖/已背重置；③ 升级词边界防拆词语义引擎（全站 3,026 处标注，CCI 逐字原文 0 篡改，0 泄漏）；右下角 2 点纵向悬浮栏轻盈若隐若现仅留 6 枚导航图标；17 页 × 8 视口 0 溢出，4× CPU 限速 56–61 fps / CLS 0，Lighthouse Performance 86–99、Best Practices 100、SEO 100、CLS 0。 |
| v7.1.0 | 2027-01-01 | [Surge](https://canonsofdort-20270101-v7-1-0-grokstudy.surge.sh) · [Netlify](https://canonsofdort-20270101-v7-1-0-grokstudy.netlify.app) · [GitHub Pages](https://07-je-grok-love-personal-20260928.github.io/CanonsOfDort-GROKstudy/) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v7.1.0) | 彻底修复顶部导航点击下拉菜单在手机端/Safari/WebKit 被 `.topbar` 的 `contain: layout style` 与 `.nav` 横向滚动裁切及移动端地址栏 `resize` 误关闭的问题：移除 `.topbar` 的 `contain: layout style`，并将展开的 `.ndd` 动态 Portal 挂载至 `document.body`（`position: fixed` + 视口防溢出定位），6 组顶栏按钮在手机 375px 与桌面 1440px Playwright 实测 100% 可点击展开/跳转/关闭；彻底移除条文框内残余的 CSS `::before`「原文 · ccifellowship.org」胶囊；对标海德堡 v15 将配色主题扩展至 **10 套精选色板 × 亮/暗（20 种主题）** 并入右下角 2 点纵向悬浮栏（5×2 整齐网格 + 图标化目录开关 `☰`）；扩展欧陆改革宗 6 类语义引擎覆盖至解析/应用/金句框（全站 3,593 处内联标记，CCI 逐字原文 0 篡改）；修复 `topics.html` 4 处嵌套经文引用（全站 0 嵌套）；17 页 × 8 视口 0 溢出，4× CPU 限速 60–61 fps / CLS 0。 |
| v7.0.0 | 2026-12-31 | [Surge](https://canonsofdort-20261231-v7-0-0-grokstudy.surge.sh) · [Netlify](https://canonsofdort-20261231-v7-0-0-grokstudy.netlify.app) · [GitHub Pages](https://07-je-grok-love-personal-20260928.github.io/CanonsOfDort-GROKstudy/) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v7.0.0) | 海德堡 v15 范式全面升级（专为《多特信经》定制）：启用手机端 6 组顶栏导航（多特 / 专题 / 背景 / 相信 / 记忆 / 资料）、精简左上角仅留 `☰` 与 `🌷` 图标并将版本徽标移至页底；首页 1.1《五项总览》聚焦 59 条正面 + 34 条错谬速查背诵，原分析全景独立为 1.2《深度分析》（`analysis.html`）；全站 17 页实现 100% 横向平铺、移除厚重顶部 Hero、内联折叠箭头、清理行内来源标签、移除海德堡 Q/A 字母徽标；重做欧陆改革宗 6 类语义引擎（3,467 处内联标记，0 字篡改 CCI 逐字原文）与 10+1 套差异明显的标记风格一键切换（`🖍️` / `M` 键）；Playwright 17 页 × 8 视口（136 组合）0 溢出，4× CPU 限速 59–63 fps，Lighthouse Performance 92–99、CLS 0。 |
| v6.0.0 | 2026-12-26 | [Surge](https://canonsofdort-20261226-v6-0-0-grokstudy.surge.sh) · [Netlify](https://canonsofdort-20261226-v6-0-0-grokstudy.netlify.app) · [GitHub Pages](https://07-je-grok-love-personal-20260928.github.io/CanonsOfDort-GROKstudy/) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v6.0.0) | 架构与排版大版本重构：参考《整本圣经》研读站重构 6 组编号下拉顶栏导航（①–⑥）、全站面包屑、侧栏目录「1级/2级/3级/全部」一键展开与分组全站索引；首页标题直入《多特信经》正文并将「怎样读本站：标记系统」移至文末；全面清理页中图例与冗赘括号并统一收归页底折叠脚注；新增《多特专题研读》（`topics.html`：普世福音呼召与宣教、圣约儿女与婴孩得救 I.17、牧养确据与防备双重极端，含 10 段 CCI 逐字原文与 50 处可点击和合本修订版 2010 经文）；全 5 套主题明暗对比度与原生 60fps 丝滑滚动深度优化（闲置机 Lighthouse Performance 93–100、CLS 0、4× CPU 限速 59–63 fps）。 |
| v5.1.0 | 2026-12-25 | [Surge](https://canonsofdort-20261225-v5-1-0-grokstudy.surge.sh) · [Netlify](https://canonsofdort-20261225-v5-1-0-grokstudy.netlify.app) · [GitHub Pages](https://07-je-grok-love-personal-20260928.github.io/CanonsOfDort-GROKstudy/) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v5.1.0) | 全面优化版（21 项高/中/低优先级建议全部落地）：8 大模块新增可切换五模式图标记忆图；34 条错谬反驳全部补齐驳斥逻辑、对应正面条文直达链接与牧养提示；新增 1610《抗辩书》五点全译文对照、抗辩派会场反应与 1619–当代传承时间线、格劳秀斯与乌滕博加特人物卡；新增全站懒加载搜索（415 条索引）与 25 词条核心术语表（`glossary.html`）；三项对比新增 6 组 CCI 逐字原文对照；记忆页升级 5 分组 35 题测验+错题回顾、4 周研读计划与小组带领提纲；重构第五项横排流程图（1858×582）、修复手机宽图可读性与点击放大、修复目录「三」字截断与海德堡手机 Q 徽标孤行、新增历史页六幅示意图缩略图、顶栏滚动箭头与手机水平时代刻度条。 |
| v5.0.1 | 2026-12-05 | [Surge](https://canonsofdort-20261205-v5-0-1-grokstudy.surge.sh) · [Netlify](https://canonsofdort-20261205-v5-0-1-grokstudy.netlify.app) · [GitHub Pages](https://07-je-grok-love-personal-20260928.github.io/CanonsOfDort-GROKstudy/) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v5.0.1) | 性能补丁：空闲机复测发现 v5.0.0 在桌面滚动时因“目录选中篇目置顶”产生累计布局位移（CLS 0.05–0.39，v4.1 为 0）。改为目录在隐藏状态下重排、再淡入，CLS 回到 0；无经文引用的页面不再预载经文库。滚动、全部展开、经文弹窗三种场景在 1440 与 390 下均约 58–60 fps。v1–v5.0.0 站点与标签保留。 |
| v5.0.0 | 2026-11-29 | [Surge](https://canonsofdort-20261129-v5-0-0-grokstudy.surge.sh) · [Netlify](https://canonsofdort-20261129-v5-0-0-grokstudy.netlify.app) · [GitHub Pages](https://07-je-grok-love-personal-20260928.github.io/CanonsOfDort-GROKstudy/) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v5.0.0) | 来源/方法说明移至页底「说明与来源」。全部经文引用可点击，弹出中文和合本修订版 2010（预载本地 JSON，离线可用）。目录编号一、/1.1，选中篇目置顶；右下角两点启动器含主题色点与导航坞。海德堡问答使用 Q/A 徽标。背诵页默认折叠脚注。新增历史「会场的三种声音」与地图「时空对照」。v1–v4.1 站点与标签保留。 |
| v4.1.0 | 2026-11-14 | [Surge](https://canonsofdort-20261114-v4-1-0-grokstudy.surge.sh) · [Netlify](https://canonsofdort-20261114-v4-1-0-grokstudy.netlify.app) · [GitHub Pages](https://07-je-grok-love-personal-20260928.github.io/CanonsOfDort-GROKstudy/) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v4.1.0) | 滚动补完：去掉长列表滚动中的渐显绘制与天空飘移动画，列表/卡片阴影改轻，原文 mark 不再使用 box-decoration-break，文章卡片加 contain 并收紧 intrinsic size，取消昂贵的 text-wrap:pretty。v1–v4.0 站点与标签保留。 |
| v4.0.0 | 2026-11-14 | [Surge](https://canonsofdort-20261114-v4-0-0-grokstudy.surge.sh) · [Netlify](https://canonsofdort-20261114-v4-0-0-grokstudy.netlify.app) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v4.0.0) | 本页目录改为真正的三级层级（一/二/三编号，对应页面 h2/h3/h4），每一级可折叠；桌面可拖动改宽（触控板/平板亦可用），宽度写入本机；长标题自动换行而不截断。教义页「逐条精读」按类型分组，条文降为第四级标题。历史页增补代表团与会场表，地图册增补大会节奏与读图对照。 |
| v3.1.0 | 2026-11-14 | [Surge](https://canonsofdort-20261114-v3-1-0-grokstudy.surge.sh) · [Netlify](https://canonsofdort-20261114-v3-1-0-grokstudy.netlify.app) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v3.1.0) | 滚动性能专版：默认原生滚动、示意图与流程图改为视口内再挂载的 WebP、去掉顶栏 backdrop-filter。Lighthouse 总览 97 / 100。 |
| v3.0.0 | 2026-11-14 | [Surge](https://canonsofdort-20261114-v3-0-0-grokstudy.surge.sh) · [Netlify](https://canonsofdort-20261114-v3-0-0-grokstudy.netlify.app) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v3.0.0) | 地图册与六幅离线示意图；14 种底图自动回退。 |
| v2.0.0 | 2026-10-23 | [Surge](https://canonsofdort-20261023-v2-0-0-grokstudy.surge.sh) · [Netlify](https://canonsofdort-20261023-v2-0-0-grokstudy.netlify.app) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v2.0.0) | 性能重构、5 套主题、统一标记系统、内容精炼与图表。 |
| v1.0.0 | 2026-10-23 | [Surge](https://canonsofdort-20261023-v1-0-0-grokstudy.surge.sh) · [Netlify](https://canonsofdort-20261023-v1-0-0-grokstudy.netlify.app) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v1.0.0)（源码：`git checkout v1.0.0`） | 首个发布版。 |

## ✨ v5.0 要点

- **说明与来源在页底：** 各页关于原文出处、教学概括、底图方法、版本与核验的说明，收入可折叠的「说明与来源」脚注，不再留在页首或正文中段。教学用的核心/重点/易错提示仍在正文。
- **经文弹窗：** 引用（如「罗 9:11-13」）可点击；桌面为玻璃风格浮层，手机为底部抽屉；再次点击、点外侧或 Esc 关闭。正文为**中文和合本修订版（2010）**，构建时从信望爱 bible.fhl.net 的 `version=rcuv`（官方名称「和合本2010」）预载到 `data/bible-rcuv.json`，离线可查。已与 1919 和合本对照：约 3:16 作「上帝爱世人…独一的儿子」，而非「神爱世人…独生子」。本版共链接 **658** 处引用、**534** 个不重复经节键，解析失败 **0**（林后 13:14 在修订版编号为 13:13，已按原文引用显示该节经文）。信经/信条原文仅包裹 `<span>`，126 段多特原文（教义页 63 + 干净阅读版 63）逐字复核通过。
- **目录与启动器：** 一级「一、」、二级「1.1」、三级「1.1.1」；选中篇目的细目置顶，其余收至一级。顶栏只保留目录与标记图例。右下角两点启动器内含后退/前进/顶/底/首页，以及五套主题色点（无主题名称选择器）。
- **背诵与问答：** 干净阅读版默认隐藏脚注号。海德堡要理问答以 Q / A 徽标显示，原文「问：」「答：」仍保留在文档中。
- **新内容：** 历史页「会场的三种声音：语言、印刷、礼仪」；地图册「时空对照：一年、两座城、一条路线」。

## 📑 目录

- **三级层级：** 一级为页面大节（中文数字 一、二、三…），二级为分组，三级为更细标题。
- **可折叠 / 可改宽 / 可隐藏：** 每一级有展开/折叠按钮；桌面可拖动改宽（200–520 px，不超过视口 70%），写入本机。顶栏目录按钮始终可见。
- **阅读焦点：** 滚动到当前节时，该一级条目移到目录顶部并展开细目，其他一级收起。
- **长标题：** 换行显示，不用省略号截断。

## ⚡ 性能

滚动测试：Playwright Chromium、**4× CPU 限速**、240 步 `scrollTo({behavior:'instant'})`；v5.0.1 另测“全部展开 `<details>`”与“连续打开/关闭 40 次经文弹窗”。jank% 为帧时长 >33.4 ms 的比例。**测量时机器空闲**：负载均值 0.3–1.7（8 核），见下表来源文件 `perf-results/` 各 JSON 的 `load` 字段。

**v5.0.0 → v5.0.1 的问题与修复**

- v5.0.0 桌面端滚动出现累计布局位移（CLS 0.05–0.39，v4.1 为 0）：来源是“当前篇目移到目录顶部”的 DOM 重排。v5.0.1 在目录隐藏（`visibility:hidden`）时重排，再淡入，CLS 回到 0。
- 经文库改为每页一个小 JSON（`data/bible/<页面>.json`，1.5–68 KB），**仅在悬停/触摸/聚焦某处引用时才下载**；无引用的页面不再加载 `bible.js` 与弹窗。完整库 `data/bible-rcuv.json` 保留作后备。此前 172 KB 的空闲预载使手机 Lighthouse 的 LCP 由 1.3 s 拖到 2.7 s（评分 96），改后恢复 98–100。
- 手机底部抽屉：先加载文字再显示，避免抽屉由 181 px 长到 600 px 的位移（CLS 0.36 → 0）。

**1440px**（fps / 掉帧 / CLS）

| 页面 | v4.1 | v5.0.0 | **v5.0.1 滚动** | v5.0.1 全部展开 | v5.0.1 经文弹窗 |
|---|---:|---:|---:|---:|---:|
| index 总览 | 60.0/0.0%/C0 | 59.7/0.0%/C0.103 | **60.0/0.0%/C0** | 60.0/0.0%/C0 | 60.0/0.0%/C0 |
| history 历史 | 58.1/0.4%/C0 | 58.8/0.4%/C0.204 | **59.0/0.4%/C0** | 59.0/0.4%/C0 | — |
| maps 地图册 | 58.2/0.9%/C0 | 59.5/0.4%/C0.058 | **59.3/0.4%/C0** | 59.0/0.4%/C0 | — |
| head1 第一项 | 59.0/0.4%/C0 | 60.0/0.0%/C0.28 | **60.0/0.0%/C0** | 59.5/0.4%/C0 | 60.0/0.0%/C0 |
| head2 第二项 | 59.8/0.0%/C0 | 60.0/0.0%/C0.159 | **60.0/0.0%/C0** | 59.8/0.4%/C0 | 60.0/0.0%/C0 |
| head34 第三四项 | 58.3/0.0%/C0 | 60.0/0.0%/C0.315 | **60.0/0.0%/C0** | 59.0/0.4%/C0 | 60.0/0.0%/C0 |
| head5 第五项 | 59.8/0.0%/C0 | 59.5/0.4%/C0.296 | **60.0/0.0%/C0** | 59.8/0.0%/C0 | 60.0/0.0%/C0 |
| compare 三项对比 | 59.3/0.6%/C0 | 60.0/0.0%/C0.093 | **60.0/0.0%/C0** | 60.0/0.0%/C0 | 59.5/0.4%/C0 |
| texts-dort 多特原文 | 59.8/0.0%/C0 | 60.0/0.0%/C0.386 | **60.0/0.0%/C0** | 60.0/0.0%/C0 | 60.0/0.0%/C0 |
| texts-creeds 普世信经 | 59.2/0.0%/C0 | 60.0/0.0%/C0.001 | **59.2/1.3%/C0** | 60.0/0.0%/C0.016 | — |
| texts-belgic 比利时信条 | 59.8/0.0%/C0 | 60.0/0.0%/C0 | **60.0/0.0%/C0** | 59.8/0.0%/C0 | 60.0/0.0%/C0 |
| texts-heidelberg 海德堡 | 60.0/0.0%/C0 | 60.0/0.0%/C0.054 | **60.0/0.0%/C0** | 60.0/0.0%/C0 | 60.0/0.0%/C0 |
| memory 记忆训练 | 59.5/0.4%/C0 | 60.0/0.0%/C0.115 | **59.8/0.0%/C0** | 60.0/0.0%/C0 | 59.8/0.0%/C0 |
| sources 来源 | 60.0/0.0%/C0 | 60.0/0.0%/C0.001 | **60.0/0.0%/C0** | 60.0/0.0%/C0 | — |

**390px**（fps / 掉帧 / CLS）

| 页面 | v4.1 | v5.0.0 | **v5.0.1 滚动** | v5.0.1 全部展开 | v5.0.1 经文弹窗 |
|---|---:|---:|---:|---:|---:|
| index 总览 | 59.5/0.0%/C0 | 60.0/0.0%/C0 | **60.0/0.0%/C0** | 60.0/0.0%/C0 | 60.0/0.0%/C0 |
| history 历史 | 58.3/0.4%/C0 | 59.3/0.4%/C0 | **59.3/0.4%/C0** | 59.3/0.4%/C0 | — |
| maps 地图册 | 59.0/0.4%/C0 | 58.1/0.8%/C0 | **59.0/0.4%/C0** | 59.3/0.4%/C0 | — |
| head1 第一项 | 59.5/0.4%/C0 | 59.0/0.0%/C0 | **59.8/0.0%/C0** | 59.8/0.0%/C0 | 60.0/0.0%/C0 |
| head2 第二项 | 59.0/0.4%/C0 | 57.6/1.3%/C0 | **59.8/0.0%/C0** | 59.8/0.0%/C0 | 60.0/0.0%/C0 |
| head34 第三四项 | 58.1/0.4%/C0 | 59.5/0.0%/C0 | **59.8/0.4%/C0** | 59.8/0.0%/C0 | 59.5/0.4%/C0 |
| head5 第五项 | 59.0/0.4%/C0 | 59.8/0.0%/C0 | **59.3/0.4%/C0** | 59.8/0.0%/C0 | 59.7/0.0%/C0 |
| compare 三项对比 | 60.0/0.0%/C0 | 60.0/0.0%/C0 | **60.0/0.0%/C0** | 60.0/0.0%/C0 | 60.0/0.0%/C0 |
| texts-dort 多特原文 | 59.5/0.0%/C0 | 58.5/0.8%/C0 | **60.0/0.0%/C0** | 59.8/0.0%/C0 | 60.0/0.0%/C0 |
| texts-creeds 普世信经 | 59.6/0.0%/C0 | 60.0/0.0%/C0 | **60.0/0.0%/C0** | 60.0/0.0%/C0.04 | — |
| texts-belgic 比利时信条 | 59.3/0.4%/C0 | 60.0/0.0%/C0 | **60.0/0.0%/C0** | 60.0/0.0%/C0 | 60.0/0.0%/C0 |
| texts-heidelberg 海德堡 | 60.0/0.0%/C0 | 60.0/0.0%/C0 | **60.0/0.0%/C0** | 60.0/0.0%/C0 | 60.0/0.0%/C0 |
| memory 记忆训练 | 60.0/0.0%/C0 | 60.0/0.0%/C0 | **60.0/0.0%/C0** | 60.0/0.0%/C0 | 59.8/0.0%/C0 |
| sources 来源 | 60.0/0.0%/C0 | 60.0/0.0%/C0 | **60.0/0.0%/C0** | 60.0/0.0%/C0 | — |

没有页面低于 58 fps；最低为滚动 59.0（1440 history）、全部展开 59.0、弹窗 59.5。“全部展开”里 texts-creeds 的 CLS 0.016–0.04 来自测试脚本主动展开 `<details>`，不是滚动位移。

Lighthouse 性能分（本地，移动 / 桌面）：总览 100 / 100，第一项 99 / 100，第三四项 98 / 100，多特原文 99 / 100，海德堡 100 / 100，历史 93 / 100（v4.1：96 / 100，其首屏大图与地图样式较重，LCP 3.0 s）；所有页面 CLS 0。

## 📚 内容

| 页面 | 内容 |
|---|---|
| `index.html` 总览 | 五项一览、标记图例、救赎历史主线、三一神之工、救恩金链、圣约神学、篇幅分布、救恩论光谱、TULIP 对照、思维导图、多角度解读 |
| `history.html` 历史·地理 | 时代刻度、权力结构、时间线、六幕故事、六幅离线示意图、多源交互地图、文化区域、会场的三种声音（语言·印刷·礼仪）、人物与图像 |
| `maps.html` 地图册 | 读图口诀、六幅示意图详解、同一主题的真实地图（场景切换 + 14 种底图 + 自动回退）、时空对照 |
| `head1/2/34/5.html` 五项教义 | 30 秒速览、圣经/圣约视角、流程图、逐条精读（原文标亮 + 解析 + 应用 + 记忆钩 + 易错 + ☆已背）、易错汇总、错谬反驳 |
| `compare.html` 三项对比 | 维恩图、侧重热力表、三项对比、主题互参、为什么需要三份、普世信经、威斯敏斯特比较（仅作参考） |
| `texts-*.html` 干净阅读版 | 多特、三大普世信经、比利时信条、海德堡要理问答；标亮/着色/填空/遮盖/朗读；默认隐藏脚注号 |
| `memory.html` | 背诵进度、口诀、图例、闪卡、测验、经文、七天计划 |
| `sources.html` | 参考网站、引用原则、图像授权、版本记录 |

## 🗺️ 地图底图

默认会自动探测并选用第一个可用源。示意图始终可离线阅读，不依赖底图。方法说明见各页底部「说明与来源」。

**测试可用（2026-11-14，构建环境）：** Esri 地形/街道/卫星/浅灰/国家地理；OSM 德国、OSM 法国、OSM 人道图层、CyclOSM、OpenTopoMap、ÖPNVKarte；高德标准（国内）；高德卫星（可达但偶有超时，已纳入自动回退）。

**不作为默认 / 未采用：** OpenStreetMap.org 官方在本构建网络返回 HTTP 200 但内容是 403 占位图（部分家庭网络仍可用，故保留为选项并会识别占位图）；CARTO、Stadia、Stamen、Wikimedia、天地图、MapTiler 需密钥或失败。

Leaflet 1.9.4 已放在 `vendor/`，运行时不依赖 CDN。

## 📌 原文与经文来源

所有信经/信条原文逐字抓取自 **https://ccifellowship.org**（基督教华人网络团契 · 敬拜手册），未作改写；并与《中国改革宗教会敬拜手册》（2015）PDF 抽样对照。讲解部分为 GROKstudy 原创研读笔记（欧陆改革宗立场）。

经文弹窗使用**中文和合本修订版（2010）**，数据来自信望爱圣经工具 [bible.fhl.net](https://bible.fhl.net/json/) 的 `rcuv` 版本（官方名称「和合本2010」）；版权属香港圣经公会。本站仅预载实际引用的经节。

## 🛠️ 开发与重新部署

```bash
# 1) 可选：重新抓取原文（输出到 build/data/）
cd build && python3 crawl.py dort && python3 crawl.py creeds && python3 crawl.py belgic && python3 crawl.py heidelberg && python3 hc.py
# 2) 生成全部页面与经文库（输出到仓库根目录）
./build_all.sh && cd ..
# 3) 部署
git add -A && git commit -m "update" && git push            # GitHub Pages 自动更新（main 分支根目录）
surge . canonsofdort-<日期>-v<版本>-grokstudy.surge.sh       # Surge
netlify deploy --prod --dir . --site <site-id>               # Netlify
```
依赖：Python 3 + `requests` + `beautifulsoup4` + `lxml` + `playwright`（Chromium，构建时把 Mermaid 流程图预渲染并栅格化为 `img/mm/` 下的 2× WebP，示意图栅格化为 `img/sch/`；缓存于 `build/mm_cache.json` 与 `*_meta.json`）。前端库（Leaflet 1.9.4 按需懒加载、Lenis 1.3 可选丝滑滚动）已放在 `vendor/`，无需联网 CDN；运行时不再加载 Mermaid。默认使用浏览器原生滚动。经文库构建还需本地 RCUV 章节缓存或可访问的 FHL `version=rcuv` 接口。

## 🧭 版本约定

后续版本请在“版本历史”表追加一行，并使用新的 Surge / Netlify 域名：`canonsofdort-<YYYYMMDD>-v<x-y-z>-grokstudy`；旧版站点保持在线。
