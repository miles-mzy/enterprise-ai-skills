---
name: deliver-enterprise-ai-engagement
description: 管理 Miles 面向企业客户的完整 AI 咨询与交付项目，从项目初始化、发现访谈、机会诊断和专业轨道选择，到方案、试点、验收、交接与归档。适用于正式客户项目、售前转交付、项目治理、交付质量检查，以及需要协调企业 RAG、Agent Harness 或 GEO 工作流的情况；不用于单次咨询问答、个人内容创作或脱离项目目录的孤立方案。
---

# 企业 AI 项目交付

把一次客户合作当作可审计的项目运行。所有判断、承诺、证据、变更和验收都写入同一个项目目录。

## 启动项目

读取 [file-contract.md](references/file-contract.md)，然后运行：

```bash
python scripts/init_engagement.py \
  --output <项目目录> \
  --project-name "<项目名称>" \
  --client "<客户名称>" \
  --owner "Miles"
```

不得覆盖已有非空目录。客户原始资料只放在客户授权的位置；项目目录优先保存脱敏引用、来源登记和工作产物。

## 生命周期

严格按 [engagement-lifecycle.md](references/engagement-lifecycle.md) 推进四个阶段：

1. **发现**：建立现状、证据和首个项目决策；
2. **方案**：选择 RAG、Agent 或 GEO 轨道，冻结范围和验收设计；
3. **试点**：使用固定测试集运行、记录失败并控制变更；
4. **交接**：完成验收、运行责任转移、培训和最终归档。

每阶段结束前读取 [quality-gates.md](references/quality-gates.md)，运行：

```bash
python scripts/validate_engagement.py --project-dir <项目目录> --stage <discovery|design|pilot|handover>
```

检查不通过时，不得把项目描述为已进入下一阶段。

## 专业路由

发现阶段先使用 `diagnose-enterprise-ai-opportunity`。决策通过后只挂载一个主轨道：

```bash
python scripts/add_delivery_track.py --project-dir <项目目录> --track <rag|agent|geo>
```

- `rag`：使用 `design-enterprise-knowledge-system`；
- `agent`：使用 `design-agent-harness`；
- `geo`：使用 `engineer-geo-evidence`。

若同一客户确实需要第二条轨道，将其作为独立项目或正式变更处理，不在原目录里静默扩张范围。

## 工作规则

- 每次工作先读 `00-project-control/project-profile.md` 和 `delivery-register.md`。
- 新证据先登记来源，再进入判断和报告。
- 客户口头要求进入 `change-register.md`，评估范围、周期、费用和风险后才执行。
- 风险、问题和决策记录在同一台账，但类型、负责人和状态必须分开。
- 周报只报告可核查进展、阻塞、决定和下一周期承诺。
- 交付文件不删除失败记录；用状态和版本说明它已失效或被替代。
- 涉及生产写入、隐私、资金、对外发布或不可逆动作时保留人工批准。

## 完成标准

项目只有同时满足以下条件才算完成：

- 合同范围内的交付物均有版本、状态、负责人和验收记录；
- 验收使用预先冻结的样本和规则；
- 未解决风险已由客户明确接受或进入后续计划；
- 客户知道谁维护系统、多久复查以及什么情况必须停用；
- 数据、账号、代码、文档和成果所有权已按约定交接；
- `handover` 阶段校验通过。

## 禁止事项

- 不用演示效果代替试点验收。
- 不在项目进行中悄悄修改基线、分母或成功标准。
- 不把客户未确认的推断写成事实。
- 不把内部工作笔记直接作为客户最终报告。
- 不为了按时结项隐藏失败样本和未解决风险。
- 不在公开仓库提交客户名称、密钥、内部地址和未脱敏数据。
