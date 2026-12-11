<h1 align="center"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@main/projects/logo-brand-designer/mark-v3.svg" width="40" height="40" align="absmiddle" alt=""> Logo Brand Designer</h1>

<p align="center"><a href="README.md">简体中文</a> / <strong>English</strong></p>

<p align="center">An open-source logo skill for Codex and Claude Code: pick monochrome shapes, review palettes, and ship transparent 1:1 SVGs.</p>

<p align="center">
  <a href="https://github.com/webkubor/logo-brand-designer/releases"><img alt="Latest release" src="https://img.shields.io/github/v/release/webkubor/logo-brand-designer?style=flat"></a>
  <a href="https://github.com/webkubor/logo-brand-designer/actions/workflows/test.yml?query=branch%3Amain"><img alt="Tests on main" src="https://github.com/webkubor/logo-brand-designer/actions/workflows/test.yml/badge.svg?branch=main"></a>
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/github/license/webkubor/logo-brand-designer?style=flat"></a>
  <a href="https://webkubor.github.io/logo-brand-designer/en/"><img alt="Website" src="https://img.shields.io/badge/Website-GitHub%20Pages-57348d?style=flat"></a>
</p>

<p align="center">
  <strong><a href="#quick-start">Download / Install</a></strong> · <a href="https://museav.top/logo-workstation">Logo Workstation</a> · <a href="https://webkubor.github.io/logo-brand-designer/en/#cases">Showcase</a> · <a href="CHANGELOG.md">Changelog</a> · <a href="LICENSE">MIT</a>
</p>

[![Four-stage monochrome shape exploration and candidate review board](assets/quality-reference/shape-exploration.png)](https://webkubor.github.io/logo-brand-designer/en/#cases)

## Why this skill

Prompting an AI assistant directly for a logo usually produces generic rounded-square icons, orbits, or wordmarks tied to missing system fonts. `logo-brand-designer` enforces a structured brand workflow: validate a distinct monochrome silhouette first, compare palettes on real light/dark surfaces at 16px–32px sizes, and deliver transparent outline-path SVGs backed by review evidence across 16 live products in the gallery below.

## Quick start

The current release is **v0.10.1**. Download and import [logo-brand-designer-0.10.1.skill](https://github.com/webkubor/logo-brand-designer/releases/download/v0.10.1/logo-brand-designer-0.10.1.skill), or copy the pinned version to your local skills directory.

```bash
git clone --branch v0.10.1 --depth 1 https://github.com/webkubor/logo-brand-designer.git logo-brand-designer-0.10.1
cd logo-brand-designer-0.10.1
./install.sh --copy
```

Ask your assistant:

> Use logo-brand-designer for this project. Read the product brief, show me a few monochrome shapes, and wait for my choice before exploring color. Show the selected mark on light and dark backgrounds and at small sizes.

The CLI and offline review tools require Python 3.9+. Run `./install.sh --list` to see install locations.

## How it works

1. Verify the current product identity and theme, then compare monochrome shapes.
2. Fix the chosen outline and compare palettes with documented rationale, real backgrounds, and small sizes.
3. Review texture and the overall brand treatment as separate decisions in the intended product surfaces.
4. Confirm the final design and export the transparent SVG, color specifications, and render evidence. After an authorized release, verify each live placement and archive only the assets in use. Add one gallery card per project, linking directly to its official site.

See the [design and acceptance workflow](references/design-workflow.md).

## Hosted Logo Workstation

Sign in with your MUSE AV account at the [Logo Workstation](https://museav.top/logo-workstation) to start one design or a batch. Share the task UUID with your agent so it can read the brief, submit candidates, and record progress. Reviewers confirm shape, color, texture, and style in the browser.

Create an Agent token with the `logo:design` scope in your [MUSE AV developer settings](https://museav.top/account?tab=developer). Supply it in `MUSEAV_LOGO_AGENT_TOKEN`. Commands with `--hosted` connect to `https://manager.museav.top`.

```bash
python3 scripts/review_workbench.py start --hosted --name "My project" --brief "Update the app sidebar mark"
python3 scripts/review_workbench.py jobs --hosted
python3 scripts/review_workbench.py resume TASK_UUID --hosted
python3 scripts/review_workbench.py submit TASK_UUID --hosted --stage shape --revision 0 --manifest ./design/shape.json
python3 scripts/review_workbench.py note --hosted --job TASK_UUID --stage shape --message "Checked the outline at small sizes"
```

The example uses the shape stage of a new task. For an existing task, read its current `stage` and `revision` with `resume` before submitting. Use `start --hosted --batch projects.json` to create a batch. Submissions upload the candidate SVG contents. See the [workstation and CLI guide](references/workbench.md) for all options.

## Local and legacy review

```bash
python3 scripts/review_workbench.py serve --workspace ./logo-workspace
```

Open the loopback address printed in the terminal to create a design, or start, list, and resume tasks from the same CLI. Existing single-task reviews still use [`serve --state`](references/workbench.md#旧版单任务评审). See the [offline review guide](references/reuse.md) for standalone review pages.

## Brand mark gallery

The gallery features marks that are deployed, accepted, and cleared for public display. Drafts and candidates are reviewed in the workstation.

**GHAM** approved the smoke-purple H, then verified it on the production sign-in page, signed-in sidebar, and browser tab. The image library contains the two assets in active use. The GHAM card below opens the official site. [Transparent mark](https://img.webkubor.online/brand/gham/logo.svg) · [Browser tab icon](https://img.webkubor.online/brand/gham/favicon.svg) · [Delivery workflow](SKILL.md#上线验收与现役归档)

<!-- logo-wall:start -->
<table>
  <tr><td align="center"><a href="https://webkubor.github.io/kyvault/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/projects/kyvault/app-preview.png" width="80" height="80" alt="Ky · Kyvault 桌面版"></a></td><td align="center"><a href="https://github.com/webkubor/nativecrew"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/nativecrew/logo.svg" width="80" height="80" alt="NativeCrew"></a></td><td align="center"><a href="https://music.museav.top/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/projects/xianling-music/logo-light.svg" width="80" height="80" alt="仙灵music"></a></td><td align="center"><a href="https://wechat.webkubor.online/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/projects/chat-mood-gen/mark-v4.svg" width="80" height="80" alt="Chat Mood Gen"></a></td><td align="center"><a href="https://wallpaper.webkubor.online/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/projects/wallpaper-generator/mark-v4.svg" width="80" height="80" alt="氛围壁纸工坊"></a></td></tr>
  <tr><td align="center"><a href="https://github.com/webkubor/claude-usage-statusline"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/projects/claude-usage-statusline/mark-v3.svg" width="80" height="80" alt="claude-usage-statusline"></a></td><td align="center"><a href="https://github.com/webkubor/facet"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/projects/facet/mark-v3.svg" width="80" height="80" alt="Facet"></a></td><td align="center"><a href="https://github.com/webkubor/fovea"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/projects/fovea/logo.svg" width="80" height="80" alt="Fovea"></a></td><td align="center"><a href="https://gham.webkubor.online/"><img src="https://img.webkubor.online/brand/gham/favicon.svg" width="80" height="80" alt="GHAM"></a></td><td align="center"><a href="https://github.com/webkubor/free-imgbed"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/projects/free-imgbed/mark-v3.svg" width="80" height="80" alt="free-imgbed"></a></td></tr>
  <tr><td align="center"><a href="https://github.com/webkubor/harnessweight"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/projects/harnessweight/logo.svg" width="80" height="80" alt="HarnessWeight"></a></td><td align="center"><a href="https://museav-ai.github.io/muse-tv/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/projects/muse-tv/mark-v4.svg" width="80" height="80" alt="Muse TV"></a></td><td align="center"><a href="https://scorecard.supercli.site/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/projects/scorecard/mark-v4.svg" width="80" height="80" alt="Scorecard"></a></td><td align="center"><a href="https://github.com/supercli-site/supercli"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/projects/supercli/mark-v3.svg" width="80" height="80" alt="SuperCLI"></a></td><td align="center"><a href="https://github.com/webkubor/vite-plugin-agent-eyes"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/projects/vite-plugin-agent-eyes/mark-v3.svg" width="80" height="80" alt="vite-plugin-agent-eyes"></a></td></tr>
  <tr><td align="center"><a href="https://xiaobai.supercli.site/"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@9b5c13159135b60f4a6b0bb2b3a4b74598031640/projects/xiaobai-kanban/logo.svg" width="80" height="80" alt="小白看板"></a></td></tr>
</table>
<!-- logo-wall:end -->

[Brand asset catalog](https://github.com/webkubor/free-imgbed/blob/main/BRAND-ASSETS.md) · [Explore the full showcase](https://webkubor.github.io/logo-brand-designer/en/#cases) · [Skill instructions](SKILL.md) · [Offline review guide](references/reuse.md)

Code and documentation use the [MIT license](LICENSE). Product marks belong to their respective owners. See the [legal notice](https://webkubor.github.io/logo-brand-designer/legal/).
