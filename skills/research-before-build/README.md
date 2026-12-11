# research-before-build

版本：0.1.1（2026-09-07，本地审查修订）。指令型 Skill，无后台服务或自动安装脚本。

在算法研发开始、新核心机制出现或失败假设改变时查找已有路线，为本次选型提供依据。普通修复和无变化的既定实现不重复检索。

## 文件与安装

- [SKILL.md](SKILL.md)：触发条件、有限检索流程和证据边界。
- [AGENTS-snippet.md](AGENTS-snippet.md)：合并到全局规则的片段，使用默认用户级安装路径。
- [水渍种子资料](references/water-stain.md)：原包引用的三项专利及厂家声明，按需核读，不代表当前项目状态。
- [行为场景](evals/scenarios.json)：14 项预期，分别判断加载与联网；null 表示不限定加载与否。NOT_RUN 指宿主中的完整端到端验收尚未执行。
- [本次审查记录](evals/review-2026-09-07.md)：修改依据、有限行为试用及未验证范围。

仓库中的源文件位于 `skills/research-before-build/`。
用户级安装位置：`~/.agents/skills/research-before-build/`。
全局触发文件：`~/.codex/AGENTS.md`。

安装时复制整个技能目录，保留引用文件。不要在同一环境中重复安装同名技能。

调用示例：`$research-before-build 围绕新增的正常参考变化机制做增量检索，先复用现有记录，不改算法代码。`

Codex 官方文档说明 Skill 可根据 description 隐式选择，用户级目录为 `~/.agents/skills`；若新安装未显示，可重启 Codex。全局 AGENTS 指令在运行开始时读取。更新后在新任务中检查实际加载效果，不将文件安装成功当作自动触发保证。

## 来源与验证边界

输入：用户提供的 `research-before-build-v0.1.zip`，SHA256：`669706F19195E2D5C1CFB03EA9E68D28589D96CE1FC3506A2CA159D36A3E5E75`。


原包声明已核读三项专利及厂家页，本次未重新核读这些原文。未完成水渍领域系统调研、法律状态/FTO 或可专利性判断。离线规则应用不证明实际查询、检索质量或自动触发稳定性。

本次已读取的官方安装与指导文件说明（2026-09-07）：

- [Build skills](https://learn.chatgpt.com/docs/build-skills)
- [Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)

完整验收应在独立会话使用相同任务进行有/无 Skill 对照，观察实际加载、查询、原文定位和文件修改；关键触发场景重复运行并记录波动。T01 不预先提供专利号，也不能用种子资料命中冒充独立检索能力。
