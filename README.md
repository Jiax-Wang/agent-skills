# Agent Skills · 中文选用指南

收录 **62 个技能入口**。按你遇到的问题选，点中文看用法和提问示例，点英文看 `SKILL.md` 原文。

**快速选择**　[听不懂，换个例子](docs/zh/wait-what.md) · [程序报错](docs/zh/diagnosing-bugs.md) · [算法误报](docs/zh/algorithm-deep-diagnosis.md) · [审代码](docs/zh/code-review.md) · [换人接手](docs/zh/handoff.md) · [整理会议](docs/zh/lark-workflow-meeting-summary.md)

[如何使用](#如何使用) · [来源与许可](docs/sources.md) · [全部技能文件](skills/)

[排查与解释 (6)](#排查与解释) · [需求与设计 (7)](#需求与设计) · [开发与交付 (7)](#开发与交付) · [文档与交接 (7)](#文档与交接) · [工具与协作 (4)](#工具与协作)

[飞书日常 (11)](#飞书日常) · [飞书文档 (8)](#飞书文档) · [飞书开发 (5)](#飞书开发) · [依赖待补 (3)](#依赖待补) · [兼容旧名 (4)](#兼容旧名)

## 如何使用

1. 从下面的表格选技能，先看中文页里的例子和使用条件。
2. 以 Codex 为例，把所选技能的**整个文件夹**复制到 `~/.agents/skills/`，保留脚本和参考资料。已有同名目录时先对比，避免覆盖本地修改。
3. 在已识别该技能的对话中输入 `$` 选择它，再说明目标和限制。其他客户端使用各自的调用方式。

例如，复制 [`skills/wait-what/`](skills/wait-what/) 后，入口应为 `~/.agents/skills/wait-what/SKILL.md`。

```text
$wait-what 刚才那段没听懂。用一个日常例子讲清楚，再把例子里的角色对应回代码。
```

> 飞书技能需要 `lark-cli`、登录和对应权限。保留 [`lark-shared`](skills/lark-shared/) 和原文要求的其他同级依赖。Orca 系列需要配套客户端。部分研发流程会写工单或提交代码，只想要草稿时请明确说明范围。

## 排查与解释

| 什么时候选它 | 中文说明 | 原文 |
| --- | --- | --- |
| 刚才那段没听懂，想换个例子再听一遍 | [没听懂，换个说法](docs/zh/wait-what.md) | [`wait-what`](skills/wait-what/SKILL.md) |
| 程序报错、结果不对，或最近突然变慢 | [找出程序为什么出错](docs/zh/diagnosing-bugs.md) | [`diagnosing-bugs`](skills/diagnosing-bugs/SKILL.md) |
| 算法能跑，却总在某类样本上误报或漏报 | [追查算法误报和漏报](docs/zh/algorithm-deep-diagnosis.md) | [`algorithm-deep-diagnosis`](skills/algorithm-deep-diagnosis/SKILL.md) |
| 批量实验太慢，想提速又要保持结果一致 | [让实验跑得更快](docs/zh/performance-optimization.md) | [`performance-optimization`](skills/performance-optimization/SKILL.md) |
| 想查官方文档，核实接口行为和版本差异 | [查原始资料](docs/zh/research.md) | [`research`](skills/research/SKILL.md) |
| 想选算法，先看现有数据能用哪种方法 | [动手前选技术路线](docs/zh/research-before-build.md) | [`research-before-build`](skills/research-before-build/SKILL.md) |

## 需求与设计

| 什么时候选它 | 中文说明 | 原文 |
| --- | --- | --- |
| 不确定 Matt 这套研发工具该先用哪个 | [帮我挑研发流程](docs/zh/ask-matt.md) | [`ask-matt`](skills/ask-matt/SKILL.md) |
| 答案在别人手上，想整理一份问卷 | [把疑问整理成问卷](docs/zh/to-questionnaire.md) | [`to-questionnaire`](skills/to-questionnaire/SKILL.md) |
| 同一个词大家理解不同，需要统一定义 | [统一项目里的叫法](docs/zh/domain-modeling.md) | [`domain-modeling`](skills/domain-modeling/SKILL.md) |
| 想先试试交互或状态切换，再定方案 | [做个能点的原型](docs/zh/prototype.md) | [`prototype`](skills/prototype/SKILL.md) |
| 需求谈妥了，想写清范围和验收条件 | [把讨论写成需求规格](docs/zh/to-spec.md) | [`to-spec`](skills/to-spec/SKILL.md) |
| 想把方案拆成可验收、有先后顺序的小任务 | [把需求拆成开发任务](docs/zh/to-tickets.md) | [`to-tickets`](skills/to-tickets/SKILL.md) |
| 别人提了一批工单，想判断哪些能开工 | [给已有工单分流](docs/zh/triage.md) | [`triage`](skills/triage/SKILL.md) |

## 开发与交付

| 什么时候选它 | 中文说明 | 原文 |
| --- | --- | --- |
| 需求已定，要实现功能、测试并审查 | [按需求把功能做完](docs/zh/implement.md) | [`implement`](skills/implement/SKILL.md) |
| 想先用测试定下预期，再一步步实现 | [先写测试再改代码](docs/zh/tdd.md) | [`tdd`](skills/tdd/SKILL.md) |
| 方案太绕，想用最小改动完整解决问题 | [用最小改动解决问题](docs/zh/ponytail.md) | [`ponytail`](skills/ponytail/SKILL.md) |
| 想核对这批改动是否符合项目规范和需求 | [审查这次代码改动](docs/zh/code-review.md) | [`code-review`](skills/code-review/SKILL.md) |
| 准备交付，想查漏验项和证据不足的结论 | [交付前找遗漏](docs/zh/adversarial-completion-review.md) | [`adversarial-completion-review`](skills/adversarial-completion-review/SKILL.md) |
| 改动混在一起，想按目的拆成本地提交 | [整理本地提交](docs/zh/curate-local-commits.md) | [`curate-local-commits`](skills/curate-local-commits/SKILL.md) |
| 准备合并代码，要写明前后变化和风险 | [写合并请求说明](docs/zh/pr.md) | [`pr`](skills/pr/SKILL.md) |

## 文档与交接

| 什么时候选它 | 中文说明 | 原文 |
| --- | --- | --- |
| 换人或换会话，想让下一位能接着做 | [给下一位写交接](docs/zh/handoff.md) | [`handoff`](skills/handoff/SKILL.md) |
| 多个方向在推进，需要持续更新共享进度 | [维护项目交接进度](docs/zh/maintaining-agent-handoffs.md) | [`maintaining-agent-handoffs`](skills/maintaining-agent-handoffs/SKILL.md) |
| 想让新人看懂项目怎么运转、为何这样设计 | [维护项目说明书](docs/zh/maintaining-project-manual.md) | [`maintaining-project-manual`](skills/maintaining-project-manual/SKILL.md) |
| 把研发记录写成有结果、有依据的阶段汇报 | [把进展写成研发汇报](docs/zh/objective-project-reporting.md) | [`objective-project-reporting`](skills/objective-project-reporting/SKILL.md) |
| 中文稿子太生硬，想删套话、保留原意 | [把中文改得自然](docs/zh/humanizer-zh.md) | [`humanizer-zh`](skills/humanizer-zh/SKILL.md) |
| 想让全局规则或技能说明更容易执行 | [写给 AI 执行的规则](docs/zh/writing-for-agents.md) | [`writing-for-agents`](skills/writing-for-agents/SKILL.md) |
| 回看这次编程哪里绕远，想让下次少踩坑 | [复盘一次编程会话](docs/zh/retro.md) | [`retro`](skills/retro/SKILL.md) |

## 工具与协作

| 什么时候选它 | 中文说明 | 原文 |
| --- | --- | --- |
| 本地没有合适的技能，想找现成的 | [搜索新的技能](docs/zh/find-skills.md) | [`find-skills`](skills/find-skills/SKILL.md) |
| 要查 Orca 工作区、终端或内置浏览器 | [管理 Orca 工作区](docs/zh/orca-cli.md) | [`orca-cli`](skills/orca-cli/SKILL.md) |
| 想让多位 Orca 助手分工，再收回结果 | [让多位助手分工](docs/zh/orchestration.md) | [`orchestration`](skills/orchestration/SKILL.md) |
| 要让 Orca 操作桌面窗口或外部浏览器 | [操作桌面应用窗口](docs/zh/orca-computer-use.md) | [`orca-computer-use`](skills/orca-computer-use/SKILL.md) |

## 飞书日常

| 什么时候选它 | 中文说明 | 原文 |
| --- | --- | --- |
| 想一起看今天的会议和没做完的任务 | [看今天的会和待办](docs/zh/lark-workflow-standup-report.md) | [`lark-workflow-standup-report`](skills/lark-workflow-standup-report/SKILL.md) |
| 开会前要查忙闲、找会议室或调整日程 | [查日程和空闲时间](docs/zh/lark-calendar.md) | [`lark-calendar`](skills/lark-calendar/SKILL.md) |
| 想查一场会的纪要、妙记或某句发言 | [查一场会议的内容](docs/zh/lark-meeting.md) | [`lark-meeting`](skills/lark-meeting/SKILL.md) |
| 想把一周多场会议的决定和待办合成一页 | [汇总多场会议](docs/zh/lark-workflow-meeting-summary.md) | [`lark-workflow-meeting-summary`](skills/lark-workflow-meeting-summary/SKILL.md) |
| 想查到期任务、拆子任务或分配负责人 | [管理任务清单](docs/zh/lark-task.md) | [`lark-task`](skills/lark-task/SKILL.md) |
| 想查申请批到哪，或哪些审批还在等我 | [查看审批进度](docs/zh/lark-approval.md) | [`lark-approval`](skills/lark-approval/SKILL.md) |
| 记得群里有人提过，想找原消息和上下文 | [搜聊天记录](docs/zh/lark-im.md) | [`lark-im`](skills/lark-im/SKILL.md) |
| 想按主题查往来邮件或起草回复 | [查邮件和写草稿](docs/zh/lark-mail.md) | [`lark-mail`](skills/lark-mail/SKILL.md) |
| 只知道姓名或邮箱，需要确认具体是谁 | [查通讯录](docs/zh/lark-contact.md) | [`lark-contact`](skills/lark-contact/SKILL.md) |
| 想核对自己的打卡时间和缺记录的日期 | [核对自己的打卡](docs/zh/lark-attendance.md) | [`lark-attendance`](skills/lark-attendance/SKILL.md) |
| 想查本周期目标、关键结果和对齐关系 | [查看目标和关键结果](docs/zh/lark-okr.md) | [`lark-okr`](skills/lark-okr/SKILL.md) |

## 飞书文档

| 什么时候选它 | 中文说明 | 原文 |
| --- | --- | --- |
| 拿到云文档或知识库链接，想读写正文 | [读写云文档正文](docs/zh/lark-doc.md) | [`lark-doc`](skills/lark-doc/SKILL.md) |
| 想查知识库的目录结构或移动页面 | [浏览知识库目录](docs/zh/lark-wiki.md) | [`lark-wiki`](skills/lark-wiki/SKILL.md) |
| 想整理云盘文件、查看版本和分享权限 | [管理云盘文件和权限](docs/zh/lark-drive.md) | [`lark-drive`](skills/lark-drive/SKILL.md) |
| 想把飞书里的 Markdown 和本地稿对比 | [比对云端 Markdown](docs/zh/lark-markdown.md) | [`lark-markdown`](skills/lark-markdown/SKILL.md) |
| 按字段、记录、视图或关联表筛选和汇总 | [操作多维表格](docs/zh/lark-base.md) | [`lark-base`](skills/lark-base/SKILL.md) |
| 按单元格读写数据、查行列和公式 | [操作电子表格](docs/zh/lark-sheets.md) | [`lark-sheets`](skills/lark-sheets/SKILL.md) |
| 想读演示文稿，或改指定页面的内容 | [编辑飞书幻灯片](docs/zh/lark-slides.md) | [`lark-slides`](skills/lark-slides/SKILL.md) |
| 想查看流程图、导出画板或调整图形 | [查看和编辑飞书画板](docs/zh/lark-whiteboard.md) | [`lark-whiteboard`](skills/lark-whiteboard/SKILL.md) |

## 飞书开发

| 什么时候选它 | 中文说明 | 原文 |
| --- | --- | --- |
| 提示未登录、缺权限，或不确定当前身份 | [排查飞书登录和权限](docs/zh/lark-shared.md) | [`lark-shared`](skills/lark-shared/SKILL.md) |
| 想在新消息或数据变化时实时收到事件 | [监听新发生的事件](docs/zh/lark-event.md) | [`lark-event`](skills/lark-event/SKILL.md) |
| 想用飞书妙搭做应用、页面或仪表盘 | [用妙搭做应用](docs/zh/lark-apps.md) | [`lark-apps`](skills/lark-apps/SKILL.md) |
| 现有命令做不到，想查官方接口能否实现 | [查飞书原生接口](docs/zh/lark-openapi-explorer.md) | [`lark-openapi-explorer`](skills/lark-openapi-explorer/SKILL.md) |
| 想把重复的飞书操作封装成一个技能 | [把飞书操作做成技能](docs/zh/lark-skill-maker.md) | [`lark-skill-maker`](skills/lark-skill-maker/SKILL.md) |

## 依赖待补

这三个入口依赖另行提供的 `grilling`，中文页附有可直接使用的普通问法。

| 什么时候选它 | 中文说明 | 原文 |
| --- | --- | --- |
| 想被逐轮追问，找出方案里没想透的地方 | [用追问想清楚方案](docs/zh/grill-me.md) | [`grill-me`](skills/grill-me/SKILL.md) |
| 想边讨论边把术语和设计决定记进项目 | [边讨论边记设计决定](docs/zh/grill-with-docs.md) | [`grill-with-docs`](skills/grill-with-docs/SKILL.md) |
| 想把每周重复的工作整理成可交接的流程 | [设计重复工作流程](docs/zh/loop-me.md) | [`loop-me`](skills/loop-me/SKILL.md) |

## 兼容旧名

以下四项保留旧名称。新请求统一使用 [`lark-meeting`](docs/zh/lark-meeting.md)。

| 什么时候选它 | 中文说明 | 原文 |
| --- | --- | --- |
| 旧版妙记入口，现由会议技能处理 | [妙记旧入口](docs/zh/lark-minutes.md) | [`lark-minutes`](skills/lark-minutes/SKILL.md) |
| 旧版纪要入口，现由会议技能处理 | [会议纪要旧入口](docs/zh/lark-note.md) | [`lark-note`](skills/lark-note/SKILL.md) |
| 旧版视频会议入口，现由会议技能处理 | [视频会议旧入口](docs/zh/lark-vc.md) | [`lark-vc`](skills/lark-vc/SKILL.md) |
| 旧版会议机器人入口，现由会议技能处理 | [会议机器人旧入口](docs/zh/lark-vc-agent.md) | [`lark-vc-agent`](skills/lark-vc-agent/SKILL.md) |

[回到顶部](#agent-skills--中文选用指南)
