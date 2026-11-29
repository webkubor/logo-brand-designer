# Logo Brand Designer

**从黑白轮廓到透明底 SVG，和你的 AI 助手一起把 Logo 做出来。**

这是给 Codex、Claude Code 等 AI 助手使用的设计技能。适合给新产品设计 Logo、更新旧标识，或把现有标识适配到插件侧栏和浏览器标签。

[![Release](https://img.shields.io/github/v/release/webkubor/logo-brand-designer)](https://github.com/webkubor/logo-brand-designer/releases/latest) [![Tests](https://github.com/webkubor/logo-brand-designer/actions/workflows/test.yml/badge.svg?branch=main)](https://github.com/webkubor/logo-brand-designer/actions/workflows/test.yml) [![License](https://img.shields.io/github/license/webkubor/logo-brand-designer)](LICENSE) [![Website](https://img.shields.io/badge/Website-GitHub%20Pages-57348d)](https://webkubor.github.io/logo-brand-designer/)

[官网与作品墙](https://webkubor.github.io/logo-brand-designer/) · [本地评审工作台](references/workbench.md) · [更新记录](CHANGELOG.md) · [English](README.en.md)

## 开始设计

从有访问权限的 GitHub Release 下载 `.skill` 文件导入。也可以克隆对应版本后运行 `./install.sh`。

安装后，在项目里告诉你的 AI 助手：

> 用 logo-brand-designer 给这个项目设计 Logo。先读产品介绍，给我几种黑白轮廓。等我选定形态后再试配色，最后给我看深浅背景和小尺寸的效果。

用 `./install.sh --list` 查看安装位置。离线评审工具需要 Python 3.9+。

## 从候选到交付

1. **看产品、选形。** 核对实际使用的标识与主题背景，再并排比较黑白候选。
2. **定色。** 保持已选轮廓，比较配色依据、实际底色和小尺寸效果。
3. **确认质感和整体风格。** 分别看材质细节和标识在真实使用场景里的搭配。
4. **实装验收。** 交付透明 SVG、颜色规范与真实截图。项目和素材库同步后，再登记已上线案例。

[查看分阶段设计与验收](references/design-workflow.md)。

## 打开 Logo 工作台

```bash
python3 scripts/review_workbench.py serve --workspace ./logo-workspace
```

在浏览器发起设计，或用 CLI 发起、查找和接续同一个任务。单个与批量都支持形态、配色、质感、风格的逐步确认。[工作台与 CLI 使用说明](references/workbench.md)

## 看一次真实评审

下图是 Godbot 标识探索当时的浏览器截图。三款蓝紫候选和评审意见都保存在归档示例里，可用来走一遍选形、配色、比较和文字反馈。

[![Godbot 标识候选与文字反馈输入框](examples/godbot-experiment/screenshots/review.png)](examples/godbot-experiment/README.md)

## 品牌标识作品墙

<!-- logo-wall:start -->
<table>
  <tr><td align="center"><a href="https://webkubor.github.io/kyvault/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/kyvault/app-preview.png" width="80" height="80" alt="Ky · Kyvault 桌面版"></a></td><td align="center"><a href="https://github.com/webkubor/nativecrew"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/nativecrew/logo.svg" width="80" height="80" alt="NativeCrew"></a></td><td align="center"><a href="https://music.museav.top/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/xianling-music/logo-light.svg" width="80" height="80" alt="仙灵music"></a></td><td align="center"><a href="https://wechat.webkubor.online/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/chat-mood-gen/mark-v4.svg" width="80" height="80" alt="Chat Mood Gen"></a></td><td align="center"><a href="https://wallpaper.webkubor.online/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/wallpaper-generator/mark-v4.svg" width="80" height="80" alt="氛围壁纸工坊"></a></td></tr>
  <tr><td align="center"><a href="https://github.com/webkubor/claude-usage-statusline"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/claude-usage-statusline/mark-v3.svg" width="80" height="80" alt="claude-usage-statusline"></a></td><td align="center"><a href="https://github.com/webkubor/facet"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/facet/mark-v3.svg" width="80" height="80" alt="Facet"></a></td><td align="center"><a href="https://github.com/webkubor/fovea"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/fovea/logo.svg" width="80" height="80" alt="Fovea"></a></td><td align="center"><a href="https://github.com/webkubor/free-imgbed"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/free-imgbed/mark-v3.svg" width="80" height="80" alt="free-imgbed"></a></td><td align="center"><a href="https://github.com/webkubor/harnessweight"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/harnessweight/logo.svg" width="80" height="80" alt="HarnessWeight"></a></td></tr>
  <tr><td align="center"><a href="https://museav-ai.github.io/muse-tv/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/muse-tv/mark-v4.svg" width="80" height="80" alt="Muse TV"></a></td><td align="center"><a href="https://scorecard.supercli.site/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/scorecard/mark-v4.svg" width="80" height="80" alt="Scorecard"></a></td><td align="center"><a href="https://github.com/supercli-site/supercli"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/supercli/mark-v3.svg" width="80" height="80" alt="SuperCLI"></a></td><td align="center"><a href="https://github.com/webkubor/vite-plugin-agent-eyes"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/vite-plugin-agent-eyes/mark-v3.svg" width="80" height="80" alt="vite-plugin-agent-eyes"></a></td><td align="center"><a href="https://xiaobai.supercli.site/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/xiaobai-kanban/logo.svg" width="80" height="80" alt="小白看板"></a></td></tr>
</table>
<!-- logo-wall:end -->

[图床标识清单](https://github.com/webkubor/free-imgbed/blob/main/BRAND-ASSETS.md) · [打开完整作品墙](https://webkubor.github.io/logo-brand-designer/#cases) · [查看技能说明](SKILL.md) · [生成离线评审页](references/reuse.md) · [提交社区作品](https://github.com/webkubor/logo-brand-designer/issues/new?template=showcase.yml)

代码与文档使用 [MIT 许可证](LICENSE)。案例标识的权利归各产品所有者。详见[法律声明](https://webkubor.github.io/logo-brand-designer/legal/)。
