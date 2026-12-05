# Nanomedicine Skills

这是一份按用途分类的本地技能集合，整理自 Codex 与 WorkBuddy 已安装的技能包。原技能保持独立，保留作者、说明、脚本、参考资料和模板，不把不同技能的指令强行拼接成一个技能。

快照日期：2026 年 12 月 5 日。

## 集合概况

- 发现 59 份技能包，按完整内容校验合并 3 份相同副本。
- 收录 55 个不同技能，另外保留 1 份有差异的 WorkBuddy `ppt-master` 完整版本，共 56 个独立内容包。
- 主分支保存分类后的技能说明、源码脚本、参考资料和模板；大体积编译程序保存在同仓库的 [Release](https://github.com/Nanomedicine/nanomedicine/releases/tag/skills-snapshot-2026-12-05)。
- 不包含本机虚拟环境、缓存、登录凭据、临时文件和机器专属的运行时配置。

## 按用途查找

| 分类 | 数量 | 内容 |
| --- | ---: | --- |
| [文献阅读与研究构思](skills/literature-research/README.md) | 2 | Norman 文献精读、研究构思 |
| [学术写作与论文质检](skills/writing-review/README.md) | 3 | 学术措辞、表达润色、投稿前审查 |
| [科研绘图与可视化](skills/figures-visualization/README.md) | 2 | 科研图表、交互式解释 |
| [演示文稿与科研汇报](skills/presentations/README.md) | 6 | 论文转 PPT、可编辑图重建、PPT 设计与验证 |
| [文档 PDF 与电子表格](skills/documents-data/README.md) | 4 | Word、PDF、表格与 Excel 实时控制 |
| [网站与 Pages 工作区](skills/websites-pages/README.md) | 6 | 网站构建、Pages 写作、结构维护与计划任务 |
| [图像生成与动态宠物](skills/image-pets/README.md) | 4 | 图像生成与 ChatGPT 动态宠物 |
| [可复用业务与科研模板](skills/templates/README.md) | 20 | 科研实验、财务预算、项目追踪、系统设计等 |
| [技能管理与开发辅助](skills/agent-tools/README.md) | 7 | 创建安装技能、插件管理、代码审查等 |
| [共享参考与依赖支持](skills/shared-support/README.md) | 1 | Nature 技能共享参考资料 |

完整文件与来源索引见 [catalog.json](catalog.json)。WorkBuddy 差异版本见 [版本说明](variants/README.md)。

## 下载后怎么用

**这些是提供给 AI 工具读取的技能包，不是下载后会自动运行的软件。** 先把需要的技能安装到目标工具的技能目录，再在对话里提出任务，或显式调用技能名。

### 1 查看技能列表

在仓库目录打开终端，运行：

```powershell
python scripts/install_skills.py --list
```

### 2 下载本机需要的运行程序

部分 Norman 技能需要随包分发的编译程序。Windows 用户先运行：

```powershell
python scripts/fetch_runtimes.py --platform windows-x64
```

脚本从上述 Release 下载对应系统的 ZIP，验证 SHA-256，再放回每个技能应有的位置。macOS 与 Linux 可以省略参数自动识别，或指定 `macos-arm64`、`macos-x64`、`linux-arm64`、`linux-x64`。

离线时，先手动下载 Release 中的 ZIP，然后使用：

```powershell
python scripts/fetch_runtimes.py --platform windows-x64 --archive C:\Downloads\runtimes-windows-x64.zip
```

### 3 安装选中的本地技能

```powershell
python scripts/install_skills.py --skill norman-paper-reading
python scripts/install_skills.py --skill nature-figure
```

默认目标是当前用户的 `.codex/skills`。安装器会保留已有技能并拒绝覆盖；`nature-figure` 会自动带上 `nature-shared`。可以先预览：

```powershell
python scripts/install_skills.py --skill norman-paper-reading --dry-run
```

指定 WorkBuddy 技能目录示例：

```powershell
python scripts/install_skills.py --skill norman-paper-reading --target "$env:USERPROFILE\.workbuddy\skills"
```

### 4 在支持该技能的 AI 工具中调用

```text
使用 $norman-paper-reading 阅读这篇论文，先总结研究问题和关键证据。
使用 $nature-figure，根据这份数据生成科研图。
```

新增技能后，按宿主要求刷新技能或重新打开对话。直接运行技能中的辅助程序时，应先阅读该技能的 `SKILL.md`，使用它支持的命令。

## 插件快照与运行条件

55 个技能中，12 个来自用户本地技能目录，6 个来自 Codex 系统技能目录，37 个来自插件包。

插件与系统技能按原文件归档供检索和迁移参考。它们可能需要 Codex 管理的文档运行时、登录连接、浏览器或特定 MCP 工具。**复制 `SKILL.md` 不会同时安装这些后端能力。** 插件技能应优先通过原插件安装；安装器默认不批量复制宿主管理的技能。详见 [使用与依赖说明](docs/USAGE.md)。

## 常用科研任务组合

- 文献分析：优先 `norman-paper-reading`，按需要使用 `norman-research-idea` 延伸研究构思。
- 科研论文汇报：`norman-paper-reading` 核验原文，`norman-paper2ppt` 组织内容，`scientific-slides` 处理叙事与时间；视觉设计结合 `ppt-master`，PPTX 结构结合 `pptx`。
- 科研图重建：需要可编辑对象时使用 `norman-fig2ppt`；仅保留原图时不必重建。
- 稿件修改：根据任务分别使用 `norman-humanize`、`norman-anti-defensive` 或 `norman-manuscript-audit`。

一次任务选择适用的主流程，按职责协作；以用户当前要求和宿主工具能力为准。

## 校验与来源

```powershell
python scripts/validate_catalog.py
```

校验器检查技能入口、索引和文件 SHA-256；尚未下载的 Release 程序会单独统计，不视为源码缺失。归档的文件已进行完整性检查；这不代表所有技能的外部工具都已在新环境中安装或逐项运行。

整理策略见 [快照说明](docs/SNAPSHOT.md)，版权和许可证见 [第三方说明](THIRD_PARTY_NOTICES.md)。
