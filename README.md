# 企业 AI Skills

这是 Miles 根据企业 RAG、知识治理、Agent Harness、GEO 实战和架构师系列资料整理的一组 Codex Skills。

这套 Skills 不提供宽泛的“AI 方法论”。每个 Skill 只解决一种决策，并交付一份固定格式的蓝图。

## 能力链

```text
企业提出 AI 需求
        |
        v
首个项目决策书
        |
        +--> 企业知识系统蓝图
        +--> Agent Harness 规格
        +--> 企业 AI 服务蓝图
        +--> GEO 证据与测量计划
```

先使用 `diagnose-enterprise-ai-opportunity` 判断问题是否值得做、应使用哪一层方案。方向明确后，再进入对应的专业 Skill。

## Skills 列表

| Skill | 适合解决的问题 | 唯一交付物 |
|---|---|---|
| `diagnose-enterprise-ai-opportunity` | 企业说想做 AI、RAG、Agent 或培训，但真实问题和优先级尚不清楚 | 首个项目决策书 |
| `design-enterprise-knowledge-system` | 已确定要把分散资料和业务事实变成可检索、可维护的知识系统 | 企业知识系统蓝图 |
| `design-agent-harness` | 已有明确流程，需要把规则、权限、状态、验证和恢复编译进 Agent | Agent Harness 规格 |
| `productize-ai-enterprise-service` | 已有能力或方法，需要收束成一个可卖、可交付、可复用的企业服务 | 企业 AI 服务蓝图 |
| `engineer-geo-evidence` | 需要改善品牌在 AI 答案中的事实、来源、提及和引用，并能重复测量 | GEO 证据与测量计划 |

## 与一般模板的区别

- **先定义什么算对**：验收规则在产出之前确定，不能看到结果后再迁就修改。
- **从对象和契约下手**：拆清输入、判断、动作、角色、状态、证据和异常路径。
- **保留现实反馈**：原始来源、运行轨迹、失败样本和平台回答都应可追溯。
- **把判断放到合适层级**：确定性检查优先，模型评审和人工判断用于高价值模糊问题。
- **默认系统会衰减**：每套方案都包含更新、日落、停止或重构条件。
- **人与 Agent 分开设计**：机器依靠法典运行，人需要角色、胜利条件、反馈和决策空间。

## 目录结构

```text
skills/
  <skill-name>/
    SKILL.md            # 触发条件、主流程、交付物和边界
    agents/openai.yaml  # Codex 中的显示名称和默认提示
    references/         # 评分卡、方法模块和可直接填写的模板
```

`SKILL.md` 只保留执行主线。需要深入判断时，Agent 再读取对应的 `references/`，避免一次加载全部材料。

## 安装

克隆仓库：

```bash
git clone https://github.com/miles-mzy/enterprise-ai-skills.git
cd enterprise-ai-skills
```

安装单个 Skill：

```bash
cp -R skills/diagnose-enterprise-ai-opportunity ~/.codex/skills/
```

安装全部 Skills：

```bash
cp -R skills/* ~/.codex/skills/
```

安装后重启或刷新 Codex，让系统重新读取 Skill 信息。

## 使用原则

- 输入不足时列出待验证假设，不虚构客户数据、ROI、案例和行业基准。
- 一个 Skill 一次只处理一个项目、流程、服务或品牌范围。
- 涉及生产写入、资金、客户沟通、隐私和不可逆操作时，必须保留人工审批。
- 交付物要包含推荐、排除、验证和停止条件，不只给正向建议。
- 仓库不收录客户密钥、内部接口、敏感数据和可识别的客户案例。

## 作者

由 Miles 整理和维护。
