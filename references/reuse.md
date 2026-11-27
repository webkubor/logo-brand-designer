# 独立品牌评审流程

## 三种一行委托

- 新项目：`用 logo-brand-designer 为当前项目做首个 logo；先发现可用工具能力并读取项目资料，交付 token、理念、完整 SVG、独立评审 HTML 与 screenshots/，没有旧图就不填 oldAsset。`
- 重设计：`用 logo-brand-designer 重设计当前项目标识；保留用户确认的识别线索，附真实旧图对照与需要的深底版本，保留独立评审页和标明来源及测试范围的 screenshots/。`
- 既有 token：`用 logo-brand-designer 按我提供的 token、理念与 SVG 完善标识；先沿用并核对来源，把调整建议与已确认要求分开记录，交付离线评审页、完整任务及真实 screenshots/。`

## 工作流与产物

1. 先实际调用当次环境的能力发现工具/工具帮助，按返回结果自主选择可用的浏览器、渲染器与模型。模型调用遵循用户授权及费用限制，不固定型号、分辨率或账号能力；直接写 SVG 不需要生成模型。本次任务禁止付费模型就不调用。工具不可用时记录阻塞，不能把 prompt、任务复制或计划当成调用成功。
2. 读取 README、生产主题与品牌素材，记录每条 token/理念的来源。用户给定、项目既有、素材测量、本次建议分别标注；缺证据写未核验。`userDecisions` 只放真实的用户输入/确认，`recommendations` 放未确认建议，`rationale` 本身不代表批准。
3. 在交付目录内组织 manifest 和本地素材。建议树形为 `delivery/{manifest.json,assets/,review.html,screenshots/}`；manifest 所在目录为输入路径边界。若生产资料在目录外，用 `sources` 的可访问生产链接引用，或按当前任务授权复制必要资料到交付目录；不要用 `../` 绕过边界。测试素材放在临时目录。
4. 用下面的标准库脚本构建页面；它不调用模型、不下载资源、不依赖其它仓库的工具。生成成功仅代表结构检查成功，继续真实渲染及浏览器检查。
5. 在浏览器打开实际生成的 HTML，检查暗/浅/棋盘、32/64/128、旧图缺省、darkAsset 加载、SVG/JSON 下载、完整任务复制。对剪贴板检查结果，不只检查按钮点击。复制拒绝时必须显示“自动复制失败”，提供可手动复制的完整文本；不能返回“已复制”。保存页面和原始素材/manifest，便于后续继续设计。
6. 真实截图保存到该次交付目录 `screenshots/`。截图来自当次打开的评审页/实际渲染器，不拿已有图片冒充截图。交付说明逐项写出文件名、来源页面或渲染命令、素材版本或 SHA-256、背景、图标 CSS px、视口与设备缩放（已知时）、测试动作和结果。至少实际查看浅/深 32px，并保存相应证据；64/128 和棋盘实际做了哪些就写哪些，未做明确列出。脚本不自动生成截图，也不验证输入中的截图声明。

## 构建命令

`SKILL_DIR` 指本次实际读取的 skill 目录；`DELIVERY_DIR` 指独立交付目录。从任何工作目录调用都可以：

```bash
python3 "$SKILL_DIR/scripts/build_review.py" \
  --manifest "$DELIVERY_DIR/manifest.json" \
  --out "$DELIVERY_DIR/review.html"
```

要给用户一张可浏览总览并点开各稿件的评审页，给同一命令加 `--layout studio`。默认的 `document` 保留全文档布局。两种页面都把素材内嵌进单一 HTML 文件。项目详情支持浅底、深底、棋盘背景和 24/32/64/128px。方向键或点按均可切换项目。设计记录、下载与反馈位于下方可展开区。页面无需安装浏览器扩展或启动本地服务；若用户要持续查看进度与提交决定，再选[本地工作台](workbench.md)。

只在用户选择交互评审时为其生成页面；素材结构和实际渲染检查仍独立进行。要标为「现用」，先核对生产页面或发布包实际使用的那一份。

打开时先看方案总览，点任一稿件进入详情。项目详情的现用图从「对照现用图」展开；其他阶段从「查看设计流程」进入。收起流程会回到实际进行中的阶段。完整的交付文件和说明在页底按需展开。首次使用的检查见[交互评审页设计](review-studio-design.md)。

需要 Python 3.9+，没有第三方包。先参考 [manifest-example.json](manifest-example.json) 填真实资料；示例是契约说明，**未附图像和源码占位文件，不能原样运行**。校验失败退出 1，用法错误退出 2，检查通过退出 0；失败不写新的 HTML。若输出位置已有旧页面，失败会保留旧文件，必须根据退出码判断，不得用旧页面声称本次生成通过。`--out` 是调用者明确选择的输出位置，可在 manifest 目录外；只允许 `.html`，不允许覆盖 manifest/素材/来源文件或直接输出到符号链接。

## Manifest 契约

顶层是 `{"projects": [...]}`，非空数组支持多个项目。每个项目：

| 字段 | 约定 |
| --- | --- |
| `id`, `name` | 至少提供一个非空字符串；另一项缺省时沿用，id 不重复。 |
| `sourceFiles` / `sources` | 可同时提供，数组或单字符串；条目为字符串或 `{ "path": "README.md", "label": "…" }` / `{ "url": "https://…", "label": "…" }`。本地条目须存在且在 manifest 目录内；HTTP(S) 只是来源链接，不抓取、不代表已核验。省略会明确显示未记录。 |
| `tokens` | 必填 `primary/accent/onLight/onDark/background`；值为 3/4/6/8 位 hex，background 也可为 `transparent`。前景命名表示相应背景上的图形颜色。可增加其它有来源的 hex token。 |
| `tokenSources` | token 名到非空来源说明的映射；记录分类、生产文件/行号/链接或测量依据。不填时每项显示“未标注来源，未核验”，不会捏造证据。 |
| `rationale` | 字符串或字符串数组；写 1–3 句产品能力与图形之间的联系，标明本次解释或已知来源。缺省显示未记录。 |
| `userDecisions` | 可选字符串/字符串数组，仅真实用户给定/确认的要求。 |
| `recommendations` | 可选字符串/字符串数组，未获确认的建议。 |
| `asset` | 必填本地 `.svg/.png/.webp` 路径；新设计最终交付应为 SVG。 |
| `darkAsset` | 可选，同格式本地路径；缺省或 null 复用 asset。深底切换加载它；棋盘使用主版本。 |
| `oldAsset` | 可选，同格式本地路径；缺省或 null 明确显示无旧图，首次设计合法，不虚填旧图。 |
| `oldAssetLabel` | 可选，需要 `oldAsset`。说明对照图的身份，例如「线上应用现用图标」「上一个配色草案」。未填写时显示「旧图参考」。 |
| `reviewProgress` | 可选。每个项目的设计流程、所选环节、当前阶段与证据。交互评审页可独立查看每个项目的阶段。 |
| `iconAsset` | 可选，同格式本地路径；派生图标固定以 24px 和 16px 预览，不受标志尺寸按钮影响。 |
| `iconDarkAsset` | 可选，同格式本地路径；深底时使用，未提供则使用 `iconAsset`。宿主实际背景和渲染须另行核验。 |

所有本地输入路径以 manifest 目录为根；禁止绝对路径、`..`、Windows 盘符、反斜杠、URL 素材及越界符号链接。单个文件（含 manifest）上限 8 MiB，是评审工具的内存界限。原 JSON 下载保留相对路径，搬迁时须带齐素材；“完整 JSON”另含实际素材 data URI、SVG 全文、SHA-256 和结构检查结果，是离线归档包，并非直接重输给构建器的 manifest。

## 按项目显示设计过程

每个项目可独立设置 `reviewProgress`：

```json
{
  "workflow": "app",
  "include": ["layout", "menu", "interaction", "motion"],
  "current": "interaction",
  "notes": {
    "layout": "确认侧栏布局。",
    "menu": "主导航保留三个入口。",
    "interaction": "正在比对菜单展开和键盘顺序。"
  },
  "evidence": {
    "layout": { "image": "screenshots/layout.png" },
    "interaction": { "prototype": "http://127.0.0.1:4173/" },
    "motion": { "image": "screenshots/menu-motion.webp" }
  }
}
```

- `brand` 阶段为 `audit` 核对现用、`shape` 黑白轮廓、`color` 锁形配色、`application` 应用验证、`release` 定稿上线。
- `app` 阶段为 `layout` 页面布局、`menu` 菜单导航、`interaction` 界面交互、`motion` 动效、`icon` 标识与图标、`acceptance` 整体验收。
- `include` 省略时接入完整流程。可只选择用户委托的环节。阶段说明用于记录事实和下一步，用户确认仍写进 `userDecisions`。
- 轮廓或配色阶段有一稿进入用户确认时，填写 `reviewProgress.decision` 为当前方向名，并提供对应 `asset`。页面显示「待你选择」，可确认当前方向或要求调整。其他阶段不显示确认按钮。离线选择保存于本机浏览器，也可复制给 Agent；它不会自动推进阶段或授权发布。Agent 收到选择后核对素材 SHA-256，再将确认写入 `userDecisions` 并更新本阶段记录。
- 当前是 `shape` 且已填 `decision` 时，可提供 `shapeOptions` 数组。每项写 `{ "name": "方向名称", "asset": "替代轮廓.svg", "note": "这里要观察的形态细节" }`。排除已通过 `asset` 登记的本轮建议，方案名不得重复。总览会把这些稿按项目平铺，每张都能打开原稿及 24px 预览，并标为探索稿。
- 截图支持任意比例 PNG/WebP，动效预览可用动画 WebP。图片内嵌。原型链接必须是 HTTP(S)，仅在用户点击后打开。离线页面可查看已内嵌资料，打开原型需其地址可访问。
- `studio` 模式可先做应用设计记录。应用阶段尚无新标识，或品牌流程只核对现用图时，可以暂缺 `asset` 与 `tokens`。如果有 `oldAsset`，仍会显示现用图及其标签。默认文档式布局仍要求原有素材契约。
- 单做一个项目传一个条目。批量设计传多个条目，每个项目独立记录阶段，可混用两种工作流。可以提交点击意见时使用本地工作台；它是 Logo 形态和配色的确认工具。

## 页面能力与验证边界

HTML 内嵌全部 SVG/PNG/WebP，无 CDN、字体、联网脚本或运行时 fetch。CSP 只允许内嵌且哈希匹配的页面逻辑及 data URI 图像，外部来源只有用户主动点击才访问。输入文本用 DOM `textContent` 展示，SVG 不插入页面 DOM。页面提供背景与 32/64/128 切换、可选新旧图、token 来源、理念、原素材下载（SVG 保留全文）、原 manifest 和完整 JSON 下载；完整任务包含实际 SVG/位图、token 证据、用户决策、未确认建议、页面补充及验证边界。页面补充不会自动持久化，请复制保存。

SVG 采用静态元素/属性白名单：正方 viewBox，存在可访问名称与 title，`role="img"`；拒绝脚本、事件、外链、位图、文字/字体、filter、foreignObject、style/CSS、动画、DTD/实体、非法/缺失/循环内部引用。渐变、裁切、mask 和静态内部引用可用。既有 SVG 若带编辑器元数据或 style，先有依据地清理成自包含 presentation attributes；不静默剥离再假称原文件通过。PNG/WebP 只检查文件头尺寸是否为正方形，不完整解码、不检查像素；页面为位图生成替代文字，位图不适用 XML title/aria 校验，也不能代替最终 SVG。

结构检查不能证明 alpha 透明、非空图、留白、主体比例、颜色是否对应 token 或小尺寸可辨。用 `rsvg-convert` + Pillow 或当次可用等价渲染器检查真实 RGBA 与 alpha 边界，记录实际命令和结果；浏览器截图用于目视背景/尺寸验收。缺工具/未渲染/未目视就明确未完成，不能把 HTML 生成、PNG/WebP 文件头检查或看见棋盘等同像素透明证明。16px、任意彩底、色觉模拟等未做项目同样如实列出。

## 维护与同步

产品展示名为「品牌设计系统」，`logo-brand-designer` 是 Agent 安装和调用标识。以独立仓库为维护来源。仅同步当前任务指定的安装副本；对将覆盖的既有文件先读取并理解差异，再同步 `SKILL.md`、`scripts/`、`references/` 的对应文件，检查内容一致。不要删除安装目录内额外的用户文件。提交、推送与发布按当前任务授权执行。
