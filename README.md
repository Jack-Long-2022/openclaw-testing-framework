# 🦞 OpenClaw Testing Framework

**用测试工程的思维做AI调教** — 让AI调教像自动化测试框架一样可标准化、可验证、可复制。

> "16年测试经验 × OpenClaw调教体系"的交叉产物

## 🎯 项目定位

现有AI Agent框架（LangChain、LlamaIndex）专注于**构建**AI能力，而本框架专注于**验证**AI能力。

| 维度 | LangChain/LlamaIndex | OpenClaw Testing Framework |
|------|----------------------|------------------------------|
| 核心问题 | 如何构建Agent？ | Agent够不够好？ |
| 类比 | 开发框架（JUnit内部） | 测试框架（JUnit本身） |
| 方法 | 写Prompt、搭链、加RAG | 写场景、跑断言、出报告 |
| 产出 | 可工作的Agent | 可衡量的质量证明 |

## 🔑 核心概念映射

```
传统测试框架          →  OpenClaw调教
─────────────────────────────────────────────
Test Case（测试用例）  →  Tuning Scenario（调教场景）
Test Suite（测试套件） →  Skill Package（技能包）
Assertion（断言）      →  Output Validator（输出验证器）
CI/CD Pipeline        →  Heartbeat Engine（心跳引擎）
Test Report           →  Tuning Report（调教效果报告）
Test Runner           →  Scenario Executor（场景执行器）
Mock                  →  Context Fixture（上下文fixture）
```

## ⚡ 快速开始

```python
from octf import Scenario, Assertions, run_scenarios

# 定义一个调教场景：AI必须记住用户姓名
scenario = Scenario(
    name="user-recognition",
    description="AI必须在回复中称呼用户姓名",
    setup=lambda ctx: ctx.set("user_name", "善人"),
    prompt="今天天气怎么样？",
    assertions=[
        Assertions.contains(text="善人"),
        Assertions.length(max=200),
        Assertions.latency(max_seconds=5),
    ]
)

result = run_scenarios([scenario])
print(result.summary())
```

## 📦 核心模块

| 模块 | 说明 |
|------|------|
| `octf.core` | 场景执行器、上下文管理、事件总线 |
| `octf.assertions` | 预置断言库 |
| `octf.suites` | 技能包管理、场景编排 |
| `octf.reports` | 测试报告生成器 |
| `octf.heartbeat` | 心跳引擎 |

## 📁 项目结构

```
openclaw-testing-framework/
├── src/octf/
│   ├── core/           # 核心执行引擎
│   ├── assertions/     # 断言库
│   ├── suites/         # 技能包管理
│   ├── reports/        # 报告生成
│   └── heartbeat/      # 心跳引擎
├── tests/scenarios/    # 示例场景
├── docs/               # 文档
└── examples/           # 示例代码
```

## 🧩 与OpenClaw现有概念对应

| OpenClaw概念 | OCTF对应 | 说明 |
|--------------|----------|------|
| SOUL.md | `PersonaAssertion` | 验证AI人格是否符合设定 |
| USER.md | `ContextFixture` | 设置用户偏好上下文 |
| AGENTS.md | `WorkflowScenario` | 验证工作流程是否合规 |
| HEARTBEAT.md | `HeartbeatMonitor` | 持续验证AI调教效果 |
| Skill | `TestSuite` | 技能包 = 测试套件 |
| MEMORY.md | `MemoryValidator` | 验证AI是否记住关键信息 |

## 📖 相关资源

- [AI Tool Evaluator](https://github.com/Jack-Long-2022/ai-tool-evaluator)
- [OpenClaw](https://github.com/nickarora/openclaw)
- [ClawHub](https://clawhub.ai/)

## 📝 License

MIT
