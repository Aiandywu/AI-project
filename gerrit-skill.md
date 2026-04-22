# Gerrit Skill

## 概述

Gerrit skill 允许通过 Claude Code 与 Gerrit 代码审查服务器的 REST API 进行交互。该技能支持查询项目、变更、用户、组等信息，并支持管理操作。

## 认证

Gerrit REST API 支持 HTTP 基本认证 (Basic Auth) 和 Digest 认证。本技能默认使用 HTTP 基本认证，通过命令行参数传递凭证。

**注意**：建议使用个人访问令牌 (Token) 代替密码，以提高安全性。

## 命令语法

```
gerrit <子命令> [选项]
```

## 子命令列表

| 子命令 | 描述 |
|--------|------|
| `projects` | 列出所有项目或获取特定项目信息 |
| `changes` | 查询变更列表或获取变更详情 |
| `accounts` | 获取用户账户信息 |
| `groups` | 列出组或获取组详情 |
| `access` | 查询项目的访问权限 |
| `config` | 获取服务器配置 |

## 全局选项

| 选项 | 描述 | 必需 |
|------|------|------|
| `--url <URL>` | Gerrit 服务器基础 URL (例如: `https://gerrit.example.com`) | 是 |
| `--user <用户名>` | 认证用户名 | 是 |
| `--token <令牌>` | 个人访问令牌 (或密码) | 是 |
| `--insecure` | 跳过 SSL 证书验证 (仅用于测试) | 否 |
| `--debug` | 启用调试输出 | 否 |

## 子命令详情

### projects

列出项目或获取项目详情。

```
gerrit projects [选项]
```

**选项**:
- `--project <项目名>`: 指定项目名称，获取单个项目信息 (可选)
- `--limit <数量>`: 限制返回的项目数量 (默认: 50)
- `--skip <数量>`: 跳过前 N 个项目 (用于分页)
- `--prefix <前缀>`: 只返回名称以指定前缀开头的项目
- `--description`: 包含项目描述
- `--state <状态>`: 过滤项目状态 (`ACTIVE`, `READ_ONLY`, `HIDDEN`)

**示例**:
```bash
# 列出所有项目
gerrit projects --url https://gerrit.example.com --user alice --token xxxx

# 获取特定项目信息
gerrit projects --project myproject --url ... --user ... --token ...
```

### changes

查询变更列表或获取变更详情。

```
gerrit changes [选项]
```

**选项**:
- `--query <查询字符串>`: Gerrit 搜索查询 (例如: `status:open project:myproject`)
- `--change-id <变更ID>`: 获取特定变更的详情
- `--limit <数量>`: 限制返回的变更数量 (默认: 25)
- `--skip <数量>`: 跳过前 N 个变更
- `--o <选项>`: 指定返回字段 (例如: `CURRENT_REVISION,CURRENT_COMMIT`)
- `--comments`: 包含评论
- `--messages`: 包含消息
- `--labels`: 包含标签信息

**示例**:
```bash
# 查询所有打开的变更
gerrit changes --query "status:open" --url ... --user ... --token ...

# 获取特定变更详情
gerrit changes --change-id myproject~master~I1234567890 --url ... --user ... --token ...
```

### accounts

获取用户账户信息。

```
gerrit accounts [选项]
```

**选项**:
- `--account-id <账户ID>`: 获取特定用户信息 (用户名或邮箱)
- `--self`: 获取当前认证用户的信息
- `--details`: 包含详细信息 (姓名、邮箱等)
- `--emails`: 包含用户的邮箱地址
- `--ssh-keys`: 包含用户的 SSH 公钥

**示例**:
```bash
# 获取当前用户信息
gerrit accounts --self --url ... --user ... --token ...

# 获取特定用户信息
gerrit accounts --account-id alice --url ... --user ... --token ...
```

### groups

列出组或获取组详情。

```
gerrit groups [选项]
```

**选项**:
- `--group <组名>`: 获取特定组信息
- `--owned`: 只列出当前用户拥有的组
- `--members`: 包含组成员列表
- `--include-groups`: 包含子组信息

**示例**:
```bash
# 列出所有组
gerrit groups --url ... --user ... --token ...

# 获取特定组信息
gerrit groups --group Administrators --url ... --user ... --token ...
```

### access

查询项目的访问权限。

```
gerrit access [选项]
```

**选项**:
- `--project <项目名>`: 项目名称 (必需)
- `--branch <分支名>`: 特定分支 (可选)
- `--as-user <用户名>`: 模拟指定用户的权限视图

**示例**:
```bash
# 获取项目的访问权限
gerrit access --project myproject --url ... --user ... --token ...
```

### config

获取服务器配置信息。

```
gerrit config [选项]
```

**选项**:
- `--section <节名>`: 特定配置节 (例如: `auth`, `gerrit`)
- `--all`: 获取所有配置

**示例**:
```bash
# 获取所有配置
gerrit config --all --url ... --user ... --token ...
```

## 输出格式

默认输出为 JSON 格式，便于脚本处理。可以使用 `--json` 选项显式指定 (默认已启用)。未来可能支持表格格式。

## 错误处理

- 认证失败: 返回 401 错误
- 权限不足: 返回 403 错误
- 资源不存在: 返回 404 错误
- 服务器错误: 返回 5xx 错误

所有错误都会以人类可读的消息输出，并包含错误代码。

## 环境变量

虽然本技能设计为使用命令行参数，但也可以使用环境变量避免重复输入：

- `GERRIT_URL`: Gerrit 服务器 URL
- `GERRIT_USER`: 认证用户名
- `GERRIT_TOKEN`: 个人访问令牌

如果同时提供了命令行参数和环境变量，命令行参数优先。

## 示例工作流

### 1. 列出所有活跃项目
```bash
gerrit projects --url https://gerrit.company.com --user alice --token xxxx --state ACTIVE
```

### 2. 查询我的待审核变更
```bash
gerrit changes --query "owner:self status:open" --url ... --user ... --token ... --limit 10
```

### 3. 检查项目权限
```bash
gerrit access --project important-project --url ... --user ... --token ...
```

### 4. 获取用户信息
```bash
gerrit accounts --account-id bob --url ... --user ... --token ...
```

## API 端点参考

本技能使用 Gerrit REST API，主要端点包括：

- `GET /a/projects/` - 项目列表
- `GET /a/projects/{project-name}` - 项目详情
- `GET /a/changes/` - 变更查询
- `GET /a/changes/{change-id}` - 变更详情
- `GET /a/accounts/{account-id}` - 用户信息
- `GET /a/groups/` - 组列表
- `GET /a/groups/{group-id}` - 组详情
- `GET /a/projects/{project-name}/access` - 访问权限
- `GET /a/config/server/` - 服务器配置

所有 API 调用均以 `/a/` 开头，这是 Gerrit 的认证 API 路径前缀。

## 注意事项

1. **SSL 证书**: 生产环境应使用有效的 SSL 证书，测试环境可使用 `--insecure` 选项跳过验证。
2. **令牌权限**: 确保使用的令牌具有适当的权限执行所需操作。
3. **速率限制**: 注意 API 调用频率，避免触发速率限制。
4. **敏感信息**: 令牌和密码是敏感信息，不要在日志或公开场合暴露。

## 开发说明

此 skill 使用 Claude Code 的 Skill 框架实现。核心功能通过 HTTP 客户端调用 Gerrit REST API 并处理响应。

主要组件:
- 认证处理 (HTTP Basic Auth)
- 命令行参数解析
- API 请求构建
- 响应解析和错误处理
- 输出格式化

## 来源

- [Gerrit Code Review - REST API](https://review.gerrithub.io/Documentation/rest-api.html)
- [Gerrit Code Review - /projects/ REST API](https://gerrit-review.googlesource.com/Documentation/rest-api-projects.html)
- [Gerrit Code Review - /changes/ REST API](https://gerrit.fd.io/r/Documentation/rest-api-changes.html)
- [Gerrit Code Review - /accounts/ REST API](https://docs.huihoo.com/gerrit/2.6/rest-api-accounts.html)
- [Gerrit Code Review - /groups/ REST API](https://docs.huihoo.com/gerrit/2.6/rest-api-groups.html)