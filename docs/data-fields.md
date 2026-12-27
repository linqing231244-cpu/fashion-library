# 数据字段说明

## `data/outfits.json`（单品数组，核心字段）

扩展字段（品类、元素、副风格、图片来源、白底状态等）在 `data/outfits-extended.json`，同为 5,744 条、按 `id` 与主文件一一对应；空值省略，`unknown` 如实保留。

| 字段 | 类型 | 必填 | 说明 |
|---|---|---:|---|
| `id` | integer | 是 | 主库唯一编号。投稿阶段使用临时字符串 ID，合并时由维护者重排，见 `CONTRIBUTING.md`。 |
| `brand` | string | 是 | 品牌名，按来源如实记录；不要把零售商写成品牌。 |
| `productName` | string | 是 | 商品名；来源含货号时可保留，找不到货号不要编。 |
| `gender` | string | 是 | `women` 或 `men`。 |
| `styleName` | string | 是 | 逐款判定的风格中文名，须与 `styles.json` 对应。 |
| `styleSlug` | string | 是 | 风格 slug，须存在于 `styles.json`。 |
| `channel` | string | 是 | 渠道与档位，如 `中国官网`、`天猫旗舰店`、`品牌官网海外站`、`零售商（名称）`、`无链接（全网照片）`。 |
| `priceText` | string | 否 | 记录时点价格文本。非人民币照实写币种，不换算；核实不到留空。 |
| `productUrl` | string | 否 | 商品页链接。无链接档留空；不得用搜索页、首页或无关商品页冒充。 |
| `sourceImageUrl` | string | 否 | 真实商品/上身图片直链。无可用直链留空，不得用 AI 图或同款不同色图片顶替。 |
| `colorTags` / `colorTagLabels` | array | 否 | 色彩维度标签，可叠加；没有明确依据时留空数组。 |
| `salesRank` / `salesRankSource` | number/string/null | 否 | 销量名次及来源。只有来源明确给出排名时填写，不编名次。 |
| `batchMonth` | string | 否 | 入库批次，如 `2026-12`。 |
| `createdAt` | string | 否 | 记录创建时间。 |
| `verification` | string | 建议 | 核验日期、渠道档位、图片类型、价格/在售状态、未核实项。不要写入账号、订单、客户等个人信息。 |
| `categoryL1` / `categoryL2` | string | 否 | 品类一级/二级（2026-12-26 扩展字段，存量回填中，未填留空）。 |
| `elementTags` / `silhouette` / `fabric` / `pattern` / `colorMain` | array/string | 否 | 元素标签、廓形、面料、图案、主色（扩展字段，未回填留空）。 |
| `secondaryStyleSlug` / `secondaryConfidence` / `secondaryEvidence` | string/number | 否 | 副风格标签（仅强易混对且命中至少 2 个标志元素时打，不计款数）。 |
| `occasion` / `season` / `ageFit` | string/array | 否 | 场合、季节、年龄适配（扩展字段）。 |
| `channelTier` / `currencyNormalized` / `inStock` | string/bool | 否 | 渠道档位、币种、记录时点在售状态。 |
| `imageUrl` / `imageType` / `hasImage` | string/bool | 否 | 图片直链、图片类型、是否有图。 |
| `imageSource` / `whiteBgStatus` / `callableDerived` | string | 否 | 图片来源、白底状态、可调用派生（2026-12-26 新增，存量为 `unknown`，不猜填）。 |
| `judgeConfidence` / `judgeEvidence` / `missingInfo` | number/string | 否 | 风格判定置信度、证据与缺失信息。 |

## `data/styles.json`（风格）

顶层包含 `exportDate`、总数统计、`colorDimensions` 与 `styles` 数组。每种风格主要字段：

- `slug`：稳定标识，单品通过 `styleSlug` 引用；已发布 slug 不应随意改名。
- `name` / `en` / `group`：中文名、英文名、大类。
- `blurb` / `definition`：简介与定义。
- `markers`：识别要素；`exclude`：排除边界。
- `brands` / `mensBrands`：女装/男装代表品牌位，不代表已核验其全部商品。
- `outfitCount` / `womenCount` / `menCount`：当前主库计数；直接修改主库单品时须同步更新。
- `cnNote` / `mensNote`：补充说明。

`colorDimensions` 是可叠加的色彩标签，不是独立风格。

## `data/outfit-plans.json`（搭配知识）

- `plans`：1,084 套方案，含风格、场合、适用人群、上装、下装、外套、鞋、包/配饰、配色等通用描述。
- `formulas`：48 条公式，含穿搭方式、配色建议、搭配要点与避坑提醒。
- `guides`：48 条指南，含必备单品、季节/场合搭配、鞋包配饰与身材适配提示。
- `counts` / `generatedAt` / `note`：数量与生成说明。

方案中的单品是通用品类描述，不等同于 `outfits.json` 中的真实品牌商品。

## `data/celebrity_looks.json`（名人上身）

每条包含 `id`、`personName`、`personRole`、`productName`、`brand`、主/副风格（`styleName`、`styleSlug`、`styleName2`、`styleSlug2`）、`sourceLabel`、`sourceUrl`、`sourceRegion`、`wornOn` 与 `items` 逐件拆解。识别不出的品牌或单品应留空，不要猜测。

## `contributions/*.json`（投稿）

每个投稿文件是一个单品对象数组，字段与 `outfits.json` 相同；区别是 `id` 使用临时唯一字符串，例如 `tmp-20261216-yourname-001`。维护者审核合并时分配正式整数 ID、更新风格计数，并删除已合并的投稿文件。
