# 时尚搭配库 · Fashion Library

> 一套可检索、可复用、可共同维护的时尚搭配开放数据：真实品牌单品、风格体系、搭配方案与名人上身记录。
>
> 数据事实以 **CC BY 4.0** 开放（署名「时尚搭配库」）；手册与代码以 **MIT** 开放。图片不随仓库再发布，`sourceImageUrl` 仅为来源图片直链，权利归原权利人。

## 数据规模（2026-12-26）

| 内容 | 数量 |
|---|---:|
| 单品 `data/outfits.json` | **5,744 款**（女装 3,845 / 男装 1,899） |
| 风格 `data/styles.json` | **63 种风格**（全部有单品）+ 3 个色彩维度标签 |
| 搭配方案 `data/outfit-plans.json` | **1,084 套方案 + 48 条公式 + 48 条指南** |
| 名人上身 `data/celebrity_looks.json` | **337 条** |

单品中 5,615 款带商品链接、5,636 款带图片直链（无图 108 款）、5,504 款带价格记录。2026-12-26 更新为共同主库全量导出，品类、元素、副风格、图片来源与白底状态等扩展字段在 `data/outfits-extended.json`（按 `id` 与主文件对应，存量未回填项为 `unknown`，空值省略）。价格与在售状态是记录时点信息，使用或购买前请打开原链接复核；非人民币价格照实记录币种，不做汇率换算。

## 快速开始

无需安装依赖，直接读取 JSON：

```python
import json

items = json.load(open("data/outfits.json", encoding="utf-8"))
styles = json.load(open("data/styles.json", encoding="utf-8"))["styles"]

# 检索：男装 + 静奢风
quiet_men = [
    x for x in items
    if x["gender"] == "men" and x["styleName"] == "静奢风"
]
print(len(quiet_men))
for item in quiet_men[:5]:
    print(item["brand"], item["productName"], item["priceText"], item["productUrl"])
```

只想用表格查看，可打开 `lists/单品清单-2026-12-26.csv`。带日期的 `.xlsx` 是历史快照，最新数据以 `data/` 下 JSON 为准。

提交或修改数据前运行校验：

```bash
python3 scripts/validate.py
```

## 目录

```text
.
├── README.md
├── CONTRIBUTING.md                 # 参与共建：新增单品、纠错、PR 流程
├── UPLOAD.md                       # 维护者上传 GitHub/Gitee 与发布 Release
├── LICENSE                         # 授权总览
├── LICENSE_CC_BY.txt               # 数据 CC BY 4.0 说明
├── LICENSE_MIT.txt                 # 手册与代码 MIT 全文
├── data/
│   ├── outfits.json                # 5,744 款真实单品（核心字段）
│   ├── outfits-extended.json       # 同 5,744 款的扩展字段（按 id 对应）
│   ├── styles.json                 # 63 种风格与 3 个色彩维度
│   ├── outfit-plans.json           # 1,084 套方案 + 48 公式 + 48 指南
│   └── celebrity_looks.json        # 337 条名人上身记录
├── lists/                          # CSV/XLSX 清单与历史快照
├── docs/
│   ├── data-fields.md              # 字段说明
│   └── retrieval-and-ingestion.md  # 检索与入库规则手册
├── contributions/                  # 待维护者合并的新增单品投稿
├── scripts/
│   └── validate.py                 # 数据校验脚本（仅标准库）
└── .github/                        # Issue / PR 模板（校验需手动运行 scripts/validate.py）
```

## 你可以怎样使用和参与

- **检索使用**：按品牌、性别、风格、渠道、价格文本等字段筛选 `data/outfits.json`；用 `styles.json` 理解风格边界，用 `outfit-plans.json` 获取搭配公式。
- **新增单品**：先读 [CONTRIBUTING.md](CONTRIBUTING.md) 与 [检索与入库规则](docs/retrieval-and-ingestion.md)。推荐把新款放入 `contributions/` 并提交 Pull Request，避免多人同时修改主数据造成冲突。
- **纠错**：价格、链接、风格、图片或渠道有误时，可用 Issue 模板报告，也可以直接提交 PR 并附核验来源。
- **新增风格或方案**：请先开 Issue 说明定义、边界和与现有风格的区别，避免同义重复。

核心底线：只收真实存在过的款式；不编造品牌、链接、价格、货号、销量名次或图片；渠道档位如实标注；逐款判断风格。

## 授权

- **数据事实**：CC BY 4.0，可共享与改编（含商业用途），须署名「时尚搭配库」、附许可链接并注明是否修改。见 `LICENSE_CC_BY.txt`。
- **手册与代码**：MIT。见 `LICENSE_MIT.txt`。
- **图片**：不在仓库内，不以开源许可再发布；图片直链所指内容的权利归品牌或原权利人。

## 数据来源与免责

单品来自品牌中国官网、平台品牌官方店、品牌海外官网、明确销售正品的零售商商品页，或无商品链接时的全网真实照片线索；具体档位见每款的 `channel` 与 `verification`。链接可能下架或改版，图片直链可能被防盗链拦截。风格判定与搭配方案是整理者观点，不构成购买建议。
