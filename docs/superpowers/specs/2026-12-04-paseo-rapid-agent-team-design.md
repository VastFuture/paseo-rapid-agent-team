---
title: Paseo Rapid Agent Team
status: approved-for-review
created: 2026-12-04
scope: first implementation
---

# Paseo Rapid Agent Team 设计

## 1. 目标

构建一个可安装到全局 `~/.agents/skills` 的 Agent Skill，把软件开发需求转换为可验证的多 Agent 执行流程，并使用 Paseo 作为唯一执行层。

第一版只解决软件开发任务，不实现新的常驻调度服务、数据库或 Web 控制台。

## 2. 核心判断

Paseo 已经提供工作区、worktree、Agent、消息、状态、计划任务和心跳等底层能力。新项目不应重复实现这些能力，而应提供上层的调度协议：

```text
自然语言需求
  -> 风险与规模判断
  -> 任务拆分与文件所有权划分
  -> Paseo 创建隔离工作区和 Agent
  -> Builder 并行实施
  -> 独立 Reviewer 审查
  -> Lead 进行唯一一次集成验证
  -> 汇总结果、风险和未完成项
```

## 3. 产品形态

仓库采用“协议型 Skill + 机器可读配置”的形式：

- `SKILL.md`：唯一核心入口，定义调度流程、任务契约、停止条件和输出格式。
- `team.config.json`：定义角色、能力、Provider 偏好、并发上限和安全边界。
- `scripts/install.py`：安装到全局 `~/.agents/skills`，默认不覆盖无关文件。
- `scripts/verify.py`：验证文件、配置和 Skill 结构。
- `scripts/uninstall.py`：仅删除本项目管理的文件。
- `tests/`：验证配置和协议中可自动检查的约束。

不提供独立 daemon。Paseo daemon 是运行时依赖，不在本仓库复制或包装。

## 4. 用户入口

用户只需要向当前 Agent 提出软件开发需求，并触发 `paseo-rapid-agent-team` Skill。Skill 的第一条可见响应必须同步：

- 执行档位：Fast、Standard 或 Strict；
- 计划使用的 Agent 数量和角色；
- 是否使用隔离 worktree；
- 验证强度；
- 需要用户决定的不可逆操作或业务语义选择。

普通开发任务不因形式上的“多 Agent”而强行组队。

## 5. 自适应执行档位

### Fast

适用于低风险、单技术域、小范围修改，例如样式、按钮、链接、小 Bug 或单文件逻辑。

- Lead 或一个最匹配的 Builder 执行；
- 不强制创建团队；
- 执行一次针对性验证；
- 不因文件数量本身升级档位。

### Standard

适用于中等改动，且存在两个互不重叠的写入面。

- 最多两个 Builder；
- 只有明确存在并行收益时才并行；
- 每个 Builder 只拥有自己的文件和职责；
- Lead 负责集成验证；
- 必要时增加一个只读 Reviewer，但不重复无效检查。

### Strict

适用于认证、支付、安全、数据迁移、基础设施、大规模重构或不可逆变更。

- 先只读侦察和风险识别；
- 使用隔离 worktree；
- 分阶段执行和验证；
- 使用不同模型家族的 Reviewer；
- 对安全、数据、回滚和部署风险设置明确门禁；
- 未经用户明确授权，不提交、合并、推送或执行不可逆操作。

风险优先于文件数量：风险高必须升级，文件多但低风险不自动升级。

## 6. 角色边界

第一版只定义五类角色：

| 角色 | 职责 | 写入权限 |
|---|---|---|
| `rapid-scout` | 定位代码、识别依赖、风险和测试入口 | 只读 |
| `rapid-builder` | 按任务契约实现明确切片 | 仅负责切片 |
| `rapid-ui-builder` | Web/UI、浏览器交互和视觉相关切片 | 仅负责切片 |
| `rapid-reviewer` | 独立检查 diff、测试证据和契约完成度 | 只读 |
| `rapid-lead` | 用户入口、拆分、分派、集成和最终验证 | 主工作区或集成工作区 |

Worker 不得创建子 Agent。Reviewer 不得修改代码。并行 Worker 的写入范围不得重叠。

## 7. 任务契约

每次委派必须包含以下字段：

- `outcome`：明确的完成结果；
- `owns`：允许修改的文件、目录或模块；
- `context`：相关需求、现有行为和依赖；
- `do_not`：禁止事项和边界；
- `verify`：该切片最小验证命令或检查；
- `return`：必须返回的变更、验证证据和剩余风险。

没有明确 `owns` 和 `verify` 的任务不得进入并行执行。

## 8. Paseo 调度规则

Skill 只调用 Paseo 提供的能力：

- 为需要隔离的任务创建 worktree workspace；
- 创建带明确初始提示的 Agent；
- 通过 Agent 消息发送任务契约和必要的后续指令；
- 查询 Agent 状态和活动；
- 任务完成后汇总证据；
- 在需要时归档 Agent 或 workspace。

跨主机调度时必须始终把 `serverId` 与 `agentId`、`workspaceId` 成对传递，不混用不同主机的资源标识。

默认不使用计划任务和心跳执行一次性开发任务。它们只在用户明确要求持续检查或定时执行时启用。

## 9. 安全和兼容性

- 不读取、复制或提交 API Key、Provider 凭据、`.env`、用户配置和真实日志。
- Worker 禁止 `git reset`、`git clean`、强制 push 以及删除用户未授权的数据。
- 默认使用 worktree 隔离；需要直接修改当前工作区时必须有明确理由。
- 不擅自提交、合并、推送或修改默认 Agent。
- 安装器只管理本项目列出的文件，并在替换前备份同名文件。
- 不改变现有 Paseo CLI、daemon 或用户已有 Skill 的行为。
- 任何失败只回派给负责该切片的 Agent；不因单点失败重跑整个团队。

## 10. 错误处理和停止条件

以下问题不重试，直接报告：凭证缺失、401/403、权限不足、确定性配置错误和不支持的协议。

瞬时网络或 Provider 故障最多重试一次。相同根因在 CLI、Paseo、Worker 和 Provider 层的总恢复预算最多两次。

只有满足以下条件才能报告完成：

1. 所有任务都有明确状态；
2. 主 Agent 完成集成验证；
3. Reviewer 已返回独立审查结果，或已记录为什么不需要 Reviewer；
4. 失败、跳过和未验证项已显式列出；
5. 测试服务、临时 workspace 和浏览器等资源已清理；
6. 未执行用户未授权的不可逆操作。

## 11. 仓库结构

```text
paseo-rapid-agent-team/
├── SKILL.md
├── team.config.json
├── README.md
├── docs/
│   ├── ARCHITECTURE.md
│   ├── INSTALL.md
│   └── superpowers/specs/2026-12-04-paseo-rapid-agent-team-design.md
├── scripts/
│   ├── install.py
│   ├── verify.py
│   └── uninstall.py
└── tests/
    └── test_contract.py
```

## 12. 验证策略

第一版至少验证：

- JSON 配置可解析且角色名唯一；
- 每个角色都声明职责、读写权限和模型/Provider 配置入口；
- Fast、Standard、Strict 三档约束可被静态检查；
- 安装、验证、卸载只触及项目管理的路径；
- 安装后 Skill 文件存在且可被 Agent 发现；
- 不包含凭证、用户配置或本地绝对路径。

运行时验证由实际调用 Skill 的 Agent 按任务契约执行，不由安装器伪造成功结果。

## 13. 明确不做

第一版不做：

- 独立调度 daemon 或 HTTP API；
- Web 控制台和持久化任务数据库；
- 自动提交、自动合并和自动推送；
- 自动猜测用户业务语义；
- 为每个 Provider 复制一套调度流程；
- 跨项目知识库和通用非开发任务编排。

这些能力可以在真实使用证据证明必要后另行设计。
