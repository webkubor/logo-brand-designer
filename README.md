<h1 align="center"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@main/projects/logo-brand-designer/mark-v3.svg" width="40" height="40" align="absmiddle" alt=""> Logo Brand Designer</h1>

<p align="center"><strong>简体中文</strong> / <a href="README.en.md">English</a></p>

<p align="center">给 Codex、Claude Code 等 AI 助手的开源品牌标识设计技能：从黑白轮廓、配色评审到透明底 1:1 SVG 与应用图标。</p>

<p align="center">
  <a href="https://github.com/webkubor/logo-brand-designer/releases"><img alt="最新版本" src="https://img.shields.io/github/v/release/webkubor/logo-brand-designer?style=flat"></a>
  <a href="https://github.com/webkubor/logo-brand-designer/actions/workflows/test.yml?query=branch%3Amain"><img alt="main 分支测试状态" src="https://github.com/webkubor/logo-brand-designer/actions/workflows/test.yml/badge.svg?branch=main"></a>
  <a href="LICENSE"><img alt="MIT 许可证" src="https://img.shields.io/github/license/webkubor/logo-brand-designer?style=flat"></a>
  <a href="https://webkubor.github.io/logo-brand-designer/"><img alt="作品展台" src="https://img.shields.io/badge/Website-GitHub%20Pages-57348d?style=flat"></a>
</p>

<p align="center">
  <strong><a href="#开始设计">下载 / 安装</a></strong> · <a href="https://museav.top/logo-workstation">Logo 工作台</a> · <a href="https://webkubor.github.io/logo-brand-designer/#cases">作品墙</a> · <a href="CHANGELOG.md">更新记录</a> · <a href="LICENSE">MIT</a>
</p>

[![四阶段品牌标识评审展板：黑白轮廓探索与候选对比](assets/quality-reference/shape-exploration.png)](https://webkubor.github.io/logo-brand-designer/#cases)

## 解决什么问题

直接让 AI 生成项目 Logo，通常会得到渐变圆角方底板、星芒圆环这类通用图形，或是换台机器就走样的系统字体字标。`logo-brand-designer` 把专业品牌设计流程固化为可执行的 Agent Skill：先过「一个想法 / 换名测试 / 记忆点」三问与黑白剪影评审，再核对深浅底与 16px/32px 小尺寸表现，最后交付可复现的透明底 SVG 与实装截图。目前已实装并公开展示在下方作品墙中的项目包括 Kyvault、NativeCrew、Scorecard、SuperCLI 等 16 个开源与独立产品。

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
  <tr><td align="center"><a href="https://webkubor.github.io/kyvault/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/projects/kyvault/app-preview.png" width="80" height="80" alt="Ky · Kyvault 桌面版"></a></td><td align="center"><a href="https://github.com/webkubor/nativecrew"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/nativecrew/logo.svg" width="80" height="80" alt="NativeCrew"></a></td><td align="center"><a href="https://music.museav.top/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/projects/xianling-music/logo-light.svg" width="80" height="80" alt="仙灵music"></a></td><td align="center"><a href="https://wechat.webkubor.online/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/projects/chat-mood-gen/mark-v4.svg" width="80" height="80" alt="Chat Mood Gen"></a></td><td align="center"><a href="https://wallpaper.webkubor.online/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/projects/wallpaper-generator/mark-v4.svg" width="80" height="80" alt="氛围壁纸工坊"></a></td></tr>
  <tr><td align="center"><a href="https://github.com/webkubor/claude-usage-statusline"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/projects/claude-usage-statusline/mark-v3.svg" width="80" height="80" alt="claude-usage-statusline"></a></td><td align="center"><a href="https://github.com/webkubor/facet"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/projects/facet/mark-v3.svg" width="80" height="80" alt="Facet"></a></td><td align="center"><a href="https://github.com/webkubor/fovea"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/projects/fovea/logo.svg" width="80" height="80" alt="Fovea"></a></td><td align="center"><a href="https://gham.webkubor.online/"><img src="https://img.webkubor.online/brand/gham/favicon.svg" width="80" height="80" alt="GHAM"></a></td><td align="center"><a href="https://github.com/webkubor/free-imgbed"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/projects/free-imgbed/mark-v3.svg" width="80" height="80" alt="free-imgbed"></a></td></tr>
  <tr><td align="center"><a href="https://github.com/webkubor/harnessweight"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/projects/harnessweight/logo.svg" width="80" height="80" alt="HarnessWeight"></a></td><td align="center"><a href="https://museav-ai.github.io/muse-tv/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/projects/muse-tv/mark-v4.svg" width="80" height="80" alt="Muse TV"></a></td><td align="center"><a href="https://scorecard.supercli.site/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/projects/scorecard/mark-v4.svg" width="80" height="80" alt="Scorecard"></a></td><td align="center"><a href="https://github.com/supercli-site/supercli"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/projects/supercli/mark-v3.svg" width="80" height="80" alt="SuperCLI"></a></td><td align="center"><a href="https://github.com/webkubor/vite-plugin-agent-eyes"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/projects/vite-plugin-agent-eyes/mark-v3.svg" width="80" height="80" alt="vite-plugin-agent-eyes"></a></td></tr>
  <tr><td align="center"><a href="https://xiaobai.supercli.site/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/projects/xiaobai-kanban/logo.svg" width="80" height="80" alt="小白看板"></a></td></tr>
</table>
<!-- logo-wall:end -->

[图床标识清单](https://github.com/webkubor/free-imgbed/blob/main/BRAND-ASSETS.md) · [打开完整作品墙](https://webkubor.github.io/logo-brand-designer/#cases) · [查看技能说明](SKILL.md) · [生成离线评审页](references/reuse.md)

代码与文档使用 [MIT 许可证](LICENSE)。案例标识的权利归各产品所有者。详见[法律声明](https://webkubor.github.io/logo-brand-designer/legal/)。
