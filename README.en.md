# Logo Brand Designer

**Design a logo with your AI assistant, from monochrome sketches to a transparent SVG.**

A design skill for Codex, Claude Code, and other compatible assistants. Use it to create a product mark, revisit an existing identity, or adapt a mark to a plugin sidebar or browser tab.

[![Release](https://img.shields.io/github/v/release/webkubor/logo-brand-designer)](https://github.com/webkubor/logo-brand-designer/releases/latest) [![Tests](https://github.com/webkubor/logo-brand-designer/actions/workflows/test.yml/badge.svg?branch=main)](https://github.com/webkubor/logo-brand-designer/actions/workflows/test.yml) [![License](https://img.shields.io/github/license/webkubor/logo-brand-designer)](LICENSE) [![Website](https://img.shields.io/badge/Website-GitHub%20Pages-57348d)](https://webkubor.github.io/logo-brand-designer/)

[Website and showcase](https://webkubor.github.io/logo-brand-designer/en/) · [Local review workbench](references/workbench.md) · [Changelog](CHANGELOG.md) · [中文](README.md)

## Quick start

Import the `.skill` file from a GitHub release you can access, or clone the release and run `./install.sh`.

Ask your assistant:

> Use logo-brand-designer for this project. Read the product brief, show me a few monochrome shapes, and wait for my choice before exploring color. Show the selected mark on light and dark backgrounds and at small sizes.

The offline review tools require Python 3.9+.

## How it works

1. Verify the current product identity and theme, then compare monochrome shapes.
2. Fix the chosen outline and compare palettes with documented rationale, real backgrounds, and small sizes.
3. Review texture and the overall brand treatment as separate decisions in the intended product surfaces.
4. Export transparent SVGs, color specifications, and render evidence. Verify the deployed product and asset library before adding a case to the public gallery.

See the [design and acceptance workflow](references/design-workflow.md).

## Logo workstation

```bash
python3 scripts/review_workbench.py serve --workspace ./logo-workspace
```

Create a design in the browser or start and resume the same task from the CLI. Review shape, color, texture, and style separately for each project, including projects started in a batch. [Workbench and CLI guide](references/workbench.md)

## A real review session

This browser screenshot comes from the archived Godbot design exercise. The case preserves three blue and violet concepts and the feedback workflow.

[![Godbot logo concepts and written feedback form](examples/godbot-experiment/screenshots/review.png)](examples/godbot-experiment/README.md)

## Brand mark gallery

<!-- logo-wall:start -->
<table>
  <tr><td align="center"><a href="https://webkubor.github.io/kyvault/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/kyvault/app-preview.png" width="80" height="80" alt="Ky · Kyvault 桌面版"></a></td><td align="center"><a href="https://github.com/webkubor/nativecrew"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/nativecrew/logo.svg" width="80" height="80" alt="NativeCrew"></a></td><td align="center"><a href="https://music.museav.top/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/xianling-music/logo-light.svg" width="80" height="80" alt="仙灵music"></a></td><td align="center"><a href="https://wechat.webkubor.online/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/chat-mood-gen/mark-v4.svg" width="80" height="80" alt="Chat Mood Gen"></a></td><td align="center"><a href="https://wallpaper.webkubor.online/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/wallpaper-generator/mark-v4.svg" width="80" height="80" alt="氛围壁纸工坊"></a></td></tr>
  <tr><td align="center"><a href="https://github.com/webkubor/claude-usage-statusline"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/claude-usage-statusline/mark-v3.svg" width="80" height="80" alt="claude-usage-statusline"></a></td><td align="center"><a href="https://github.com/webkubor/facet"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/facet/mark-v3.svg" width="80" height="80" alt="Facet"></a></td><td align="center"><a href="https://github.com/webkubor/fovea"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/fovea/logo.svg" width="80" height="80" alt="Fovea"></a></td><td align="center"><a href="https://github.com/webkubor/free-imgbed"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/free-imgbed/mark-v3.svg" width="80" height="80" alt="free-imgbed"></a></td><td align="center"><a href="https://github.com/webkubor/harnessweight"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/harnessweight/logo.svg" width="80" height="80" alt="HarnessWeight"></a></td></tr>
  <tr><td align="center"><a href="https://museav-ai.github.io/muse-tv/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/muse-tv/mark-v4.svg" width="80" height="80" alt="Muse TV"></a></td><td align="center"><a href="https://scorecard.supercli.site/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/scorecard/mark-v4.svg" width="80" height="80" alt="Scorecard"></a></td><td align="center"><a href="https://github.com/supercli-site/supercli"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/supercli/mark-v3.svg" width="80" height="80" alt="SuperCLI"></a></td><td align="center"><a href="https://github.com/webkubor/vite-plugin-agent-eyes"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/vite-plugin-agent-eyes/mark-v3.svg" width="80" height="80" alt="vite-plugin-agent-eyes"></a></td><td align="center"><a href="https://xiaobai.supercli.site/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9c732d7cab0c9b4170ce43fc181421fce03acc01/xiaobai-kanban/logo.svg" width="80" height="80" alt="小白看板"></a></td></tr>
</table>
<!-- logo-wall:end -->

[Brand asset catalog](https://github.com/webkubor/free-imgbed/blob/main/BRAND-ASSETS.md) · [Explore the full showcase](https://webkubor.github.io/logo-brand-designer/en/#cases) · [Skill instructions](SKILL.md) · [Offline review guide](references/reuse.md) · [Submit a project](https://github.com/webkubor/logo-brand-designer/issues/new?template=showcase.yml)

Code and documentation use the [MIT license](LICENSE). Product marks belong to their respective owners. See the [legal notice](https://webkubor.github.io/logo-brand-designer/legal/).
