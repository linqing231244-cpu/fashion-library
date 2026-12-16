# 参与共建

感谢你帮助扩充时尚搭配库。你可以新增真实单品、纠正价格/链接/风格/图片、补充搭配方案，或完善文档。

开始前请先读：

- [字段说明](docs/data-fields.md)
- [检索与入库规则](docs/retrieval-and-ingestion.md)

## 推荐流程：通过 contributions 投稿

为避免多人同时修改 `data/outfits.json` 造成冲突，新增单品推荐走投稿文件：

1. Fork 本仓库。
2. 新建分支，例如 `add-item-brand-name`。
3. 在 `contributions/` 下新建一个 JSON 文件，命名建议：`YYYYMMDD-你的用户名-主题.json`。
4. 文件内容是单品对象数组，字段模板见下。`id` 使用临时唯一字符串，不要自己抢正式编号。
5. 运行校验：

   ```bash
   python3 scripts/validate.py
   ```

6. 提交 Pull Request，说明来源链接、渠道档位、核验日期、图片类型和查重结果。
7. 维护者审核后合并到 `data/outfits.json`、分配正式整数 ID、更新风格计数，并删除投稿文件。

## 单品字段模板

```json
[
  {
    "id": "tmp-20261216-yourname-001",
    "brand": "品牌名",
    "productName": "商品名（含颜色；有货号时可写货号）",
    "gender": "women",
    "styleName": "静奢风",
    "styleSlug": "quiet-luxury",
    "channel": "中国官网",
    "priceText": "¥1,999",
    "productUrl": "https://example.com/product-page",
    "sourceImageUrl": "https://example.com/product-image.jpg",
    "colorTags": [],
    "colorTagLabels": [],
    "salesRank": null,
    "salesRankSource": "",
    "batchMonth": "2026-12",
    "createdAt": "2026-12-16",
    "verification": "2026-12-16 核验品牌中国官网：同款同色在售，价格如页面所示；模特上身图。"
  }
]
```

填写原则：

- `gender` 只能是 `women` 或 `men`；`styleSlug` 必须已存在于 `data/styles.json`。
- 核实不到的价格、链接、货号、销量名次留空，不要编造。
- 非人民币价格照实写币种，例如 `$299`、`€450`、`KRW 250,000`，不换算。
- `channel` 如实写实际渠道：大陆官方、海外官网、零售商、无链接照片线索不得混写。
- 图片须是完整单品图；只有平铺图时在 `verification` 注明“无模特上身图，仅平铺图”。
- 不提交账号、客户、订单等个人信息，也不上传无权再发布的图片文件；只记录图片直链。

## 直接修改主数据

纠错可以直接修改 `data/outfits.json` 等主数据文件。新增单品如直接改主库：

- 正式 `id` 必须唯一且不复用旧编号；但多人 PR 容易撞号，因此仍推荐投稿文件方式。
- 同步更新 `data/styles.json` 的总数、性别计数和对应风格计数。
- 在 PR 中列明新增/修改条目的 ID 与核验来源。

## ID 分配规则

- 主库正式 ID 为整数，由维护者在合并时统一分配。
- 投稿临时 ID 格式：`tmp-YYYYMMDD-用户名-序号`，在全部投稿中保持唯一。
- 已删除或作废的正式 ID 不复用，避免外部引用指向另一款商品。

## 纠错与新增风格

- 价格、链接、图片、渠道、风格错误：使用“数据纠错”Issue 模板，或直接 PR 并附新来源。
- 新增风格：先开 Issue，写清定义、识别要素、排除边界、代表品牌，以及与现有 63 种风格的区别；达成一致后再改 `styles.json`。
- 新增搭配方案/公式/指南：说明适用风格、场合、季节和依据，避免与现有内容重复。

## 审核标准

维护者会按 `docs/retrieval-and-ingestion.md` 的清单审核。常见退回原因：链接不是同一款、渠道冒充官方、价格无法核实却填写、图片是细节图或颜色不符、风格证据不足、与库内重复、包含个人信息。

## 授权说明

提交数据即表示你同意该数据事实按 CC BY 4.0 发布；提交文档或代码即表示同意按 MIT 发布。请只提交你有权分享的事实与文字，不要提交受版权保护的图片文件或大段复制文本。
