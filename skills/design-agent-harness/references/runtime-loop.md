# Agent 运行时与 Loop

## 目录

- 状态模型
- 执行循环
- 角色卡
- 记忆
- 恢复
- 事故复盘

## 状态模型

```yaml
run_id:
workflow_version:
law_version:
stage:
trigger:
inputs:
plan:
completed_actions:
pending_actions:
tool_events:
evidence:
validation_results:
approvals:
retries:
checkpoint:
next_owner:
status:
```

状态必须能支持暂停、恢复、回放和审计。

## 执行循环

```text
读取触发与状态
-> 生成或更新计划
-> 选择下一最小动作
-> 检查权限与前置条件
-> 执行工具
-> 保存事件
-> 运行判定阶梯
-> 通过则推进，失败则恢复或升级
-> 达成胜利条件或触发死亡条款
```

## 角色卡

每个角色只写硬信息：

```yaml
role:
objective:
capabilities:
inputs:
outputs:
tools:
permissions:
must_ignore:
success_condition:
handoff_to:
```

“资深专家”“世界级顾问”等气氛描述不能替代能力和边界。

## 记忆

- 事件日志采用 append-only；
- 长期保留判断、证据、规则修改和事故；
- 临时推理、冗余对话和敏感凭证不进入长期记忆；
- 快照用于恢复，事件用于解释发生了什么；
- 每条长期记忆写保留理由和失效条件。

## 恢复

| 失败 | 默认处理 |
|---|---|
| 读取失败 | 重试有限次数，保留错误和来源 |
| 写入超时 | 先查询动作是否已成功，禁止盲重试 |
| 部分成功 | 保存完成项，只补未完成项 |
| 验证失败 | 回到最近 checkpoint，保留失败证据 |
| 权限拒绝 | 停止并请求授权，不绕过 |
| 工具不可用 | 使用已批准降级路径或转人工 |
| 人工未响应 | 到期暂停，不默认批准 |

## 事故复盘

每次重要失败都回答：

- 哪个输入触发；
- 使用了哪版法典；
- 经过哪些状态；
- 调用了哪些工具；
- 在哪一层被发现；
- 为什么更便宜的层没拦住；
- 如何控制影响；
- 修改了哪条规则、测试、权限或流程；
- 是否需要重新评估自治等级。

没有导致系统更新的复盘只是事故记录。
