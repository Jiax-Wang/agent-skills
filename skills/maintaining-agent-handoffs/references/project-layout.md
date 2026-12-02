# 实验项目目录与方向边界

## 推荐布局

```text
<项目根>/
├── AGENTS.md
└── docs/
    ├── contracts/
    │   └── <产品线>-data-evaluation.md
    ├── handoffs/<产品线>/
    │   ├── index.md
    │   ├── <方向-a>-handoff.md
    │   └── <方向-b>-handoff.md
    ├── experiments/
    │   └── <单次实验报告>.md
    └── <技术总览>.md
```

`index.md` 是总体进展首页与方向入口，动态区由 canonical handoff 汇总生成。`status-board.md` 若因兼容保留，只链接 `index.md`，不得复制状态。

## 跨 Worktree 的共享路径合同

目录图中的 `<项目根>` 指**共享项目根**，不是当前 linked worktree 的 checkout 根。默认解析方法：

1. `git rev-parse --show-toplevel` 取得当前开发工作树根。
2. `git worktree list --porcelain` 的第一条 `worktree` 记录取得主工作树根；用 `git rev-parse --path-format=absolute --git-common-dir` 核对仓库身份。
3. 将子项目相对当前开发工作树根的路径追加到主工作树根。
4. 唯一可写 handoff 根为 `<共享项目根>/docs/handoffs`。

例如当前代码位于 `D:\repo\.worktrees\feature-a\import-service`，主工作树是 `D:\repo`，子项目相对路径是 `import-service`，则所有 worktree 都读写 `D:\repo\import-service\docs\handoffs`，不得读写 `D:\repo\.worktrees\feature-a\import-service\docs\handoffs`。

| 路径 | 角色 | 是否正常写入 |
|---|---|---|
| `<主工作树>/<相对子项目>/docs/handoffs` | 共享事实源 | 是 |
| `<linked-worktree>/<相对子项目>/docs/handoffs` | 遗留副本候选 | 否，只读清点 |
| 当前开发工作树 | 代码、运行和实验现场 | 仅写任务本身授权的代码/实验产物 |

共享根不可写时申请权限。不要为了绕过沙箱在当前 worktree 创建第二份 handoff。

## 独立研发方向

一个方向必须同时具备：

1. 明确核心问题或假设；
2. 独立决策目标；
3. 可验证成功标准；
4. 可独立暂停、恢复和验收。

重叠项的判断按 `SKILL.md`“定位共享项目与方向”执行；只有一项重叠时还需判断能否独立裁决、暂停与验收。参数调优、算法版本、训练阶段、复测、回放、部署验证或新实验不构成新方向。

## 新建与实验路由（仅方向归属需重新判断时）

1. 先读 `index.md`，搜索已有方向的标识和简述，再读取可能重叠的 canonical handoff；只有全面方向整理或索引重建时才通读全部。
2. 搜索文件名、`id`、`description`、`aliases`、任务目标、实验进度和累计结论。
3. 确定一个主方向；同一报告改变其他方向时登记关联方向。
4. 不存在可承载方向且满足独立方向四项条件时，创建新 handoff。
5. 新建、重命名、状态变化或完成迁移时，在同一变更中重新生成 `index.md`。

## 总体索引规则

`index.md` 可以且应当显示总体焦点和派生进展，但必须满足：

- 每行链接一个 canonical handoff；
- 状态、最新裁决、当前实验和下一步从 handoff 提取；
- 不复制指标、报告正文或完整历史；
- 使用 `BEGIN/END GENERATED EXPERIMENT STATUS` 标记；
- 更新顺序始终是“先 handoff，后 index”。

## 迁移旧大 Handoff

1. 按核心问题、决策目标、成功标准提取候选方向。
2. 将已核验的成功、失败、否决和替代关系迁入对应方向；完整细节仍引用权威报告。
3. 稳定项目规则进入 `AGENTS.md`；数据与评价规则进入 `docs/contracts/`；技术公式进入总览；单次过程留在 `docs/experiments/`。
4. 不迁移旧 PID、瞬时日志、过期下一步、重复指标表或完整文件清单。
5. 旧文件在用户决定删除/归档前增加：

```yaml
canonical: false
superseded_by:
  - <新方向 handoff>
```

并在正文顶部说明它只作迁移源。Index 不再链接 legacy 文件，Skill 不再更新它。

若旧 handoff 分散在多个 worktree，先按上面的共享路径合同清点，并通过 [受保护写入](protected-writes.md) 流程合并到共享根；清理前按 `SKILL.md`“关键证据与保存”核对证据。分支较新、文件时间较新或离当前代码较近，都不能单独决定 canonical。无法裁决的内容保留来源路径并请求用户选择，未获授权不删除或覆盖旧副本。

## 产品线与领域

产品线使用稳定小写 kebab-case，如 `file-import`、`file-export`；跨产品线的工作使用 `shared`。方向文件名描述问题或决策，不使用版本号和日期。

`areas` 可选 `algorithm`、`model-training`、`data-engineering`、`deployment`。一个方向可以跨领域，不因领域转换拆分。

## 方向专属恢复字段

| 领域 | 可补充内容 |
|---|---|
| `algorithm` | 假设、输入输出、失败模式、测试和剩余风险 |
| `model-training` | 数据、泄露、权重、配置、seed、评测与发布资格 |
| `data-engineering` | 来源、血缘、许可证、标注、切分和完整性 |
| `deployment` | 产物校验、运行时、回滚、兼容、冒烟和发布授权 |
