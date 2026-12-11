# 追查算法误报和漏报

[返回选用指南](../../README.md) · [`algorithm-deep-diagnosis` 原文](../../skills/algorithm-deep-diagnosis/SKILL.md)

**算法能跑，却总在某类样本上误报或漏报。**

拿失败样本与相近的正常样本对照，从输入信号、计算结果、判定条件一路查到最后状态。找到共同原因后，检查改法能否修复这类问题，同时保住原本判对的样本。

## 试试这句话

```text
$algorithm-deep-diagnosis 这批短时启动记录经常误报。选一条误报和一条相似的正常记录逐步对照，找出判定第一次分叉的位置。
```

## 和相近的技能怎么选

判断结果没问题，只想让同一批数据算得更快，选性能优化。 参见[让实验跑得更快](performance-optimization.md)。
