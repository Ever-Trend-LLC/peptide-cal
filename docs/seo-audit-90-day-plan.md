# SEO 审计与 90 天计划

目标站：https://peptidecalculatorpro.org
审计日期：2026-12-10
计划周期：2026-12-10 → 2027-03-10

本文件记录站内 SEO 审计结论和 90 天执行计划。外链执行细节见 [backlink-plan.md](backlink-plan.md)，这里只列节奏和目标。

---

## 1. 结论

技术底子干净，短板在三处：权重（外链）、可信度信号、关键词覆盖面。90 天的重点是：按肽种类铺页，建立可信度，换一批真实外链。技术修复只占前两周，已大部分完成。

## 2. 审计范围与数据缺口

- 抓取了 sitemap 中全部 31 个 URL 的线上版本，逐页检查 title、description、canonical、H1、字数、结构化数据、内外链、图片和响应头。
- **Search Console 未接入**：没有收录、展示、排名词的基线。第一优先级是补上。
- **站内无流量统计**：pvuv 连接的是另一个站，本站数据不可用。
- `site:` 查询未返回本站页面。该搜索工具不等于 Google，只说明需要在 GSC 里核实收录。

## 3. 做得好的地方

- 31 个页面全部 200，title 和 description 无重复，canonical 自指，每页一个 H1。
- http→https、www→裸域、无斜杠→有斜杠的跳转都正确；404 返回真 404 并带 noindex。
- 页面轻：HTML 8–48 KB，CSS 约 3 KB，JS 约 9 KB；图片都有 alt 和尺寸；带版本号的 CSS/JS 是一年 immutable 缓存。
- 计算器页有 WebApplication + FAQPage + BreadcrumbList 结构化数据。

## 4. 问题清单

| # | 问题 | 证据 | 状态 |
|---|---|---|---|
| 1 | 权重差距大 | “peptide calculator” 结果被 Bachem、Pearson、App Store 占据；“reconstitution calculator” 是 Rite Aid、bodybuilding.com 和垂直站。本站外链主要是 launch 目录 | 进行中（见 backlink-plan） |
| 2 | 可信度信号弱 | 作者只标 Organization，没有署名作者或审核人；About 仅 286 词 | 部分完成：Contact 页已上线 |
| 3 | 关键词覆盖窄 | 具体肽的页面只有 retatrutide、tirzepatide、KLOW；竞品按“肽 × 瓶规格”成批铺页 | 待做（第 5–8 周） |
| 4 | 关键词内耗 | 两篇博客标题以 “Peptide Calculator:” 开头，与首页抢词；tirzepatide 计算器与剂量表、BAC water 计算器与两篇 BAC 博客、property/MW/net charge 三页主题重叠 | 待做（第 3–4 周） |
| 5 | 博客内链少 | 5 篇博客各只有 2–5 个入链，其他页面靠导航有 31 个；计算器正文不链到对应指南 | 待做（第 3–4 周） |
| 6 | 首页 21 个目录徽章外链 | 全部 followed，形似互换链接 | **已完成**：首页留 4 个，其余移到 /partners/ |
| 7 | 11-30 上线的 6 个新页缺结构化数据 | 无 FAQPage / WebApplication | **已完成** |
| 8 | 薄页面 | reconstitution chart 451 词，semaglutide chart 502，mg-to-mL 564，tirzepatide chart 571 | 待做（第 3–4 周） |
| 9 | 分享图缺失 | 31 页中 25 页无 og:image，twitter card 为 summary | **已完成**：全站 og:image + summary_large_image |
| 10 | 主题跑偏 | TDEE、Vitamin D IU→mcg、通用 molarity 竞争极强，与肽主题关系弱 | 决定：保留不投入 |
| 11 | 小项 | /favicon.ico 404；/index.html 与 / 重复；SearchAction 声明了不存在的站内搜索 | **已完成** |
| 12 | HTML 不走边缘缓存 | HTML 为 no-cache，Cloudflare 状态 DYNAMIC，TTFB 约 1.7 秒 | 待做：需在 Cloudflare 后台加缓存规则 |
| 13 | medicalReviewer 标记 | 多数页面声明由 “Medical Review Team” 审核 | 待确认：无真实团队则删除 |

姊妹站 peptide-calculator.uk：www 301 到裸域，但 canonical 和 robots 里的 sitemap 都指向 www，互相矛盾。两站抢同一主词，需要定位分工。

## 5. 已完成（2026-12-10）

| 提交 | 内容 |
|---|---|
| c1adcdb | 6 个新页补 FAQPage；tirzepatide、IU→mcg 补 WebApplication；全站 og:image（`scripts/social_images.py` 生成）；首页徽章 21→4，全量移到 /partners/；去掉 SearchAction；sameAs 只保留本产品收录页；新增 /favicon.ico；/index.html 301 到目录 URL |
| 8ad0eaa | 新增 /contact/（support@peptidecalculatorpro.org），页脚与 About 链入，Organization 加 email 和 ContactPoint |

部署后已线上核对。注意：Cloudflare 开启了邮箱地址混淆，页面源码中的邮箱会被改写，浏览器端由脚本还原，结构化数据不受影响。

## 6. 90 天计划

### 第 1–2 周（12-10 → 12-24）：基线与技术债

- [ ] 接通 GSC 和 Bing Webmaster，重新提交 sitemap，导出收录与查询词基线
- [ ] 给本站装流量统计
- [x] 新页面补结构化数据
- [x] 全站 og:image
- [x] 首页徽章移到 /partners/
- [x] favicon.ico、/index.html 跳转
- [x] Contact 页
- [ ] Cloudflare 为 HTML 加边缘短缓存
- [ ] About 扩写：谁在维护、公式如何校验（需维护者信息）
- [ ] 确认或删除 medicalReviewer 标记
- [ ] 观察目录站是否因徽章移走而下架，掉了就把域名加回 `build.py` 的 `HOME_BADGES`

### 第 3–4 周（12-24 → 01-07）：可信度与去内耗

- [ ] 每页加可见的作者 / 审核人 / 最后更新日期；schema 的 author 改为具体的人
- [ ] 两篇博客去掉 “Peptide Calculator:” 前缀，改为问题式标题
- [ ] 明确重叠页面的主词分工：计算器页吃 “calculator”，chart 页吃 “chart / table”，博客吃 “how / what”
- [ ] 每个计算器正文加 2–3 个到对应指南的上下文链接，博客反向链回计算器
- [ ] 4 个薄页面扩到 900 词以上，加可复制的表格和算例

### 第 5–8 周（01-07 → 02-04）：按肽种类扩页

- [ ] 在 `build.py` 里做肽页模板：常见瓶规格预设、常见加水量、算例表、FAQ
- [ ] 首批 10–12 个：BPC-157、TB-500、semaglutide、CJC-1295/ipamorelin、sermorelin、tesamorelin、GHK-Cu、NAD+、AOD-9604、MOTS-c、PT-141、melanotan II。上线顺序以 GSC 实际展示词为准（这份清单是根据竞品推断的，没有搜索量数据支撑）
- [ ] 每页必须有独有内容（该肽的常见规格、独立算例），避免被判为模板页
- [ ] 配套 4–6 篇指南：U-100 刻度怎么读、mcg 与 units 换算、复溶后保存、常见算错情形
- [ ] 新增 hub 页“按肽查计算器”，首页和导航链入

### 第 9–12 周（02-04 → 03-10）：外链与复盘

- [ ] 2 个可被引用的资产：可打印的复溶对照表 PDF、可嵌入的计算器小组件（带回链）
- [ ] 定向外联：肽类科普博客、健身和减重社区资源页、Substack 作者；论坛只做有用的回答（执行细节见 backlink-plan）
- [ ] GSC 复盘：排名 8–20 的词对应页面优先加强；有展示没点击的页面重写 title；60 天无展示的页面合并或下线

## 7. 90 天目标（拿到 GSC 基线后校准）

- 全部页面被收录，页面数从 32 增到 50 左右
- 肽种类长尾词开始有稳定展示，5–10 个词进入前 20
- 新增 10–15 个来自相关站点的自然外链（不计目录站）

## 8. 风险

- **合规**：retatrutide 尚未获批，FDA 对“研究用途”标签产品有过警示。页面只做换算、不给剂量建议，新铺的肽种类页要守住这条线。
- **头部词**：“peptide calculator” 90 天内大概率进不了首页，计划押的是长尾。
- **目录站下架**：徽章移出首页后，部分目录可能复检下架收录。

## 9. 参考的竞品页面

- [Bachem Peptide Calculator](https://www.bachem.com/knowledge-center/peptide-calculator)
- [Rite Aid Peptide Dosage Calculator](https://riteaid.com/tools/peptide-dosage-calculator)
- [bodybuilding.com Peptide Dosage Calculator](https://shop.bodybuilding.com/blogs/tools-and-calculators/peptide-dosage-calculator)
- [Peptide Protocol Wiki dosing calculator](https://www.peptideprotocolwiki.com/tools/dosing-calculator)
- [PeptideDeck reconstitution calculator](https://www.peptidedeck.com/tools/reconstitution-calculator)
- [glp3planner retatrutide vial reference](https://glp3planner.com/resources/retatrutide-10mg-dosage-chart)
