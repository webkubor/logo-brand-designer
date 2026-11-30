# Logo Brand Designer

**从黑白轮廓到透明底 SVG，和你的 AI 助手一起把 Logo 做出来。**

这是给 Codex、Claude Code 等 AI 助手使用的设计技能。适合给新产品设计 Logo、更新旧标识，或把现有标识适配到插件侧栏和浏览器标签。

[![Release](https://img.shields.io/github/v/release/webkubor/logo-brand-designer)](https://github.com/webkubor/logo-brand-designer/releases/latest) [![Tests](https://github.com/webkubor/logo-brand-designer/actions/workflows/test.yml/badge.svg?branch=main)](https://github.com/webkubor/logo-brand-designer/actions/workflows/test.yml) [![License](https://img.shields.io/github/license/webkubor/logo-brand-designer)](LICENSE) [![Website](https://img.shields.io/badge/Website-GitHub%20Pages-57348d)](https://webkubor.github.io/logo-brand-designer/)

[Logo 工作台](https://museav.top/logo-workstation) · [MUSE AV 生态](https://museav.top/ecosystem) · [更新记录](CHANGELOG.md) · [English](README.en.md)

## 开始设计

当前发布版为 **v0.10.1**。下载并导入 [logo-brand-designer-0.10.1.skill](https://github.com/webkubor/logo-brand-designer/releases/download/v0.10.1/logo-brand-designer-0.10.1.skill)，或把指定版本复制到本机的技能目录。

```bash
git clone --branch v0.10.1 --depth 1 https://github.com/webkubor/logo-brand-designer.git logo-brand-designer-0.10.1
cd logo-brand-designer-0.10.1
./install.sh --copy
```

安装后，在项目里告诉你的 AI 助手：

> 用 logo-brand-designer 给这个项目设计 Logo。先读产品介绍，给我几种黑白轮廓。等我选定形态后再试配色，最后给我看深浅背景和小尺寸的效果。

用 `./install.sh --list` 查看安装位置。CLI 和离线评审工具需要 Python 3.9+。

## 从候选到交付

1. **看产品、选形。** 核对实际使用的标识与主题背景，再并排比较黑白候选。
2. **定色。** 保持已选轮廓，比较配色依据、实际底色和小尺寸效果。
3. **确认质感和整体风格。** 分别看材质细节和标识在真实使用场景里的搭配。
4. **确认定稿并实装。** 交付透明 SVG、颜色规范与真实截图。获准发布后逐个核对线上使用位置，只把现役标识归档到图床。作品墙一项目一卡，点击直达项目官网。

[查看分阶段设计与验收](references/design-workflow.md)。

## 托管 Logo 工作台

在 [Logo 工作台](https://museav.top/logo-workstation)用 MUSE AV 账号登录，发起单个或批量任务。把任务 UUID（唯一标识）交给 Agent，Agent 可接续需求、提交候选和记录进度。评审者在浏览器逐步确认形态、配色、质感、风格。

从 [MUSE AV 账号开发者页](https://museav.top/account?tab=developer)创建具备 `logo:design` 权限的 Agent 凭据，通过环境变量 `MUSEAV_LOGO_AGENT_TOKEN` 提供给 CLI。托管命令固定连接 `https://manager.museav.top`，使用 `--hosted`。

```bash
python3 scripts/review_workbench.py start --hosted --name "我的项目" --brief "更新应用侧栏标识"
python3 scripts/review_workbench.py jobs --hosted
python3 scripts/review_workbench.py resume TASK_UUID --hosted
python3 scripts/review_workbench.py submit TASK_UUID --hosted --stage shape --revision 0 --manifest ./design/shape.json
python3 scripts/review_workbench.py note --hosted --job TASK_UUID --stage shape --message "已检查小尺寸轮廓"
```

示例使用刚创建任务的形态阶段。继续已有任务时，提交前用 `resume` 读取当前 `stage` 和 `revision`。批量创建使用 `start --hosted --batch projects.json`。候选 SVG 内容随提交进入工作台。完整参数见[工作台与 CLI 使用说明](references/workbench.md)。

## 本地与旧版评审

```bash
python3 scripts/review_workbench.py serve --workspace ./logo-workspace
```

在终端显示的本机地址发起设计，或用同一 CLI 发起、查找和接续任务。已有单任务评审可继续通过 [`serve --state` 启动](references/workbench.md#旧版单任务评审)。[离线评审页说明](references/reuse.md)

## 品牌标识作品墙

作品墙收录已实装、验收并获准公开的标识。草稿和候选方案在工作台评审。

**GHAM** 选定烟紫斜梁 H 后，实测了生产登录页、登录后侧栏和浏览器标签。图床只归档这两份现役文件。下方 GHAM 卡片直达项目官网。[透明 Logo](https://img.webkubor.online/brand/gham/logo.svg) · [标签图标](https://img.webkubor.online/brand/gham/favicon.svg) · [完整交付流程](SKILL.md#上线验收与现役归档)

<!-- logo-wall:start -->
<table>
  <tr><td align="center"><a href="https://webkubor.github.io/kyvault/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/kyvault/app-preview.png" width="80" height="80" alt="Ky · Kyvault 桌面版"></a></td><td align="center"><a href="https://github.com/webkubor/nativecrew"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/nativecrew/logo.svg" width="80" height="80" alt="NativeCrew"></a></td><td align="center"><a href="https://music.museav.top/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/xianling-music/logo-light.svg" width="80" height="80" alt="仙灵music"></a></td><td align="center"><a href="https://wechat.webkubor.online/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/chat-mood-gen/mark-v4.svg" width="80" height="80" alt="Chat Mood Gen"></a></td><td align="center"><a href="https://wallpaper.webkubor.online/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/wallpaper-generator/mark-v4.svg" width="80" height="80" alt="氛围壁纸工坊"></a></td></tr>
  <tr><td align="center"><a href="https://github.com/webkubor/claude-usage-statusline"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/claude-usage-statusline/mark-v3.svg" width="80" height="80" alt="claude-usage-statusline"></a></td><td align="center"><a href="https://github.com/webkubor/facet"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/facet/mark-v3.svg" width="80" height="80" alt="Facet"></a></td><td align="center"><a href="https://github.com/webkubor/fovea"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/fovea/logo.svg" width="80" height="80" alt="Fovea"></a></td><td align="center"><a href="https://gham.webkubor.online/"><img src="https://img.webkubor.online/brand/gham/favicon.svg" width="80" height="80" alt="GHAM"></a></td><td align="center"><a href="https://github.com/webkubor/free-imgbed"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/free-imgbed/mark-v3.svg" width="80" height="80" alt="free-imgbed"></a></td></tr>
  <tr><td align="center"><a href="https://github.com/webkubor/harnessweight"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/harnessweight/logo.svg" width="80" height="80" alt="HarnessWeight"></a></td><td align="center"><a href="https://museav-ai.github.io/muse-tv/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/muse-tv/mark-v4.svg" width="80" height="80" alt="Muse TV"></a></td><td align="center"><a href="https://scorecard.supercli.site/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/scorecard/mark-v4.svg" width="80" height="80" alt="Scorecard"></a></td><td align="center"><a href="https://github.com/supercli-site/supercli"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/supercli/mark-v3.svg" width="80" height="80" alt="SuperCLI"></a></td><td align="center"><a href="https://github.com/webkubor/vite-plugin-agent-eyes"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/vite-plugin-agent-eyes/mark-v3.svg" width="80" height="80" alt="vite-plugin-agent-eyes"></a></td></tr>
  <tr><td align="center"><a href="https://xiaobai.supercli.site/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/xiaobai-kanban/logo.svg" width="80" height="80" alt="小白看板"></a></td></tr>
</table>
<!-- logo-wall:end -->

[图床标识清单](https://github.com/webkubor/free-imgbed/blob/main/BRAND-ASSETS.md) · [打开完整作品墙](https://webkubor.github.io/logo-brand-designer/#cases) · [查看技能说明](SKILL.md) · [生成离线评审页](references/reuse.md)

代码与文档使用 [MIT 许可证](LICENSE)。案例标识的权利归各产品所有者。详见[法律声明](https://webkubor.github.io/logo-brand-designer/legal/)。
