# 快照与分类说明

快照日期为 2026 年 12 月 5 日。这是已安装技能的分类快照，没有重新下载或更新上游技能。

## 来源范围

- Codex 用户技能目录与 `.system` 子目录。
- Codex 已安装插件缓存中包含 `SKILL.md` 的技能目录。
- WorkBuddy 用户技能目录。

索引中的来源使用相对的逻辑标识，未写入本机账号、完整用户目录或登录凭据。它不包含任意磁盘位置尚未安装的下载文件，也不代表对整块磁盘的全面扫描。

## 去重方式

按文件相对路径与 SHA-256 构成完整包指纹。只有内容完全一致的包才合并。WorkBuddy 的 `norman-paper-reading`、`norman-paper2ppt`、`norman-fig2ppt` 与 Codex 对应副本完全一致，记录多个来源并只保存一份。

WorkBuddy 与 Codex 的 `ppt-master` 内容不同，因此保留两个完整版本，不合并内部脚本、不覆盖原文件。主版本为 Codex 副本，变体见 `variants/workbuddy/ppt-master/`。

## 文件保存位置

- `skills/<category>/<skill>/`：55 个不同技能的主版本。
- `variants/workbuddy/ppt-master/`：WorkBuddy 差异版本。
- `catalog.json`：包指纹、每个文件的大小与 SHA-256、来源及存储位置。
- GitHub Release：随包编译程序，按运行平台分 ZIP。

大体积运行程序从主分支分离到 Release，文件内容未修改，原始技能说明中引用的程序名称保持不变。

## 排除内容

不归档 Git 历史、Python 虚拟环境、`node_modules`、缓存、字节码、日志、临时文件、私有环境文件或机器专属的 `runtime-profile.json`。公开的 `.env.example`、不含认证信息的模板 `.npmrc` 与依赖清单保留。

Codex 版本 `ppt-master/AGENTS.md` 中的一处本机绝对解释器路径已改成可迁移的运行环境说明，并去掉“依赖已经安装”的本机断言。此项改动仅发生在仓库副本，未修改电脑上的原技能。索引在 `normalizations` 中记录该文件的原始与归档 SHA-256，其他归档文件保持原始字节。

## 完整性的含义

文件完整性校验确认归档内容与这次安装快照一致。它不等于全部技能都经过实际任务运行，也不保证外部 API、平台插件、授权、原文献或桌面软件在其他环境可用。
