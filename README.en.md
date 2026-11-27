# Brand Design System

A workflow for designing and reviewing logos, theme colors, and visual styles, from the first directions to a mark verified in the product.

[Shipped marks showcase](https://webkubor.github.io/logo-brand-designer/en/#cases) · [中文](README.md) · [Legal notice](https://webkubor.github.io/logo-brand-designer/legal/)

## Install and use

Install the `logo-brand-designer` entry point for Codex, Claude Code, or another compatible agent.

```bash
npx skills add webkubor/logo-brand-designer
```

You can also clone this repository and run `./install.sh`. The offline review generator uses the Python 3.9+ standard library.

Ask your agent to use **logo-brand-designer**, inspect the product's brand material, show monochrome directions, then explore color on the selected shape. Approve the design after seeing the mark on light and dark backgrounds and at small sizes.

**Optional interactive review.** Browse all directions first, then open individual designs to compare artwork across backgrounds and sizes. Ask for assets only when you want the files.

[Agent instructions](SKILL.md) · [Offline review guide](references/reuse.md) · [Local review workbench](references/workbench.md) · [Changelog](CHANGELOG.md)

Code and documentation are available under [MIT](LICENSE).
