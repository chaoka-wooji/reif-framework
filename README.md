# reif-framework
REIF — Adaptive Reverse Engineering &amp; Innovation Framework.

## REIF v1.0 · 自适应逆向工程与创新研发框架

REIF 将公开资料和授权样本整理为可验证的行为规格，支持逆向研究、独立重构、跨领域融合和原创研发。一个 [Skill 入口](reif/SKILL.md) 按需调用 [19 个专业模块](reif/references/router.md) 和 [6 项横向研究方法](reif/intelligence/)。

## 快速开始

1. 将完整的 [reif/](reif/) 目录复制到宿主支持的技能目录，保留目录名及内部结构。也可直接让支持文件读取的 Agent 读取 `reif/SKILL.md`。
2. 给出研究对象、目标和交付要求。例如「使用 REIF 分析这段原创动画的运动节奏，标注跨镜头共享元素，列出可复现的实验和仍需确认的假设。」
3. 需要本地存储时，在仓库根目录使用 Python 3.9 或更高版本运行以下命令。

```bash
python3 reif/scripts/reif.py init
python3 reif/scripts/reif.py validate
python3 reif/scripts/reif.py index
python3 reif/scripts/reif.py search 动画
```

脚本负责目录初始化、元数据校验、索引和检索。研究与归档由宿主 Agent 执行。详见[研究流程](reif/references/core.md)、[资源管理](reif/references/resources.md)和[报告模板](reif/templates/report.md)。

## 数据与凭据

- 用户资源默认存放在 `~/.reif/v1/`。自定义 `--root` 时请选择仓库外的个人目录。不要提交用户画像、知识库、研究证据、原始样本或私有工程资产。
- 使用宿主的凭据管理功能或环境变量传入密钥。提交前用 `git status --short` 和 `git diff --cached` 核对路径与内容。
- [忽略规则](.gitignore)按路径匹配，无法识别写入源码或文档的密钥，也不会取消跟踪已提交的文件。

## 许可证

[Apache License 2.0](LICENSE)
