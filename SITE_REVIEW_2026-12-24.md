# 网站重新审视：2026-12-24

审查对象：`https://keychain-preview.pages.dev/` 当前部署及 `dist/` 产物。  
范围：信息架构、信任、询盘路径、产品内容、SEO 上线准备、可访问性、性能。  
结论是产品/运营审计，不是法律意见。

## 一句话判断

**视觉、技术底座和内容研究已经超过“新手站”的水平；真正拖后腿的是“可信度”和“能不能收到询盘”。** 现在它像一个完成度很高的预览作品集，还不像一个能让陌生 B2B 买家放心留资料的真实供应商网站。

## 做得已经好的地方

- 124 个构建页面：99 个产品、10 篇 buyer guides、4 篇 research reports，另有分类、服务、About、询盘、hub 等。
- 全站有一个明确的编辑设计和一致的视觉系统；不是模板感很强的批量站。
- 当前全部 124 个页面：**一个 H1、唯一 title、唯一 meta description、所有内部链接有目标**；没有重复标题。
- 10 篇指南与 4 篇研究报告都有明确读者任务、目录、内部链接、CTA 和参考文献，属于真正的信息资产。
- 技术性能很轻：主页传输约 **455 KB**（主要是图片），CSS 约 28 KB，无外部 JS 包；产品页总资源约 400–620 KB。
- 自动检查的 390/1440 页面均无页面横向溢出、无坏图、无 JS 页面错误、目录锚点全部存在。
- 已有 skip link、图片 alt、表单 label、可聚焦控件；axe 只发现一个系统性问题（颜色对比度）。

这些不要推翻。下一步应该把力量放在下面几个缺口。

## P0：上线和询盘之前的硬阻塞

### 1. 表单还是“演示 UI”，没有任何真实联系方式

`/request-a-quote/` 提交后不会发送；文案也明确写着 “Preview only … nothing was sent.” 全站没有 `mailto:`、电话、WhatsApp、微信或真实邮箱。

这意味着：

- SEO 即使带来访客，也收不到询盘；
- 询盘页的“preview note”、底部“Preview does not send or store”会直接打断商业信任；
- 无法验证关键词、落地页或任何转化率。

**先做：** 定一个真实收件箱/CRM，接通表单；准备自动回执和失败兜底；至少在 About、Footer、询盘页给出真实联系渠道。没有这一步，其他增长工作都是未闭环的。

### 2. 全站 noindex、robots 禁止抓取、sitemap 404——作为 preview 正确，但不能当 SEO 测试站

当前：

- 124 页全部 `noindex, nofollow`；
- `robots.txt` 为 `Disallow: /`；
- sitemap 返回 404；
- canonical 不输出。

我另外跑了一次 `PUBLIC_NOINDEX=false + SITE_URL` 的 production-mode 构建：sitemap 能生成 **123 个 URL**，robots allow，canonical 出现；开这个开关的代码是好的。

**但有两个上线陷阱：**

1. 设置 indexable 后，**Header 的 “Preview build”、Footer 的 “working title for preview / Preview build — not indexed”、About 的 “preview range”、分类页 meta description 的 “current English preview” 都还在**——这些是静态写死的，不会随 `PUBLIC_NOINDEX` 自动消失。
2. 最后一次实际部署的构建产物没有带入 `SITE_URL`：产品页 `og:image` 现在是相对路径，不是绝对 URL。正式发布构建必须使用最终域名和 `SITE_URL=https://…`。

**先做：** 选最终域名/品牌名 → 设 `PUBLIC_NOINDEX=false` 和最终 `SITE_URL` → 去掉所有静态 preview 字样 → 验证 canonical、绝对 OG image、sitemap、robots → 再提交 Search Console。

### 3. 没有可以验证的经营主体和隐私/交易条款

全站以 “Custom Keychains & Metal Gifts” 为 working title，没有：

- 营业执照主体名 / 统一社会信用代码 / 经营者或公司名；
- 真实地址、营业区域；
- 隐私政策、Cookie/分析说明、隐私联系邮箱；
- 样品、退换、次品、付款与交付条款；
- 真实可联系的负责人。

这不是“法律形式主义”。B2B 买家会看：你是谁、出了错谁负责、资料交给谁、能不能开票/签合同。现在 About 只有约 320 个英文词，主要是服务理念，没有可核验主体。

**先做：** 用真实的个体工商户主体信息，写一个简短的 “Legal / Company information” 区块；如实说明主体类型与责任；隐私政策先行（表单开始收集数据时必须有）；条款等业务口径确认后补上。

### 4. 商业能力、产品事实和图片版权都还在“供应商未确认”状态

这是当前最大的商业风险，不只是 Web 风险：

- 99 款产品的材质、尺寸、重量、工艺、包装、MOQ 仍待供应商确认；
- 79/99 产品页仍是短 working-draft 文案；产品页大量复用同一组 “Your artwork / finish / packing” 模板；
- 14 个产品带 “Reference measurement · confirm on sample”；
- 图片是供应商参考图，授权未确认；`graduation-keepsake-bookmark` 仍是 “PHOTO PENDING” 占位图；
- 页面多处写 “we can … / we will …”，但目前尚未证明你能稳定交付这些能力。

**先做：** 在没有确认之前，不要急于索引全部 99 页。把首批 **10–20 个**产品做成真正可验证的“可报价产品”：确认规格、拿到低成本样品实拍/供应商图片授权、完成一条真询盘流程。准备 `research/` 的 4 篇报告和 10 篇指南继续作为信任资产，但不要用它们代替真实产品证据。

## P1：影响转化率和 SEO 的具体问题

### 5. 产品页的分类/筛选是“消费者标签”，不是 B2B 买家任务

现在 keychains 的筛选是：Blank & custom / Gifts & messages / Music & guitar / Animals & novelty / Tools, science & care。它们很好帮助浏览，但 B2B 买家更可能从用途找：

- employee gifts / recognition
- client gifts
- trade-show giveaways
- welcome kits / onboarding
- small-batch or logo-first styles
- by material / finish / attachment (如果以后确认)

目前站内虽有 guides 和 research 讲这些场景，但分类页、产品页不能按这些场景筛/找。  
**建议：** 先做 3–5 个 buyer-use-case landing pages，把对应的指南、3–5 个产品和询盘入口放在同一页；不要只靠通用“钥匙扣”分类承载全部商业意图。若供应商确认低 MOQ/可混款，再实事求是地写进这些页面。

### 6. SEO 标题和 social metadata 还有“技术表面问题”

- **82/124** 个页面的 `<title>` 超过 60 字符；最长 106 字符。常见产品标题约 70–90 字符，其中 **30 字符是通用品牌后缀**。Google 很可能会截掉产品价值词或后缀。
- 13 个 meta description 超过 160 字符（164–187）。
- `og:type` 全站都是 `website`；文章、指南、研究报告没有 `article`。
- 除 99 个产品页外，其余 25 个页面都没有 `og:image`——这包含 guides 和 research 的 16 个文章/hub 页（另有首页、分类、About、报价等；404 不需要）。分享到 LinkedIn/Slack/微信会没有图。
- Product JSON-LD 目前只有 name/description/category/image/material：图片是相对 URL，没有 sku/brand，也没有 offers。Product rich result 基本不会出现。不要伪造价格/评论；可以先用 SKU/brand/absolute image，等报价机制确定再考虑 Offer。
- `Organization` JSON-LD 只有 name/description；缺 `url`、`logo`、`contactPoint`、`sameAs`。首页、About、`/custom-keychains/`、报价页、404 共 5 页还缺 BreadcrumbList。
- 多数图片、页面元数据是好的（全部 title 和 description 唯一，所有页面有 H1）。先修 title + preview 冗余，比大规模铺新内容更划算。

### 7. 内链曝光严重向少数产品集中

我在 HTML 里统计：

- 10 篇指南正文共链接了 **35 次**产品，但只覆盖 **13/99** 个产品；
- 两个高频产品（blank round tag、mini-tool）在指南里各出现 8 次；
- 4 篇研究报告没有连向任何产品（都指向指南/询盘）；
- 所有来源合并后，产品页 inlink 数最低 1、最高 20；86 个产品从未出现在指南/研究正文。

这不是“全站内链坏了”——分类页和 related products 仍能发现所有产品；但对 SEO 来说，92% 的目录没有编辑推荐，链接权重和发现深度不均衡。  
**建议：** 在 4 篇研究里自然链接回对应的 3–8 个产品/包装选择；把高频产品链接分散到不同用途的指南和案例中；不要把所有文章都指向同一个“blank round tag”。

### 8. 信任增强内容还缺“可核验的东西”

现在有：页面设计、FAQ、指南、研究报告、结构化数据、三阶段询盘引导。  
还没有：

- 真实样品照片/短视频/包装实拍；
- 真实询盘或订单的案例（即使是匿名，也要真实）；
- 付款、样品、次品、交期、报价有效期条款；
- 供应商评估流程和任何可公开的证书（只放真有且已确认的）；
- 可访问的法人/负责人或至少团队背景；
- 用户评价/客户名录（在没有真实评价前不应编造；空着也可以，但要有替代证据）。

研究报告的方法感很好，可以成为内容差异化；但如果前台主体匿名、表单不能用、没有实拍，它们会像“为了 SEO 放上去的研究”，效果会被信任缺口吃掉。

### 9. 技术可访问性：一个全局颜色对比度问题

用 axe-core 4.10.3 对主页、keychains 列表、产品、指南、研究、询盘、About 跑了 WCAG 2 A/AA/2.1/2.2 的自动检查：

- **所有被测页面都有 `color-contrast` 问题**。
- 最常见：`--muted` 的 `#6f7a70` 放在 `#f2eee4` 上，对比度约 **3.86:1**，低于小字号正常文字的 4.5:1。影响 breadcrumbs、产品卡片 eyebrow/摘要、footer 标题、hero notes、页脚等。主页 30 个节点；keychains 页 154 个节点。
- 另一个边缘失败：橙色 `#b34f2d` 在纸底上约 **4.45:1**，`editorial-number` 之类 16px 正文刚好不够 4.5。
- 分类页 `/keychains/`、`/bookmarks/`、`/metal-cards/`、`/coins/` 中存在 **H1 → H3 的标题层级跳跃**（产品卡用 H3，但目录区没 H2）。
- 移动端菜单切换按钮 `aria-label="Open menu"` 打开后不更新。

建议：加深 `--muted` 或限制它只用于装饰/大字号；修正 accent 的小字使用；给四个分类目录加 sr-only 的 H2（或让 ProductCard 在该页用 H2）；更新 nav toggle 的 label。修复成本不大，但它是全站级问题。

## P2：可以等有真实业务反馈后再做

- 每篇指南/研究加一个真正的作者署名与作者简介（现在 author 只是组织名）；等主体确定后统一。
- 增加 `/samples/` 或 `/how-we-check-quality/` 这样的过程页面，展示实际取样/验货方法。
- 增加 1–2 个真实报价示例（脱敏后），比泛泛 “how to price” 更可信。
- 用 Search Console + GA4/Cloudflare analytics 事件验证询盘漏斗；当前没有真正的 SEO 数据。不要现在凭感觉做大改。
- 图片性能：少数主图较大（最大 626 KB；mini-tool 页主图 339 KB，页面总 622 KB）。主页 455 KB 已不错；等图片确定/授权后再统一重编码、考虑 AVIF 或更合适的尺寸。
- 考虑给文章类页面加发布日期、修改日期、作者、来源列表的视觉样式（正文已有 references，但 header 只显示日期，作者是组织）。
- 站内搜索、材料筛选、按数量/用途的 landing page 等，等有访问数据后再决定。

## 建议的修复顺序（先别铺更多新内容）

1. **接入真实收件箱 + 隐私政策 + 真实联系渠道**（没有这个，所有流量测试无效）。
2. **定品牌/域名，关闭 preview 状态**：`PUBLIC_NOINDEX=false`、`PUBLIC_NOINDEX` 关联的所有 preview UI 文案、SITE_URL、canonical、sitemap、OG。
3. **公开主体信息**：真实个体工商户名称/代码/地址/负责人；至少一个可核验联系方式。
4. **只上线 10–20 个“已完成”的产品页**；其余先保留在预览或 noindex，等规格/图片/样品确认后再开放。产品页统一删掉 “working draft” 内部字样（对用户不可见）。
5. **修全局可访问性对比度 + 分类页 heading**（成本很低、全站收益）。
6. **改 title 模板**：逐页 title 控制在约 60 字符内，把品牌后缀从长产品名中让位；文章用完整的文章标题，必要时减少装饰词。
7. **按买家人群做 3 个实用导向 landing page**，链接到对应指南、研究报告和 3–5 个产品。
8. **做真实 SEO 实验**：GSC + analytics + 5–8 个目标页。前 30 天看索引/impressions；60–90 天看点击与合格询盘。

## 证据附录

- 页面数：124 个 HTML；sitemap 在 production test 中有 123 个 URL（404 不包含在内）。
- 99 个产品页中：72 keychains、12 bookmarks、6 metal cards、9 coins/tokens；14 个有 reference measurement note；20 个排名 hero、79 个 ranked null；1 个使用 placeholder。
- 标题：0 个缺失、0 个完全重复、82 个 >60 字符；描述：0 个缺失、0 个重复、13 个 >160 字符。
- og:image：99 个页面有（产品页），25 个内容页无；canonical 0（preview 有意关闭）。
- JSON-LD：BreadcrumbList 119、Product 99、Article 14、Organization 1、FAQPage 1；全为合法 JSON；Product 示例含相对 image 且缺 sku/brand/offers。
- 产品正文：主文章部分约 186–279 英文词；`What we can adapt` 模板文字在 72 个 keychain 页面完全相同。
- 链接：guides 中 35 个产品链接 → 13 个不同产品；research 中 0 个产品链接。
- 性能（本地 Chrome，1440px，首屏资源）：home ~455 KB / 7 requests / 0 个外部 JS 包；keychains 首屏 ~1.44 MB；mini-tool 产品页 ~622 KB。
- 自动 QA 40 组（20 个页面 × 390/1440）：0 console error、0 broken image、0 页面横向溢出、0 TOC 缺锚点。
- axe-core：7 个代表页面都有 color-contrast 违规；除此之外未报其他自动 WCAG A/AA 违规。

---

## 同日后续：已修复（2026-12-24）

在不动虚假信息、不接通未确认邮箱的前提下，已落地：

- Header 的 “Preview build” 条和 Footer 的 “not indexed / working title” 仅在 preview 环境显示；preview 字样从 About、分类页 meta、产品侧栏和报价页文案中移除。production-mode 测试中预览标签为 0。
- 全站 title 压到 60 字符以内（0 个超长），meta description 压到 160 字符以内（0 个超长）；guides/reports 用 `seoTitle` 做短标题，正文 H1 不变。
- 所有 124 页都有 OG/Twitter 图；默认图是新生成的 `public/og-default.png`。guides/reports 的 `og:type` 为 article；新加了 favicon。
- Product JSON-LD 增加 absolute image、url、sku、brand；Organization 增加 url、logo；About、Quote、Custom work 补 BreadcrumbList。
- `--muted` 改为 `#5b675d`，`--accent` 改为 `#a84626`；axe-core 重测这 7 个代表页面现在 **0 violations**。
- 增加 `.sr-only` 工具：修复 Markdown 脚注生成隐藏标题在无样式时可能可见的问题；四个分类页补上隐藏的 H2，标题跳跃页面从 4 个降到 0 个。
- 移动菜单按钮的 aria-label 会随 open/close 更新。
- 4 篇研究报告加回了 8 个产品示例链接；guides/research 的编辑产品链接覆盖从 13 个增加到 20 个不同的产品（仍有约 79 个产品没有编辑链接）。
- 本轮用 SITE_URL 重新构建：产品 og:image 已是绝对 URL，约 41 KB OG 默认图已生成。

仍无法先做、需要你提供或确认：

- 真实收件邮箱/表单后端；真实品牌、域名、营业执照主体、地址、隐私政策；
- 产品规格、样品/图片授权、MOQ、交期、报价与条款；
- 最终把 `PUBLIC_NOINDEX=false` 上线；以及真实数据驱动的标题/landing page 调整。

## 同日后续 2：79 个非 hero 产品页已用原始资料补齐

我把 `keychain_extract/products/*.json` 中保存的 1688 来源属性单独抽成
`src/data/supplier_listing_notes.json`（生成脚本 `scripts/build_supplier_listing_notes.py`），
并接到 79 个 non-hero 产品页：

- 所有 99 个产品页现在都有 highlights（原来只有 20 个）。
- 79 页新增 “From the supplier listing / More about this piece” 区块：
  supplier-listed material、listed packaging、gift occasions、gift recipients、gift use tags。
- “At a glance” 的 Material 改为来源标签；例如 `Titanium steel (钛钢)`，并注明合金成分待确认；
  `Metal`（来源未注明合金）保持 “alloy not specified”。
- 这些字段都明确标成 supplier-listed / 来源翻译，不是已确认规格；高亮中也带 source wording。
- 产品主文（不含导航/页脚）中位英文词数从约 197 增加到约 334；min 256 / max 365。
- 仍缺的：79 个里只有 5 个有明确尺寸属性、0 个有重量属性，工艺 1 个、加印 logo 4 个；
  69/79 没有可提取的详情文字。尺寸/重量/合金/工艺/实际 MOQ 仍需报价或样品确认。
- 页面仍有同一套 “What we can adapt” 模板与 79 个较短的流程说明；这轮补的是
  source-grounded facts，不是把 79 个都写成 20 个 hero 的长篇品牌文案。

验证：重新构建 124 页；`check_full_catalog` 28 组 + `check_guides` 40 组全部
0 JS error / 0 坏图 / 0 页面横向溢出；视觉截图确认 source block 正常显示。

## 上线记录：2026-12-30

用户购买了 `markedkeychains.com`，并提供 GA4 `G-8N7W8SYGHD` 与 Clarity `100z0qhsy3s`。

- 网站品牌改为 **Marked Keychains**（页头/页脚短字标 “Marked”，title、Organization、Article、Product brand、版权、favicon、OG 图全部更新）；`SITE_URL=https://markedkeychains.com`。
- Cloudflare Pages 项目 `keychain-preview` 已挂载 `markedkeychains.com` 和 `www.markedkeychains.com`，两条记录均为 proxied CNAME → `keychain-preview.pages.dev`。Pages 两个域名状态 active；`functions/_middleware.js` 将 www 301 到 apex，同时把旧的 `keychain-preview.pages.dev` 及其部署子域 301 到 `markedkeychains.com`，避免 indexable duplicate host。
- 站点可用邮箱是 `info@markedkeychains.com`：Cloudflare Email Routing 中已有启用中的 literal 规则，转发到已验证的操作者 Gmail；页面页脚、Organization schema、询价页和隐私页已加入该真实邮箱。
- 询价表单从 “submit nothing” 改为**生成 `mailto:` 草稿**并打开访客自己的邮件客户端，页面明确要求访客在邮件应用中按 Send。没有服务端提交/存储/回执。旧 check_interactions 通过。
- 新增 `/privacy/`，包含联系方式、邮件数据、可选 GA4/Clarity、服务商、权利和最后更新日期；内容为基本说明，不是律师审阅版，也未写法定实体名称/地址。
- 新增 `src/components/AnalyticsConsent.astro`：production build 显示 Cookie 同意条；默认不加载 GA4/Clarity（0 外部请求），Allowed 后才加载两个脚本，Denied 后不加载；选择写入 `localStorage`；页脚 “Cookie settings” 可重新打开。已用 Puppeteer 验证三种状态。
- 2026-12-30 生产构建：**125 页**，sitemap **124 URL**（新增 `/privacy/`）；全部 title ≤60、description ≤160；canonical/OG 为 `https://markedkeychains.com/`；无 noindex；robots 为 Allow。`check_full_catalog` 28 组、`check_guides` 40 组、`check_interactions` 均 0 JS error / 0 坏图 / 0 横向溢出。
- 仍未补齐：法定实体名/地址、隐私律师审阅、供应商规格/图片授权。站点已可被索引，但这几项仍是风险。

## 2026-12-30 傍晚：Pinterest 验证 / IndexNow / sitemap lastmod

- 在 Pinterest 账号 `markedkeychains` 的 Settings → Link to Pinterest → Claim your website 中，
  用 HTML meta tag 完成 `markedkeychains.com` 认领。Pinterest 显示 **Connected / Website claimed**。
- `BaseLayout.astro` head 加入 `<meta name="p:domain_verify" content="a5ebfd67bac9b2f74247501e32b15de2">`。
- IndexNow key：`550e5e97b6e24283a3a7e9eacdfb48e5`，公开 key 文件
  `public/550e5e97b6e24283a3a7e9eacdfb48e5.txt` 已上线（Content-Type text/plain）。
- 新增 `scripts/indexnow_submit.py`：读取 `dist/sitemap.xml`，先检查 key 文件与 host，
  再 POST `https://api.indexnow.org/indexnow`。首次提交 **HTTP 202，124 URLs**（提交后本地记录在
  `.shots/indexnow-submit-2026-12-30.txt`）。
- sitemap 的 124 个 `<url>` 全部加入 `<lastmod>2026-12-30</lastmod>`（当前实现使用构建日期 UTC）；
  robots.txt 已加 `Sitemap: https://markedkeychains.com/sitemap.xml`。
- 上线验证：首页 meta 存在；key 文件 200 且内容正确；sitemap 124 条全部带 lastmod；
  `robots.txt` 返回 Sitemap 行。commit `21af0e2`；wrangler Pages deploy 已完成。

## 2026-12-30：Pinterest 12 张 pilot 已提交

- 用户说“可以传图了”后，将 12 张 1000×1500 PNG 复制到
  `public/pinterest/pilot-2026-12/`，已部署；12 个图片 URL 全部 200、`image/png`、字节匹配。
- 用 Pinterest Business → Settings → Import content → Bulk create Pins，按 Board 分成 4 个 CSV，
  每个 3 行，分别选择对应 “Save Pins to” 后上传。四次 Pinterest 都显示:
  **Upload successful — Pins are being created (usually takes about 2 hours)**.
- 上传后立即刷新 Board 仍是 0 Pins（在 Pinterest 说明的处理时间内）。没有重复重传或手工再发。
  下一步是等处理完成后检查 12 个 Pin 的图片、标题、目标链接、归属 Board，再补 alt text（CSV 没有 alt 列）。
- 上传回执及备注：`research/pinterest_pilot_2026-12-30/pilot12/UPLOAD_RECEIPT_2026-12-30.md`。
- commit `7e40d52` 已推送。
