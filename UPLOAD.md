# 上传到 GitHub / Gitee

本目录已经是本地 Git 仓库，并完成首次提交。维护者只需在自己的账号下建一个**空仓库**，再把本地仓库推送上去。不要在建仓页面勾选自动生成 README、LICENSE 或 .gitignore，以免与本地首次提交冲突。

## 1. 上传前检查

```bash
cd fashion-library-repo
python3 scripts/validate.py
git status
git log --oneline -1
```

确认工作区干净、校验通过。仓库不包含远程地址，也不需要把账号密码写进文件；推送时使用平台的 HTTPS 登录、SSH Key 或个人访问令牌。

## 2. GitHub

1. 登录 GitHub，新建仓库，例如 `fashion-library`；设为 Public；不要初始化 README/LICENSE/.gitignore。
2. 复制仓库地址后执行（把 `<用户名>` 换成自己的）：

```bash
git remote add origin https://github.com/<用户名>/fashion-library.git
git branch -M main
git push -u origin main
```

使用 SSH 时把地址换成 `git@github.com:<用户名>/fashion-library.git`。

## 3. Gitee

1. 登录 Gitee，新建仓库，例如 `fashion-library`；设为公开；不要用模板初始化。
2. 执行（把 `<用户名>` 换成自己的）：

```bash
git remote add origin https://gitee.com/<用户名>/fashion-library.git
git branch -M main
git push -u origin main
```

使用 SSH 时把地址换成 `git@gitee.com:<用户名>/fashion-library.git`。

如果本地已经添加过 `origin`，先用 `git remote -v` 检查；需要更换地址时用：

```bash
git remote set-url origin <新的仓库地址>
```

## 4. 仓库设置建议

- 简介：`1,909 款真实单品、63 种风格、1,084 套搭配方案的开放时尚数据，欢迎检索与 PR 共建。`
- Topics/标签：`fashion`、`open-data`、`dataset`、`style-guide`、`outfit`、`json`
- 开启 Issues 与 Pull Requests；把 `CONTRIBUTING.md` 设为贡献入口。
- 可为 `main` 分支开启保护，要求 PR 合并前通过 `Validate data` 检查。
- GitHub 的 Actions 会自动运行 `scripts/validate.py`；Gitee 可在流水线中添加同名命令。

## 5. 发布 Release（附 zip）

先在本地确认 zip 与仓库版本一致。zip 不提交进 Git 历史，作为 Release 附件上传。

### GitHub Release

1. 打开仓库的 **Releases → Draft a new release**。
2. 新建标签，例如 `v2026.12.16`；标题例如 `时尚搭配库 2026-12-16`。
3. 说明中写数据规模、主要变化和授权（数据 CC BY 4.0；手册/代码 MIT）。
4. 上传 `fashion-library-repo-2026-12-16.zip` 作为附件后发布。

### Gitee Release

1. 打开仓库的 **发行版/Release → 创建发行版**（不同界面文案可能略有差异）。
2. 新建标签，例如 `v2026.12.16`，填写标题与说明。
3. 上传同一 zip 附件后发布。

## 6. 后续更新

```bash
python3 scripts/validate.py
git add .
git commit -m "data: describe the update"
git push
```

合并贡献者 PR 后，维护者负责分配正式单品 ID、更新风格计数、删除已合并的 `contributions/*.json`，并再次运行校验。
