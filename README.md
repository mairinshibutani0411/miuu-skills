# miuu-skills ｜ 米悠悠的 AI 技能集

**AI 帮你做完了这一次。下次遇到同样的问题，你能早点看出哪里不对吗？**

我是米悠悠。我把自己和 AI 一起工作时反复用到的方法，整理成一套可以带走的中文 Skill。每个 Skill 都是一份写给 AI 的工作说明，告诉它什么时候该提问、什么时候该示范、什么时候该停下来等你试。

第一款技能是 **miuu Learning Assistant V3.4**。拿一条改了三遍的文案、一张总被退回的需求表，或者一款你拿不准要不要学的新工具，就能开始。

**[免安装试练](#免安装试练) · [下载 miuu Learning Assistant ZIP](https://raw.githubusercontent.com/mairinshibutani0411/miuu-skills/main/downloads/miuu-learn-by-ai.zip) · [安装教程](#安装教程) · [看一轮对话](#看一轮对话) · [常用口令](#常用口令) · [MIT 许可](LICENSE)**

## 免安装试练

普通 AI 聊天窗口就能试。先拿下面的虚构例子练一遍，不用上传工作文件。

1. **复制使用规则。** 打开 [纯文本版 SKILL.md](https://raw.githubusercontent.com/mairinshibutani0411/miuu-skills/main/skills/miuu-learn-by-ai/SKILL.md)，全选并复制。打不开时用 [GitHub 文件页](skills/miuu-learn-by-ai/SKILL.md) 右上方的复制原文按钮。
2. **开一个新对话。** 粘贴规则，先别发送。在末尾加上下面这段话，一起发给 AI。

```text
按上面的方法陪我练 3 分钟。我让 AI 把客户反馈整理成需求表，
它把「要是能自动对账就好了」排在第一。拿这条反馈考我一题，
先别告诉我答案。
```

3. **等它出一题。** 先按自己的想法回答。卡住可以说「直接说」。想验证自己会不会，就说「换个场景考我」。

用复制方式时，规则只在当前对话里。想下次接着练，先说「保存进度」，把它给你的短记录收好。

## 看一轮对话

以下是示例。换一个模型，措辞会不同。

> **miuu Learning Assistant**　假设你只剩一分钟采访这位客户。问哪一句，能帮你判断自动对账值不值得做？
>
> **我**　如果下周上线自动对账，你会每天用吗？
>
> **miuu Learning Assistant**　对方说「肯定会」。但你还不知道他上一次对账是什么时候。如果只能改你刚才那一句，你怎么问？
>
> **我**　上一次有笔钱对不上，你是怎么查出来的？
>
> **miuu Learning Assistant**　换个场景。有人说「你们要是能自动写周报就好了」。你只有一次追问机会。你会怎么问？

练完可以说「留一张经验卡」。这轮能带走的检查办法是，**读到一句功能愿望，先找上一次实际发生的事。** 这段练习还不能证明客户会购买，也不能替你记成做过真实访谈。

## 你还可以这样用

| 你有多少时间 | 可以直接发送的练习请求 |
| --- | --- |
| 3–5 分钟 · 随手学 | 我挑了 B 版封面，因为缩小后标题最好认。怎么验证这个判断？先考我一题。 |
| 10–20 分钟 · 陪练 | 我总把文章里的预测写成事实。请给我一小段模拟原文和一份摘要，让我自己找错。 |
| 30–60 分钟 · 实验 | AI 两分钟写完初稿，但我改得很久。帮我设计一个半小时的对照，把复核和返工一起算进去。 |

也可以只做判断。贴一段新工具的介绍，补上自己的岗位、现在的做法和使用频率，问「值得我现在学吗？」。如果公式或固定规则已经够用，它会建议保留简单办法。

## 安装教程

**只选一种方式即可。** 第一次试用可以跳过安装。想长期用，再按自己的客户端选下面一条。

### 支持导入 ZIP 的客户端

1. [直接下载 miuu-learn-by-ai.zip](https://raw.githubusercontent.com/mairinshibutani0411/miuu-skills/main/downloads/miuu-learn-by-ai.zip)。这是 miuu Learning Assistant 的独立安装包。仓库绿色 Code 按钮下载的是整个项目。
2. 在客户端的技能管理页导入 ZIP。若客户端要求选择文件夹，先解压，选中直接包含 `SKILL.md` 的 `miuu-learn-by-ai` 文件夹。
3. 启用后新开对话，发「miuu Learning Assistant，刚才这件事我想自己再试一次，先考我一题」。

### Codex

在**终端**运行下面一行。需要 Git 和 Node.js 22.20 或更高版本，`-g` 表示安装到当前用户的全局技能目录。

```bash
npx -y skills@1.12.1 add mairinshibutani0411/miuu-skills --skill miuu-learn-by-ai -a codex -g --copy -y --no-telemetry
```

然后在 **Codex 新对话**里发这句话。

```text
$miuu-learn-by-ai 我每天都要读工单。拿一个例子考我，哪些能按规则处理，哪些需要 AI 判断？
```

### Claude Code

在**终端**里按顺序运行下面两行，添加本仓库的插件市场并安装包含 miuu Learning Assistant 的 `miuu` 插件。

```bash
claude plugin marketplace add mairinshibutani0411/miuu-skills
claude plugin install miuu@miuu-skills
```

重开 Claude Code，在**对话框**里输入带插件名前缀的命令。

```text
/miuu:miuu-learn-by-ai 我刚改完一份项目周报，想练习怎么发现 AI 写出来的过度承诺。
```

<details>
<summary>只想用 Skills CLI 装到 Claude Code，或使用其他客户端</summary>

如果已经装过上面的插件，跳过这一项。用 Skills CLI 单独安装 miuu Learning Assistant 时，运行下面一行。

```bash
npx -y skills@1.12.1 add mairinshibutani0411/miuu-skills --skill miuu-learn-by-ai -a claude-code -g --copy -y --no-telemetry
```

这样安装后，在 Claude Code 里用 `/miuu-learn-by-ai` 加上你的问题。其他支持 Skills CLI 的客户端可以先查看可用技能，再按提示选择目标应用。

```bash
npx -y skills@1.12.1 add mairinshibutani0411/miuu-skills --list --no-telemetry
npx -y skills@1.12.1 add mairinshibutani0411/miuu-skills --skill miuu-learn-by-ai --no-telemetry
```

</details>

## 常用口令

| 你说 | miuu Learning Assistant 会做什么 |
| --- | --- |
| 直接说 | 讲清当前题的结论和依据，记下你看过答案 |
| 降难度 / 加难度 | 换个熟悉的小例子，或多加一个容易出错的条件 |
| 换个场景考我 | 换一份完整材料，先让你独立判断 |
| 今天不练 | 停止陪练，本次对话不再主动邀练 |
| 保存进度 | 给你可复制的续练记录 |
| 从这里继续 + 进度块 | 接着上次的薄弱点练，不用再做自我介绍 |
| 给我能力档案 | 区分独立完成、靠提示完成、还没验证的能力 |
| 留一张经验卡 | 记录你改变或坚持的判断、证据和下次检查办法 |
| 转成面试表达 | 按你实际做过的事组织说法，没跑过的实验写成计划 |

## 技能目录

<!-- skills:start -->

| 技能 | 当前版本 | 什么时候用 | 使用说明 |
| --- | --- | --- | --- |
| [miuu Learning Assistant](skills/miuu-learn-by-ai/SKILL.md) · `miuu-learn-by-ai` | V3.4 | 做完一件事，想知道下次怎么少返工，或手里有一篇文章，拿不准值不值得学。 | [使用指南](skills/miuu-learn-by-ai/references/guide.md) |

<!-- skills:end -->

知识库搭建和工作提效还在[计划中](docs/roadmap.md)。工具箱版本见 [VERSION](VERSION)，每个技能单独编号。

## 常见问题

**我已经装好了，为什么看不到 miuu Learning Assistant？**

先重开会话，检查技能名称是否为 `miuu-learn-by-ai`。手动导入时检查有没有多套一层文件夹。Claude Code 插件安装要带 `miuu:` 前缀，单独安装的技能不用。

**它会自己记住我、读取旧聊天吗？**

不会常驻监听。它优先用当前对话和你指定的材料。回看历史需要你提出要求，客户端也得支持。换窗口时，在已加载这项技能的对话里粘贴「从这里继续」和旧进度块。涉及客户或内部工作，先去掉姓名、账号、密钥和原始业务数据。

**需要额外付费吗？**

仓库里的技能可免费下载，使用 miuu Learning Assistant 无需单独购买 API 密钥。你选用的模型或客户端可能有自己的费用和额度。

<details>
<summary>怎样更新或移除？</summary>

- **复制原文**　新开对话后使用最新规则即可。结束对话无需卸载。
- **ZIP 导入**　先另存个人改动，再下载新版并替换同名技能。移除时在客户端停用或删除该技能。
- **Skills CLI**　更新时重跑对应安装命令。移除 Codex 全局副本用 `npx -y skills@1.12.1 remove miuu-learn-by-ai -a codex -g`，确认目标后再继续。Claude Code 独立技能把 `codex` 换成 `claude-code`。
- **Claude Code 插件**　在 `/plugin` 中管理 `miuu@miuu-skills` 的更新与卸载。个人进度和经验卡要另存。

</details>

## 分享与反馈

把 [米悠悠技能集首页](https://github.com/mairinshibutani0411/miuu-skills) 发给朋友即可。想反馈一次不太顺的练习，欢迎[提一个 Issue](https://github.com/mairinshibutani0411/miuu-skills/issues/new)，附上客户端、脱敏后的提问、实际回答和期待它怎么做。公开留言请勿包含真实客户资料。

本项目采用 [MIT 许可证](LICENSE)，允许使用、修改、分发和商用。分发副本或实质性部分时，请保留原版权和许可声明。

[使用指南](skills/miuu-learn-by-ai/references/guide.md) · [参与维护](CONTRIBUTING.md) · [更新记录](https://github.com/mairinshibutani0411/miuu-skills/commits/main) · [Skills CLI](https://github.com/vercel-labs/skills) · [Claude Code 插件文档](https://code.claude.com/docs/en/plugins/install)
