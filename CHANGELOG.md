# 更新记录

## [0.10.2] - 2026-12-18

### 新增特性

作品墙新增 WK、Lite Browser、Wicket、MUSE AV、Bloom、GitHub Hot Rank、VoxFlow 和 Logo Brand Designer，共 24 个案例。

### 体验与性能优化

中英文 README 把作品放到安装说明前。技能包自带标识，离线也能查看。

### 缺陷修复

修复图床迁移后 14 张作品图失效的问题。项目地址不可用时，点击作品可查看归档原图。

### 破坏性变更与迁移

现有评审记录和工作台配置无需迁移。

### 安装与升级

下载并导入 [logo-brand-designer-0.10.2.skill](https://github.com/webkubor/logo-brand-designer/releases/download/v0.10.2/logo-brand-designer-0.10.2.skill)。

## [0.10.1] - 2026-11-30

### 新增特性

- 技能包收录 GHAM 烟紫色标识的实装案例，涵盖登录页、登录后侧栏和浏览器标签验证。

### 体验与性能优化

- 技能按四步交付：确认定稿，获准后上线实测，只归档现役标识，作品墙一项目一卡直链官网。

### 缺陷修复

- 中英文 README 的下载入口已指向包含新流程的技能包。

### 破坏性变更与迁移

- 兼容已有工作台、CLI 和评审记录。

### 安装与升级

下载并导入 [logo-brand-designer-0.10.1.skill](https://github.com/webkubor/logo-brand-designer/releases/download/v0.10.1/logo-brand-designer-0.10.1.skill)。

## [0.10.0] - 2026-11-29

- `start`、`jobs`、`resume`、`submit` 和 `note` 新增 `--hosted`，支持在 MUSE AV 托管工作台发起和接续任务、提交 SVG 候选及记录进度。
- 评审者在浏览器依次确认形态、配色、质感、风格。本地多任务工作台、旧版单任务服务及离线评审页仍可使用。
- 双语 README 提供固定版本的复制安装和 `.skill` 下载入口，公开作品墙展示实装验收并获准公开的作品。

## [0.9.0] - 2026-11-29

- 明确产品核对、形态、配色、质感、整体风格和实装验收。每阶段有并排候选、设计理由和确认记录，批量评审逐项目保留进度。
- 补充现役品牌与新项目的主题区分、默认四组配色、色彩空间与实际对比验证。固定标识的背景对比使用同一素材，主题变体单独确认。
- 明确项目、图床和真实槽位均验收后，才将现役标识登记到成果展示。增加 Chat Mood Gen、Scorecard 和 Muse TV 的设计复盘。
- 原评审 manifest 和 CLI 兼容。现有本地工作台继续记录形态、配色与定稿。质感和整体风格可用独立评审页。

使用有权限的仓库访问方式安装，或在支持导入 Skill 的工具中导入本版 `logo-brand-designer-0.9.0.skill`。

## [0.8.0] - 2026-11-25

> **一句话摘要**：在评审页记录阶段建议，定稿后按项目既有流程归集素材并核验交付结果。

### ✨ 新增特性 (What's New)

- 本地评审工作台增加“补充建议”输入框，可直接保存当前阶段的意见，并在时间线上回看；每条最多 500 字。
- 技能的最终交付增加素材归集步骤：项目已指定素材库时，沿用已有 CLI、目录与索引规则，提交适合分发的定稿素材，并记录实际路径与链接。没有指定素材库时仍保留本地交付，不引入新的云服务依赖。

### ⚡️ 体验与性能优化 (Improvements)

- 归集时保留母版、manifest、评审页和真实截图的来源记录；相同素材复用已有来源，新版本使用新路径，便于后续项目引用。

### 🐛 缺陷修复 (Bug Fixes)

- 交付指令要求分别核验本地入库、远端推送和链接内容，避免将 CLI 打印链接误报为已发布；不把未批准候选或受限资料随正式素材公开上传。

### ⚠️ 破坏性变更与迁移 (Breaking Changes & Migration)

- 无破坏性变更（100% 向后兼容）。现有评审 manifest 可继续使用，素材库按当前项目配置选择。

### 📦 安装与升级 (Install & Upgrade)

支持导入 Skill 的工具可下载本版的 `logo-brand-designer-0.8.0.skill`。也可安装指定版本；以下源码安装方式需要已配置 GitHub SSH：

```bash
git clone --branch v0.8.0 git@github.com:webkubor/logo-brand-designer.git logo-brand-designer-0.8.0
cd logo-brand-designer-0.8.0
./install.sh --copy
```

## [0.7.2] - 2026-11-24

> **一句话摘要**：在本地工作台分阶段确认 Logo，从黑白轮廓、深浅底配色一路收到透明 SVG 定稿。

### ✨ 新增特性 (What's New)

- 新增[本地 Logo 评审工作台](https://github.com/webkubor/logo-brand-designer/blob/v0.7.2/references/workbench.md)。可记录形态、配色和定稿选择，切换浅底、深底与透明网格，下载原始 SVG。进度和决定保存在本机，重启后可恢复。
- [品牌设计官网](https://webkubor.github.io/logo-brand-designer/#journey)展示 NativeCrew 和仙灵music 的实际设计过程，[社区展台](https://webkubor.github.io/logo-brand-designer/showcase/)开放作品投稿。

### ⚡️ 体验与性能优化 (Improvements)

- 新增黑白轮廓与配色参考。确定轮廓后以原稿为母版比较色层、渐变和深浅底效果。
- 字标验收增加轮廓化要求。派生图标按真实相邻颜色检查对比度，并在实际宿主中核对显示。

### 🐛 缺陷修复 (Bug Fixes)

- 修复仙灵music 案例链接与社交分享图，使案例指向独立产品站。

### ⚠️ 破坏性变更与迁移 (Breaking Changes & Migration)

- 无破坏性变更（100% 向后兼容）。现有评审 manifest 可继续使用，本地工作台是可选入口。

### 📦 安装与升级 (Install & Upgrade)

支持导入 Skill 的工具可直接下载本页的 `logo-brand-designer-0.7.2.skill`。也可安装指定版本：

```bash
git clone --branch v0.7.2 https://github.com/webkubor/logo-brand-designer.git logo-brand-designer-0.7.2
cd logo-brand-designer-0.7.2
./install.sh --copy
```

## [0.6.0] - 2026-11-10

> 在已有品牌基础上设计应用图标，并在评审页检查深浅主题的小尺寸效果。

### ✨ 新增特性 (What's New)

- 增加侧栏图标、应用图标和 favicon 的派生流程，核实宿主渲染方式、背景、主题及实际尺寸。
- 离线评审页支持 `iconAsset` 和可选的 `iconDarkAsset`，同时展示 16px 与 24px 预览。

### ⚡️ 体验与性能优化 (Improvements)

- 补充英文使用说明、Agent 索引和技能触发边界用例。

### 🐛 缺陷修复 (Bug Fixes)

- 解释独立 SVG 作为图片加载时不会继承宿主文字颜色，避免误判深色主题图标。
- 修复 CI 系统升级导致 Python 3.9 测试环境不可用的问题。

### ⚠️ 破坏性变更与迁移 (Breaking Changes & Migration)

- 本版新增 manifest 字段均为可选；评审页预览仍需结合实际宿主截图验收。

### 📦 安装与升级 (Install & Upgrade)

```bash
git clone https://github.com/webkubor/logo-brand-designer.git
cd logo-brand-designer
./install.sh
```
