# 图床与作品墙同步

按 [上线验收与现役归档](../SKILL.md#上线验收与现役归档)核对生产后，使用图床原有入库方式上传现役文件，回读链接和内容，再更新[品牌资产清单](https://github.com/webkubor/free-imgbed/blob/main/BRAND-ASSETS.md)。项目条目在 `brand/*.json`，记录标识路径和状态。更换现役标识前先核对使用方的引用。

在图床提交已推到主分支后，刷新中英文 README、SKILL.md 和官网作品墙：

```sh
git -C /path/to/free-imgbed fetch origin main
python3 scripts/sync_logo_wall.py /path/to/free-imgbed
```

作品墙从 [已核对的项目与用图](current-logo-projects.json) 读取展示范围。更新这份清单前，核对项目仓库或官网仍可访问，记录实际使用的素材和证据。每个项目只放一张卡，卡片直链项目官网。没有独立官网时直链公开仓库。已获准展示但项目地址不可用时，省略 url，点击查看仓内原图。发布后检查各语言页面中的卡片数量、图像加载及真实点击落地。桌面应用可用安装包里的图标核对图床预览。图床里标为 `ready` 的记录仍须完成现场核对。

脚本从图床主分支核对标识记录。将图床路径填在 `asset`，可选深色版填在 `darkAsset`。脚本从同一提交复制原文件到 `docs/assets/gallery/`。已公开且单独归档的作品用 `local` 指定相对于 `docs/assets/` 的路径并填写来源。只使用本仓素材更新时不传图床路径。运行 `python3 scripts/sync_logo_wall.py --check` 离线核对五处展示和原图。未获通过的设计及评审过程留在工作目录。经授权的演示案例单独标记。历史文件的迁移或移除需先核对已有引用。
