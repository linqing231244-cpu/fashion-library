# contributions

这里存放等待维护者审核合并的新增单品投稿。

- 每个文件是一个 JSON 数组，命名建议：`YYYYMMDD-用户名-主题.json`。
- 字段与模板见根目录 `CONTRIBUTING.md`；规则见 `docs/retrieval-and-ingestion.md`。
- `id` 使用临时唯一字符串，正式整数 ID 由维护者合并时分配。
- 提交前运行 `python3 scripts/validate.py`。
- 已合并的投稿文件会被维护者删除，正式数据以 `data/outfits.json` 为准。
