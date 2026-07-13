# 企业 AI Skills

这是一组由 Miles 整理的 Codex Skills，覆盖企业 AI 需求诊断、知识系统设计、Agent 治理、企业服务产品化和 GEO 证据工程。

## Skills 列表

| Skill | 用途 |
|---|---|
| `diagnose-enterprise-ai-opportunity` | 找到企业真正值得解决的问题，定义可验证的首个 AI 项目 |
| `design-enterprise-knowledge-system` | 设计可治理、可评测、能持续更新的企业知识系统 |
| `design-agent-harness` | 把业务流程改造成可靠、可追溯的 Agent 执行系统 |
| `productize-ai-enterprise-service` | 把个人能力收束成可销售、可交付、可复用的企业 AI 服务 |
| `engineer-geo-evidence` | 建立问题库、证据页、测量和治理一体化的 GEO 方案 |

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

## 设计原则

- 从具体任务和业务决策出发，不从宽泛的 AI 概念出发。
- 主流程保持简洁，详细方法按需从 references 读取。
- 交付物必须能测量、能验收，也要写清不处理什么。
- 不收录客户密钥、内部接口、敏感数据或可识别的客户案例。
- Skill 给出的方案是待验证的判断，不能代替真实业务证据。
