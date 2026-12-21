# 给米悠悠添加一项技能

先用一句话写下谁在什么情况下会用它，以及用完能拿到什么。想法先记在 [路线图](docs/roadmap.md)，能用的版本再放入技能目录。

## 1 · 建立独立目录

在 `skills/` 下用小写英文和连字符命名。入口叫 `SKILL.md`，开头的 `name` 与目录名相同，`description` 用单行说明触发场景与相邻边界。按需附 `references/`、`scripts/`、`agents/` 或 `assets/`。同一技能的引用都留在自己的目录里。请确认你有权用 MIT 许可证发布该技能，再把仓库根目录的 `LICENSE` 复制到新技能的根目录，保留必要的第三方版权声明。

在 [tools/catalog.json](tools/catalog.json) 增加一项，以技能名为键，填写 `title`、`version`、`when`。有独立指南时用 `guide` 指向技能内的相对路径。没有指南时省略该字段。版本用带引号的数字串，如 `"1.0"`。

## 2 · 生成目录、检查并打包

需要 Python 3.9 或以上，无额外库。在仓库根目录运行以下命令。

```bash
python3 tools/skills.py sync
python3 tools/skills.py check
python3 tools/test_catalog.py
python3 tools/skills.py pack
```

`sync` 更新 README 标记之间的表格、两份插件清单和 `downloads/` 里的单技能 ZIP。`check` 不写文件。`pack` 默认按技能各做一份 ZIP，也可在命令后加名称只打一个。`downloads/` 中的稳定下载地址供分享使用，`dist/` 中带版本号的包只供本地导入。测试脚本在临时副本中试加入一个示例技能，并检查缺失引用和目录不同步等情形。

## 3 · 用一个小任务试用

- 用一条脱敏请求试正常场景，再给一句不该触发的近似请求。
- 换一份没在示例里出现过的材料，看能否独立完成。改版时用同一批请求对照旧版，保留旧版做对的行为。
- 把 ZIP 解到空目录，确认入口和所有本地链接可用。检查结果与临时测试数据留在仓库之外。

## 4 · 记录这次变化

更新技能自己的版本号和目录记录。工具箱发布时同步修改 `VERSION` 与 `UPDATE.json`，后者用一句话写清使用者能看到的变化。再次运行 `sync` 和 `check`。用 `git status --short` 检查新增文件，用 `git diff --cached` 核对实际提交内容。只提交目标文件，排除真实用户数据、账号信息、本机路径、测试记录与临时压缩包。核对 `downloads/` 里由工具生成的包与当前技能逐文件一致，再和源文件一起提交。
