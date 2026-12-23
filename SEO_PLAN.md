# 产品型站点的 SEO 做法

产品站不是「没有文章就没 SEO」。区别只是：文章站用文章承接信息搜索，产品站用 **服务页、分类页、产品页** 承接商业搜索，再用少量指南/FAQ 补足研究型问题。页面类型不同，方法和衡量方式也不同。

## 1. 先分搜索意图，再分页面

| 页面 | 主要搜索意图 | 示例目标方向 |
|---|---|---|
| 首页 | 找品牌/找服务 | custom keychains, custom metal gifts |
| 服务/能力页 `/custom-keychains/` | 找定制供应商 | custom keychain supplier, custom keychain service, custom logo keychains |
| 分类页 `/keychains/`、后续书签/金属卡/硬币 | 找品类范围 | custom keychains, custom bookmarks, metal gift cards |
| 产品页 `/keychains/<slug>/` | 找具体款式/长尾需求 | leather guitar pick keychain, medical alert keychain, cat keychain |
| 主题集合页（以后） | 找送礼场景 | father's day keychains, teacher appreciation gifts |
| 指南/FAQ | 研究、比较、准备下单 | how to choose a custom keychain, what is a good keychain MOQ |

第一版先把服务页、分类页、产品页的标题和内容写出差异。不要把同一套“custom keychain”文案复制到所有页面。

## 2. 页面结构和内容

每个产品页尽量回答买家真正会问的几件事：

- 这是什么（H1 说清款式，而不是堆 1688 标题）
- 可以怎么定制（空白、刻字、logo、颜色、配件、包装）
- 关键规格（材质、尺寸、厚度、重量——只写确认过的）
- 价格/MOQ/交期（不能公开时明确写“按需求报价”，不要留空或乱填）
- 适用场景/送礼对象
- 如何从询盘到样品再到生产
- 相关产品和回到分类页的链接

内容原则：

- **一页一个主主题。** 同一设计的颜色/规格是变体，不要每个颜色都生成一个可索引页面。
- **不复制 1688 标题或描述。** 1688 标题是关键词堆砌，常有错词，复制还会造成重复内容。
- **不堆关键词。** H1、title、正文自然出现主词和相关词即可。
- **不要虚构。** 材质牌号（尤其“钛钢/不锈钢”）、认证、尺寸、重量、交期都要有来源或样品确认。
- **服务商身份要一致。** 可以写定制服务、打样与生产协调，不要写“our factory / 自有工厂”，除非确实如此。
- 页面宽度、对比度、移动端可用性和表单的标签都要正常；图片给真实的 `alt`，不写“keychain keychain custom keychain”。

## 3. 面向搜索引擎的技术项

- 每页唯一的 `<title>` 和 meta description；H1 只有一个；面包屑可见。
- 产品页 URL 用稳定的英文 slug，放在 `/keychains/<slug>/` 下；改 slug 时加 301。
- preview 阶段全站 `noindex` + robots Disallow；正式上线才去掉。
- 正式上线设置 `SITE_URL`，开启 canonical、sitemap、OG image。
- 结构化数据：Organization、WebSite、BreadcrumbList、Product、可见 FAQ 对应的 FAQPage。
- 询盘型产品没有公开价格时，不要伪造 `Offer` 价格。可以只输出 Product 的名称、图片、描述、材质、品类；有真实价格后再加 Offer/AggregateOffer。
- 颜色、筛选、排序等参数页不要全部索引；用一个 canonical 或 noindex，避免重复内容。
- 站点地图只放最终可索引的页面。提交 Google Search Console 与 Bing Webmaster Tools。
- 图片：经授权、尽量用原始清晰图；文件名有意义；alt 描述产品；首屏图优先加载，其余 lazy load。
- 性能：静态 HTML、控制图片体积、优先 LCP、避免第三方脚本拖慢。

## 4. 内链结构

用清晰的 hub → spoke 结构：

```text
首页
  → /custom-keychains/（服务）
  → /keychains/（分类）
       → 20 个产品页
            → 同类相关产品
            → 询盘页
```

- 分类页链向所有产品；产品页链回分类和相关产品。
- 首页用编辑精选链向最值得排的 6–8 个产品。
- 服务页链向对应“blank / custom”产品集合，而不是只放按钮。
- 以后每增加一个主题集合（例如 father's day）或指南，都要从相关产品页和分类页获得上下文链接。
- 避免孤立页面；每个页面至少 3 个有意义的内部入口。

## 5. 信任（E-E-A-T / B2B 买家信任）

产品站的排名不仅看模板，还看“这家能不能信”：

- About 页说清服务范围、工作方式、如何协作；不 faux 团队、不写假工厂。
- 联系方式和询盘路径清晰；正式上线要有真实可回复的邮箱。
- 用真实打样/成品照片；供应商参考图在正式上线前替换或确认授权。
- 认证、检测、专利、客户 logo 没有证据不写。
- 评价、评分只在真实可核验时展示；不要写结构化假 review。
- 写清询盘后会收到什么、打样是确认哪些细节、MOQ/价格如何确认。

## 6. 外链和分发

产品站外链通常不是靠“多写博客”解决的：

- 供应商/贸易目录、行业协会、展会/活动参与者目录、本地商会等真实资料页。
- 礼物指南、婚礼/活动策划、企业采购清单等垂直内容做外展。
- 为可链接资产做准备，例如“定制钥匙扣打样检查清单”“Logo 尺寸适配指南”“材质对照表”，比泛泛博客更容易被别人引用。
- 不要买垃圾外链；先拿 5–10 个相关性高的真实引用比大量匿名目录有用。

## 7. 上线后的衡量和迭代

- 上线后提交 sitemap，检查索引覆盖率（已提交 vs 已索引 vs 已抓取未索引）。
- 看真实搜索词：哪些产品有 impressions 但无 clicks，改 title/description/首段。
- 看低点击高排名页面：是否意图不匹配、价格/MOQ/图片不够具体。
- 看询盘页转化和产品页 → 询盘页点击。
- 不因一两天排名波动改标题；至少给搜索数据积累一个周期。
- 一个产品页若长期无展现且无询盘，考虑合并到集合页或补独特价值，而不是不断堆内容。

## 8. 当前预览里已做的 SEO 基础

- 26 个静态 HTML 页面（home / keychains / 20 products / custom work / about / quote / 404）。
- 每页唯一 title、description、一个 H1、可抓取文本和图片 alt。
- 产品页有 Product + BreadcrumbList JSON-LD；服务页有 FAQPage JSON-LD。
- 产品页可见面包屑、相关产品、内链和询盘 CTA。
- preview 全站 noindex、robots Disallow；sitemap 和 canonical 留到正式域名 + `PUBLIC_NOINDEX=false` 开启。
- OG 图片 URL 已兼容子路径部署。

## 9. 常见错误

- 把 99 个产品一次全部发出，但每个只有一条 1688 标题和两张图：容易变成 thin/duplicate pages。
- 为每一种颜色、形状、包装组合都建独立页面。
- 把同一个 head keyword 用在 20 个产品页。
- 把 1688 价格、销量、MOQ 直接展示或写进 JSON-LD。
- 把“钛钢”直接写成 titanium；把贸易商/服务商写成工厂。
- 预览站没加 noindex 就被搜索引擎收录。
