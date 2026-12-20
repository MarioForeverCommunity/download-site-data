# download-site-data

本仓库保存 [download.marioforever.net](https://download.marioforever.net) 的目录数据、作品图片与描述文件。网站代码、页面样式与构建脚本位于 [download-site-next](https://github.com/MarioForeverCommunity/download-site-next)。

This repository contains the catalog data, images, and descriptions used by [download.marioforever.net](https://download.marioforever.net). Website code and build tooling live in [download-site-next](https://github.com/MarioForeverCommunity/download-site-next).

## 目录 / Repository layout

- `data/list-*.yaml`：作品、关卡、资源与版本列表。
- `data/mf-games/`、`data/mw-levels/`、`data/mwr-levels/`、`data/assets/` 等：作品图片与描述文件。
- `scripts/`：YAML Schema 与校验脚本。
- `.github/ISSUE_TEMPLATE/`：数据错误与投稿模板。
- `.github/PULL_REQUEST_TEMPLATE/data_update.yml`：数据更新 PR 模板。

`image-index.json`、静态 API JSON 和压缩文件均由网站构建流程生成，不应提交到本仓库。

## 参与贡献 / Contributing

- 报告数据错误：使用 [Data Issue Report](https://github.com/MarioForeverCommunity/download-site-data/issues/new?template=data_error.yml) 模板。
- 提交新作品或补充数据：使用 [Game Submission](https://github.com/MarioForeverCommunity/download-site-data/issues/new?template=game_submission.yml) 模板。
- 直接修正列表：从 `main` 创建分支，修改 `data/` 下对应文件，并按 PR 模板填写变更。

请保持 YAML 字段与现有格式一致。涉及图片时，请把图片放在对应作品目录中，并在 PR 中说明加入或调整的资源。

## 校验 / Validation

GitHub Actions 会运行 YAML Schema 校验。也可在本地执行：

```bash
python -m pip install PyYAML jsonschema
python scripts/check_yaml.py
```

合并后，网站发布流水线会使用该提交生成图片索引、静态 JSON API 与压缩文件。请不要手工提交这些生成产物。
