# 使用与依赖说明

## 技能文件 运行程序 与宿主工具

一个技能通常有三层内容：`SKILL.md` 描述何时及如何完成任务；`scripts/` 或随包编译程序承担确定性操作；AI 宿主提供理解、调度及外部工具。只下载源文件不会自动执行任务。

本集合不自动修改电脑上的原技能，不安装软件，不配置账号，也不自动执行收录的第三方脚本。

## 安装器行为

`install_skills.py` 支持 `--skill` 多次选择、`--category` 按类别选择，以及 `--all` 选择本地可安装技能。它先检查全部目标与所需本机程序，存在同名目标时拒绝覆盖，避免替换用户修改。

```powershell
python scripts/install_skills.py --category writing-review --dry-run
python scripts/install_skills.py --all --target C:\MySkills
python scripts/install_skills.py --skill ppt-master@workbuddy --target C:\WorkBuddySkills
```

上述路径是示例，可改成需要的目录。不要同时选择两个 `ppt-master` 版本安装到同一目标。

## 插件或系统技能快照

索引的 `managed: true` 表示来源为插件或系统技能目录。这些技能保留原说明，但仅复制文件通常无法获得对应后端：

- Documents、Presentations、Spreadsheets 等依赖宿主提供的运行时或文档服务。
- Excel Live Control 需要实际连接的 Excel 会话。
- Pages、Sites、Pets、图像生成等需要对应的工具和账号连接。
- 业务模板可能依赖宿主的模板服务与素材导入功能。
- 系统技能可能依赖 Codex 内部的能力或约定。

通常通过原应用或插件安装。确实需要复制用于参考或已具备相应环境时，可以显式指定：

```powershell
python scripts/install_skills.py --skill documents --include-managed --target C:\SkillReferences
```

这条命令只复制文件，不安装后端或自动使其可用。

## Norman 辅助程序

编译程序来自本机已安装包，集中在同仓库的分平台 Release ZIP 中。下载脚本验证归档与单个程序的 SHA-256 后，恢复到技能目录。辅助程序的参数以对应技能说明为准，例如 `guide`、`list`、`read` 等命令并非每个技能都完全相同。

当前本地纸面包不一定包含所有平台；索引只记录实际发现的程序，不虚构缺失平台的支持。

## 迁移后的环境

Python 虚拟环境和 `node_modules` 没有入库。源码型技能需要按其 `requirements.txt` 或说明在新环境安装依赖。特定桌面软件、Office、字体、浏览器、API 密钥和授权连接均需在目标机器单独准备。

机器专属的 `runtime-profile.json` 没有复制，避免把旧机器的绝对路径误用到新环境。需要时由目标环境重新配置。
