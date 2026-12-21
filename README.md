# miuu-skills ｜ 米悠悠的 AI 技能集

**把一次返工，变成下次能自己做的判断。**

这里收录米悠悠（miuu）自己在工作中用的 AI 技能。每个技能都能单独使用，装一个就能开始。

[技能目录](#技能目录) · [安装](#安装) · [接下来做什么](docs/roadmap.md) · [添加新技能](CONTRIBUTING.md)

## 从手头的一件事开始

把这句话交给米悠悠，换掉里面的工作场景就能用。

> 我刚让 AI 把 15 条客户反馈整理成需求表，返工了三遍。它老把随口抱怨当作核心需求。拿这件事陪我练 3 分钟，先别告诉我答案。

教练会先给你一道判断题，等你回答。卡住时说「直接说」，想自己试试就说「换个场景考我」。下次还想接着练，可以说「保存进度」，把进度块带到新对话里。

## 技能目录

<!-- skills:start -->

| 技能 | 当前版本 | 什么时候用 | 使用说明 |
| --- | --- | --- | --- |
| [AI 经验学习教练](skills/miuu-learn-by-ai/SKILL.md) · `miuu-learn-by-ai` | V3.4 | 做完一件事，想知道下次怎么少返工，或手里有一篇文章，拿不准值不值得学。 | [使用指南](skills/miuu-learn-by-ai/references/guide.md) |

<!-- skills:end -->

## 安装

### 普通聊天窗口

打开 [教练的 SKILL.md](skills/miuu-learn-by-ai/SKILL.md)，复制全文到新对话，末尾添上「按上面的方法，用这件事带我练」和你的例子。无需安装软件。

### 支持 Skill 的客户端

如果已有访问权限，先用 Git 克隆本仓库。以下示例采用 GitHub SSH。

```bash
git clone git@github.com:mairinshibutani0411/miuu-skills.git
cd miuu-skills
```

可以把 `skills/miuu-learn-by-ai/` 整个文件夹复制到客户端的技能目录。需要 ZIP 的客户端可在仓库根目录运行下列命令，生成的包在 `dist/` 中。

```bash
python3 tools/skills.py pack miuu-learn-by-ai
```

### 使用 Skills CLI

下面的命令从本地副本安装，只选中教练。先看列表，再按需要执行安装。示例使用 Node.js 22.20 或更高版本。

```bash
npx -y skills@1.12.1 add . --list --no-telemetry
npx -y skills@1.12.1 add . --skill miuu-learn-by-ai -a codex -g --copy -y --no-telemetry
```

若要装到 Claude Code，把 `-a codex` 换成 `-a claude-code`。新开会话后，在 Codex 输入 `$miuu-learn-by-ai` 加上具体问题，或直接说「米悠悠，拿刚才的返工陪我练」。

## 更新与数据

- **更新**　在本地仓库运行 `git pull --ff-only`，再按原方式重新安装目标技能。同名版本只保留一份启用，更新前把本地改动另存。
- **移除**　通过 Skills CLI 安装的 Codex 全局副本可用 `npx -y skills@1.12.1 remove miuu-learn-by-ai -a codex -g`，核对目标再确认。手动安装的副本可移出技能目录。
- **个人资料**　练习前先替换客户信息、公司机密和账号。进度、经验卡和真实素材保存在自己的工作区，别放进技能目录。教练本身无需额外 API 密钥。
- **版本**　[VERSION](VERSION) 记录整个工具箱的版本。各技能独立编号，更新说明见 [UPDATE.json](UPDATE.json)。

## 项目结构

| 位置 | 用途 |
| --- | --- |
| [skills/](skills/) | 每个目录是一份独立技能，包含规则和配套文件 |
| [docs/](docs/) | 待做的技能与使用场景 |
| [tools/](tools/) | 维护目录、校验技能、生成安装包 |
| [.claude-plugin/](.claude-plugin/) | Claude Code 插件与市场清单 |
