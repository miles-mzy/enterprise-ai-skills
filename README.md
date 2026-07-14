# 企业 AI 项目交付工具包

这是 Miles 面向企业客户的 AI 咨询与项目交付工具包。它以 Markdown 为源文件，把售前诊断、项目立项、专业方案、受控试点、客户验收和运行交接放进同一套可追溯流程。

工具包整合了企业 RAG、知识治理、Agent Harness、Loop Engineering、GEO 实战和架构师系列中的方法。每项方法最终都要落到稳定交付、复核和验收，完整的方案文档只是其中一环。

## 交付架构

```text
内部服务设计
productize-ai-enterprise-service
              |
              v
企业 AI 项目总控
deliver-enterprise-ai-engagement
              |
              v
发现与首个项目决策
diagnose-enterprise-ai-opportunity
              |
      +-------+-------+
      |       |       |
      v       v       v
     RAG    Agent    GEO
知识系统设计  Harness  证据工程
      |       |       |
      +-------+-------+
              v
       试点、验收与交接
```

正式客户项目始终由 `deliver-enterprise-ai-engagement` 管理。三个专业 Skill 只负责各自轨道的领域判断，不能脱离项目范围、证据、变更和验收机制独立运行。

## Skills

| Skill | 商用职责 | 主要产物 |
|---|---|---|
| `deliver-enterprise-ai-engagement` | 初始化项目、控制生命周期、挂载专业轨道、执行阶段检查 | 完整客户项目目录 |
| `diagnose-enterprise-ai-opportunity` | 发现真实业务问题，决定首个项目和最低够用方案 | 首个项目决策书 |
| `design-enterprise-knowledge-system` | 设计知识范围、摄入、检索、评测和治理 | RAG 专业方案包 |
| `design-agent-harness` | 设计流程契约、法典、权限、运行和判定阶梯 | Agent 专业方案包 |
| `engineer-geo-evidence` | 设计问题集、证据资产、平台基线、实验和治理 | GEO 专业方案包 |
| `productize-ai-enterprise-service` | 供 Miles 在项目外设计客户、报价、产品阶梯和复用方式 | 内部服务蓝图 |

## 快速开始

克隆并安装全部 Skills：

```bash
git clone https://github.com/miles-mzy/enterprise-ai-skills.git
cd enterprise-ai-skills
cp -R skills/* ~/.codex/skills/
```

初始化客户项目：

```bash
python skills/deliver-enterprise-ai-engagement/scripts/init_engagement.py \
  --output ~/Projects/client-ai-project \
  --project-name "企业知识系统试点" \
  --client "客户名称" \
  --owner "Miles"
```

完成发现阶段后挂载专业轨道：

```bash
python skills/deliver-enterprise-ai-engagement/scripts/add_delivery_track.py \
  --project-dir ~/Projects/client-ai-project \
  --track rag
```

执行阶段检查：

```bash
python skills/deliver-enterprise-ai-engagement/scripts/validate_engagement.py \
  --project-dir ~/Projects/client-ai-project \
  --stage design
```

`--track` 支持 `rag`、`agent` 和 `geo`。校验器会检查阶段文件、专业轨道和未完成占位符；使用 `--json` 可输出结构化结果。

## 项目目录

```text
client-ai-project/
  00-project-control/       # 范围、交付、角色、数据访问、风险、变更和周报
  01-discovery/             # 访谈、现状、机会评分和首个项目决策
  02-solution-design/       # RAG、Agent 或 GEO 专业方案
  03-pilot-and-validation/  # 测试计划、运行轨迹和验收报告
  04-handover/              # 运行手册、培训、资产交接和最终报告
  99-evidence/              # 来源台账、原始证据位置和工作材料
```

项目默认从 `track: undecided` 开始。完成发现和客户立项后才能挂载一个专业轨道。第二条轨道必须作为独立项目或正式范围变更处理。

## 四个阶段门禁

| 阶段 | 核心问题 | 退出条件 |
|---|---|---|
| 发现 | 问题是否真实、值得解决、能够验证 | 有基线、负责人、验收人、证据和停止条件 |
| 方案 | 对象、规则、数据、权限和评测是否可实施 | 范围与验收规则先于试点冻结 |
| 试点 | 方案能否在真实受控样本中成立 | 完整记录成功、失败、拒答、异常和分母 |
| 交接 | 客户能否独立运行和维护 | 责任、资产、风险、培训和死亡条款完成转移 |

自动校验只确认文件和占位符完整，不替代客户批准、业务验收和专业判断。

## 商用原则

- 客户原话、系统事实、顾问推断和正式决定分开记录。
- 验收规则、测试集和指标分母在看到最终结果前冻结。
- 所有重要结论能够回到来源、版本、运行记录和批准人。
- 口头新增需求先进入变更台账，再评估范围、周期、费用和风险。
- 不因结果不好删除失败样本、拒答或异常。
- 不承诺无法控制的排名、推荐、ROI 或模型行为。
- 公开仓库不提交客户名称、密钥、内部地址和未脱敏数据。

## 目录说明

每个 Skill 使用三层结构：

```text
SKILL.md            # 触发、流程、边界和路由
references/         # 按需读取的方法、评分卡和专业模板
assets/ + scripts/  # 可复制的项目文件和确定性自动化
```

## 作者

由 Miles 整理和维护。
