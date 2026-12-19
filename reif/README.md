# REIF v1.0
中文模块化 Agent Skill 初版。将整个 reif 文件夹放入目标 Agent 支持的技能目录，或让 Agent 读取 SKILL.md；具体安装路径以宿主版本为准。Python 3.9+。初始化：python scripts/reif.py init；检索：python scripts/reif.py search 动画；索引：python scripts/reif.py index；校验：python scripts/reif.py validate。可在动作前添加 --root /your/path。
示例：使用 REIF，以 L3 Reconstruction 模式研究公开的程序化动画功能，先建立行为规格，再独立实现可运行原型并测试。
本版本提供十九个领域参考模块，不是十九个独立安装入口。工具描述为候选；没有内置第三方工具、模型、自动后台任务或已验证产品研究案例。持久化由宿主执行文件写入；脚本提供初始化、元数据检索、索引和字段校验，不自动研究或验证事实。
