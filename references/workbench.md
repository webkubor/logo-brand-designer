# Logo 工作台

人和 AI 可以通过网页或 CLI 发起任务，并用同一个任务 ID 接续。工作台保存每个项目的需求、候选、阶段确认与建议。批次里的项目共享批次 ID，各自推进。

## 托管工作台

打开 [MUSE AV Logo 工作台](https://museav.top/logo-workstation)，用 MUSE AV 账号登录。在网页发起设计，或把任务 UUID 交给 Agent 接续。每个项目由评审者在浏览器依次确认形态、配色、质感和风格。草稿和候选在工作台评审，公开展示须经实装验收并获准。

在 MUSE AV 账号中取得具备 `logo:design` 权限、以 `sk-agent_` 开头的 Agent token。通过凭据管理器把 token 注入环境变量 `MUSEAV_LOGO_AGENT_TOKEN`。CLI 固定连接 `https://manager.museav.top/api/logo-design`，遇到重定向会停止请求。`--url` 仅用于本机模式。

```bash
python3 scripts/review_workbench.py start --hosted --name "我的项目" --brief "更新应用侧栏标识"
python3 scripts/review_workbench.py start --hosted --batch projects.json
python3 scripts/review_workbench.py jobs --hosted
python3 scripts/review_workbench.py resume TASK_UUID --hosted
python3 scripts/review_workbench.py submit TASK_UUID --hosted --stage shape --revision 0 --manifest ./design/shape.json
python3 scripts/review_workbench.py note --hosted --job TASK_UUID --stage shape --message "已检查小尺寸轮廓"
```

将 `TASK_UUID` 换成浏览器或 `start` 返回的任务 ID。每次提交按 `resume` 返回的 `stage` 和 `revision` 填值，示例中的 `shape` 和 `0` 对应刚创建的任务。`note` 的 `--job` 在托管模式必填。

托管模式在本机按[评审 manifest](reuse.md)校验候选，再将编号、名称、设计理由、token、SVG 内容和可选的深底 SVG 内容发往服务。素材路径、manifest 路径及来源资料留在本机。

## 启动本地工作台

在仓库目录用 Python 3.9+ 运行：

```bash
python3 scripts/review_workbench.py serve --workspace ./logo-workspace
```

打开终端显示的地址。点「发起设计」录入名称和需求。添加多个项目后可以一起发起。打开已有项目可以查看任务 ID 与接续命令。进度保存在工作目录的 `designs.sqlite3`，用同一目录重启即可恢复。服务监听本机 `127.0.0.1`，同一电脑的浏览器与 CLI 共用地址。

## 用 CLI 发起和接续本地任务

```bash
python3 scripts/review_workbench.py start --name "我的项目" --brief "更新应用侧栏标识，沿用深色工作台"
python3 scripts/review_workbench.py start --batch projects.json
python3 scripts/review_workbench.py jobs
python3 scripts/review_workbench.py resume TASK_ID
```

`projects.json` 是对象数组，例如 `[{"name":"项目 A","brief":"设计需求"},{"name":"项目 B","brief":"设计需求"}]`。如果服务运行在其他本机端口，在命令后加 `--url http://127.0.0.1:端口`。网页创建和 CLI 创建都返回相同类型的任务记录。AI 根据 `resume` 的需求、当前 `stage`、已确认方案和 `revision` 继续设计。

## 提交本地候选和确认

按[评审 manifest](reuse.md)为当前项目和环节准备候选。清单内的 `projects` 表示该**轮的一组方案**，与发起任务时的批次是两回事。为每个方案提供 SVG、编号、名称、设计理由和 token。工作台将候选的实际 SVG 和设计理由保存在任务中，源文件之后的修改需要重新提交才会进入评审。

```bash
python3 scripts/review_workbench.py submit TASK_ID --stage shape --revision 0 --manifest ./design/shape.json
python3 scripts/review_workbench.py note --job TASK_ID --stage shape --message "已按当前侧栏尺寸检查轮廓"
```

网页同屏对比候选，先选中，再点击确认。确认顺序为形态 `shape`、配色 `color`、质感 `texture`、风格 `style`。每轮提交前重新读取 `revision`。配色从已确认 SVG 直接调整，保留其路径、视口和几何属性。更换或撤回前序选择时，受影响的后序方案和确认失效，历史决定仍可在进度记录中回看。

切换预览背景时使用同一份标识。确认风格后，可下载该方案的 SVG，独立深底变体单列。项目实装、图床和对外展示审批按[分阶段设计与验收](design-workflow.md)执行。

## 旧版单任务评审

用一个浏览器页面看形态、配色和最终确认。页面从本地读取评审 manifest，进度和选择保存到独立 JSON。服务用 Python 3.9+ 标准库，运行于 macOS 或 Linux。

## 开始一个项目

为形态和配色各准备一份[评审 manifest](reuse.md)。每份清单包含该阶段候选及素材。配色清单应使用已确认的形态。配色文件尚未生成时，可以先填写未来会用的文件路径。

在 Skill 仓库运行：

```bash
python3 scripts/review_workbench.py serve \
  --title "我的项目 · Logo 评审" \
  --shape-manifest ./design/shape.json \
  --color-manifest ./design/color.json \
  --state ./design/review-state.json
```

打开命令显示的本机地址。顶部阶段栏显示候选数和已确认的名称，右侧时间线显示每次进度、选择和评审者建议。可在页面“补充建议”输入框直接记录当前阶段意见，最多 500 字；意见保存在独立状态 JSON，并显示在时间线上。也可继续用下方 CLI 命令追加进度说明。先确认形态，再确认配色，最后单独确认定稿。更换上游选择会清除受影响的后续确认。定稿阶段使用经过透明度验收的 SVG。浅色、透明网格和深色只影响页面预览，下载的是原 SVG。

## 让 Agent 更新进度

每次产出或修改一批候选后，Agent 追加一条进度消息：

```bash
python3 scripts/review_workbench.py note \
  --stage color \
  --message "已根据确认的形态补齐三个配色候选。"
```

保持页面打开，新记录会自动显示。切换端口时，`note` 用 `--url` 指明服务地址。重启服务时继续传入同一个状态文件，即可恢复记录。

服务只监听 `127.0.0.1`。设计资料、候选图和选择都在本机。
