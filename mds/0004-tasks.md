# 执行任务文档：md-assistant 可执行任务清单

## 文档说明

本文档将开发计划转换为可执行的任务清单，每个任务都可以通过一句简单的 prompt 来执行。

**基于文档**：0001-spec.md, 0002-design.md, 0003-plan.md

### 使用方式

1. **单 Agent 执行**：按顺序执行任务
2. **双 Agent 并发**：标记为 `[并发]` 的任务可以同时执行
3. **执行命令**：每个任务都有简短的执行命令，直接复制使用

### 任务状态标记

- ⏳ 待执行
- 🔄 进行中
- ✅ 已完成
- 🔀 可并发执行

---

## Phase 0: 项目初始化（1天）

### 执行策略
- **Agent 1**: 负责后端初始化
- **Agent 2**: 负责前端初始化
- **并发度**: 高（前后端完全独立）

### 任务列表

#### Task 0.1 [并发] 后端项目结构搭建
**状态**: ✅
**负责**: Agent 1

**🚀 直接执行 Prompt**:
```
根据 md-assistant/mds/0002-design.md，执行 Task 0.1：创建后端项目结构，包括 backend/app/ 目录结构（core/db/models/schemas/api/services/utils/middleware）、requirements.txt、.env.example、.gitignore、main.py、config.py、security.py、db/base.py、schemas/common.py，并验证可以启动访问 /docs 和 /health 端点。
```

**详细步骤**:
1. 创建 backend/app/ 目录结构（core/db/models/schemas/api/services/utils/middleware）
2. 创建 requirements.txt 并添加基础依赖
3. 创建 .env.example 和 .gitignore
4. 创建 app/main.py 应用入口
5. 创建 app/core/config.py 配置管理
6. 创建 app/core/security.py 安全工具
7. 创建 app/db/base.py 数据库基类
8. 创建 app/schemas/common.py 通用响应模式
9. 验证项目可以启动（uvicorn app.main:app --reload）

**验收标准**:
- 后端项目结构清晰
- 可以正常启动并访问 /docs
- 健康检查端点 /health 正常

---

#### Task 0.2 [并发] 前端项目结构搭建
**状态**: ✅
**负责**: Agent 2

**🚀 直接执行 Prompt**:
```
根据 md-assistant/mds/0002-design.md，执行 Task 0.2：使用 Vite 创建 Vue 3 + TypeScript 前端项目，安装基础依赖（vue-router、pinia、axios、naive-ui、bytemd），创建目录结构（views/components/stores/api/utils/router/types）、API 客户端、路由配置、本地存储工具，并验证可以启动。
```

**详细步骤**:
1. 使用 Vite 创建 Vue 3 + TypeScript 项目
2. 安装基础依赖（vue-router、pinia、axios、naive-ui、bytemd）
3. 创建目录结构（views/components/stores/api/utils/router/types）
4. 创建 src/api/client.ts API 客户端
5. 创建 src/router/index.ts 路由配置
6. 创建 src/utils/storage.ts 本地存储工具
7. 创建 .env.example 和 .gitignore
8. 验证项目可以启动（npm run dev）

**验收标准**:
- 前端项目结构清晰
- 可以正常启动并访问
- 路由配置正确

---
   .\setup-mcp-servers.ps1 -GitHubToken "your-github-token" -BraveApiKey "your-key"
#### Task 0.3 项目文档和 Git 初始化
**状态**: ✅
**负责**: Agent 1 或 Agent 2

**🚀 直接执行 Prompt**:
```
执行 Task 0.3：创建项目根目录 README.md（包含项目简介、技术栈、快速开始）、.gitignore，初始化 Git 仓库并创建初始提交。
```

**详细步骤**:
1. 创建项目根目录 README.md（项目简介、技术栈、快速开始）
2. 创建项目根目录 .gitignore
3. 初始化 Git 仓库（git init）
4. 创建初始提交

**验收标准**:
- README.md 内容完整
- Git 仓库初始化成功

---

## Phase 1: MVP 核心功能（14天）

### 执行策略
- **前后端并行开发**
- **每个子阶段完成后进行联调**

---

### 1.1 用户认证功能（3天）

#### Task 1.1.1 [并发] 后端用户认证实现
**状态**: ✅
**负责**: Agent 1

**🚀 直接执行 Prompt**:
```
根据 md-assistant/mds/0002-design.md，执行 Task 1.1.1：实现后端用户认证功能，包括创建 User 模型（models/user.py）、用户 Schema（schemas/user.py）、认证服务（services/auth_service.py，包含注册、登录、Token 验证）、认证 API（api/v1/auth.py，包含 POST /register、POST /login、GET /me）、认证依赖（api/deps.py 的 get_current_user），创建数据库迁移脚本，并测试所有认证接口。
```

**详细步骤**:
1. 创建 User 模型（models/user.py）
2. 创建用户相关 Schema（schemas/user.py）
3. 实现认证服务（services/auth_service.py）：注册、登录、Token 验证
4. 实现认证 API（api/v1/auth.py）：POST /register、POST /login、GET /me
5. 实现认证依赖（api/deps.py）：get_current_user
6. 创建数据库迁移脚本
7. 测试所有认证接口

**验收标准**:
- 用户可以注册和登录
- Token 生成和验证正常
- API 文档正确

---

#### Task 1.1.2 [并发] 前端用户认证实现
**状态**: ✅
**负责**: Agent 2

**🚀 直接执行 Prompt**:
```
根据 md-assistant/mds/0002-design.md，执行 Task 1.1.2：实现前端用户认证功能，包括创建认证 Store（stores/auth.ts）、认证 API 封装（api/auth.ts）、登录页面（views/Login.vue）、注册页面（views/Register.vue）、路由守卫配置（router/index.ts）、Token 存储和自动注入，并测试登录注册流程。
```

**详细步骤**:
1. 创建认证 Store（stores/auth.ts）
2. 创建认证 API 封装（api/auth.ts）
3. 创建登录页面（views/Login.vue）
4. 创建注册页面（views/Register.vue）
5. 配置路由守卫（router/index.ts）
6. 实现 Token 存储和自动注入
7. 测试登录注册流程

**验收标准**:
- 用户可以注册和登录
- Token 自动存储和注入
- 路由守卫正常工作

---

#### Task 1.1.3 用户认证联调测试
**状态**: ⏳
**负责**: Agent 1 + Agent 2

**🚀 直接执行 Prompt**:
```
执行 Task 1.1.3：前后端联调用户认证功能，测试注册流程（前端→后端→数据库）、登录流程（前端→后端→Token返回）、Token验证（前端请求携带Token→后端验证）、路由守卫（未登录跳转登录页），并修复发现的问题。
```

**详细步骤**:
1. 测试注册流程（前端 → 后端 → 数据库）
2. 测试登录流程（前端 → 后端 → Token 返回）
3. 测试 Token 验证（前端请求携带 Token → 后端验证）
4. 测试路由守卫（未登录跳转登录页）
5. 修复发现的问题

**验收标准**:
- 完整的认证流程正常工作
- 无明显 Bug

---

### 1.2 文档管理功能（4天）

#### Task 1.2.1 [并发] 后端文档 CRUD 实现
**状态**: ⏳
**负责**: Agent 1

**🚀 直接执行 Prompt**:
```
根据 md-assistant/mds/0002-design.md，执行 Task 1.2.1：实现后端文档 CRUD 功能，包括创建 Document 模型（models/document.py）、文档 Schema（schemas/document.py）、文档服务（services/document_service.py，包含创建、读取、更新、删除、恢复）、文档 API（api/v1/documents.py，包含 GET /documents 分页列表、GET /documents/{id} 详情、POST /documents 创建、PUT /documents/{id} 更新、DELETE /documents/{id} 软删除、POST /documents/{id}/restore 恢复），实现权限验证（用户只能访问自己的文档），并测试所有文档接口。
```

**详细步骤**:
1. 创建 Document 模型（models/document.py）
2. 创建文档相关 Schema（schemas/document.py）
3. 实现文档服务（services/document_service.py）：创建、读取、更新、删除、恢复
4. 实现文档 API（api/v1/documents.py）：
   - GET /documents（分页列表）
   - GET /documents/{id}（详情）
   - POST /documents（创建）
   - PUT /documents/{id}（更新）
   - DELETE /documents/{id}（软删除）
   - POST /documents/{id}/restore（恢复）
5. 实现权限验证（用户只能访问自己的文档）
6. 测试所有文档接口

**验收标准**:
- 文档 CRUD 功能完整
- 权限隔离正常
- API 文档正确

---

#### Task 1.2.2 [并发] 前端文档管理实现
**状态**: ⏳
**负责**: Agent 2

**🚀 直接执行 Prompt**:
```
根据 md-assistant/mds/0002-design.md，执行 Task 1.2.2：实现前端文档管理功能，包括创建文档 Store（stores/document.ts）、文档 API 封装（api/documents.ts）、文档列表组件（components/DocumentList.vue）、首页（views/Home.vue，集成文档列表）、新建文档功能、文档点击跳转编辑页，并测试文档列表和基础交互。
```

**详细步骤**:
1. 创建文档 Store（stores/document.ts）
2. 创建文档 API 封装（api/documents.ts）
3. 创建文档列表组件（components/DocumentList.vue）
4. 创建首页（views/Home.vue）：集成文档列表
5. 实现新建文档功能
6. 实现文档点击跳转编辑页
7. 测试文档列表和基础交互

**验收标准**:
- 文档列表正常显示
- 可以新建文档
- 可以跳转到编辑页

---

#### Task 1.2.3 文档管理联调测试
**状态**: ⏳
**负责**: Agent 1 + Agent 2

**🚀 直接执行 Prompt**:
```
执行 Task 1.2.3：前后端联调文档管理功能，测试文档创建流程、文档列表获取和分页、文档更新流程、文档删除和恢复、权限隔离（不同用户看不到对方文档），并修复发现的问题。
```

**详细步骤**:
1. 测试文档创建流程
2. 测试文档列表获取和分页
3. 测试文档更新流程
4. 测试文档删除和恢复
5. 测试权限隔离（不同用户看不到对方文档）
6. 修复发现的问题

**验收标准**:
- 文档 CRUD 完整流程正常
- 权限隔离正常

---

### 1.3 文件夹管理功能（3天）

#### Task 1.3.1 [并发] 后端文件夹管理实现
**状态**: ⏳
**负责**: Agent 1

**🚀 直接执行 Prompt**:
```
根据 md-assistant/mds/0002-design.md，执行 Task 1.3.1：实现后端文件夹管理功能，包括创建 Folder 模型（models/folder.py）、文件夹 Schema（schemas/folder.py）、文件夹服务（services/folder_service.py，包含创建、获取树结构、删除）、文件夹 API（api/v1/folders.py，包含 GET /folders 树形结构、POST /folders 创建、DELETE /folders/{id} 删除），实现递归查询构建树结构，并测试文件夹接口。
```

**详细步骤**:
1. 创建 Folder 模型（models/folder.py）
2. 创建文件夹相关 Schema（schemas/folder.py）
3. 实现文件夹服务（services/folder_service.py）：创建、获取树结构、删除
4. 实现文件夹 API（api/v1/folders.py）：
   - GET /folders（树形结构）
   - POST /folders（创建）
   - DELETE /folders/{id}（删除）
5. 实现递归查询构建树结构
6. 测试文件夹接口

**验收标准**:
- 文件夹 CRUD 功能完整
- 树形结构正确
- API 文档正确

---

#### Task 1.3.2 [并发] 前端文件夹管理实现
**状态**: ⏳
**负责**: Agent 2

**🚀 直接执行 Prompt**:
```
根据 md-assistant/mds/0002-design.md，执行 Task 1.3.2：实现前端文件夹管理功能，包括创建文件夹 Store（stores/folder.ts）、文件夹 API 封装（api/folders.ts）、文件夹树组件（components/DocumentTree.vue，递归渲染）、更新首页左侧显示文件夹树、实现文件夹展开/收起、点击文件夹筛选文档，并测试文件夹树交互。
```

**详细步骤**:
1. 创建文件夹 Store（stores/folder.ts）
2. 创建文件夹 API 封装（api/folders.ts）
3. 创建文件夹树组件（components/DocumentTree.vue）：递归渲染
4. 更新首页：左侧显示文件夹树
5. 实现文件夹展开/收起
6. 实现点击文件夹筛选文档
7. 测试文件夹树交互

**验收标准**:
- 文件夹树正常显示
- 展开/收起正常
- 点击筛选文档正常

---

#### Task 1.3.3 文件夹管理联调测试
**状态**: ⏳
**负责**: Agent 1 + Agent 2

**🚀 直接执行 Prompt**:
```
执行 Task 1.3.3：前后端联调文件夹管理功能，测试文件夹创建流程、文件夹树结构渲染、文件夹删除（级联删除文档）、按文件夹筛选文档，并修复发现的问题。
```

**详细步骤**:
1. 测试文件夹创建流程
2. 测试文件夹树结构渲染
3. 测试文件夹删除（级联删除文档）
4. 测试按文件夹筛选文档
5. 修复发现的问题

**验收标准**:
- 文件夹管理完整流程正常
- 文档和文件夹关联正常

---

### 1.4 Markdown 编辑器集成（4天）

#### Task 1.4.1 [并发] 后端图片上传实现
**状态**: ⏳
**负责**: Agent 1

**🚀 直接执行 Prompt**:
```
根据 md-assistant/mds/0002-design.md，执行 Task 1.4.1：实现后端图片上传功能，包括创建图片上传 API（api/v1/upload.py 的 POST /upload/image）、实现文件类型验证（jpg、png、gif、webp）、文件大小限制（5MB）、UUID 文件名生成、文件存储到 storage/uploads/、返回图片 URL，并测试图片上传接口。
```

**详细步骤**:
1. 实现图片上传 API（api/v1/upload.py）：POST /upload/image
2. 实现文件类型验证（jpg、png、gif、webp）
3. 实现文件大小限制（5MB）
4. 实现 UUID 文件名生成
5. 实现文件存储到 storage/uploads/
6. 返回图片 URL
7. 测试图片上传接口

**验收标准**:
- 图片上传功能正常
- 文件验证正常
- 返回正确的图片 URL

---

#### Task 1.4.2 [并发] 前端 Markdown 编辑器实现
**状态**: ⏳
**负责**: Agent 2

**🚀 直接执行 Prompt**:
```
根据 md-assistant/mds/0002-design.md，执行 Task 1.4.2：实现前端 Markdown 编辑器功能，包括安装 ByteMD 及相关插件、创建 Markdown 编辑器组件（components/MarkdownEditor.vue）、配置插件（代码高亮、数学公式、Mermaid）、实现图片上传功能（粘贴和点击上传）、创建编辑器页面（views/Editor.vue）、实现自动保存功能（防抖 3 秒）、实现 localStorage 临时保存，并测试编辑器功能。
```

**详细步骤**:
1. 安装 ByteMD 及相关插件
2. 创建 Markdown 编辑器组件（components/MarkdownEditor.vue）
3. 配置插件（代码高亮、数学公式、Mermaid）
4. 实现图片上传功能（粘贴和点击上传）
5. 创建编辑器页面（views/Editor.vue）
6. 实现自动保存功能（防抖 3 秒）
7. 实现 localStorage 临时保存
8. 测试编辑器功能

**验收标准**:
- 编辑器正常工作
- 插件功能正常（代码高亮、数学公式、Mermaid）
- 图片上传正常
- 自动保存正常

---

#### Task 1.4.3 Markdown 编辑器联调测试
**状态**: ⏳
**负责**: Agent 1 + Agent 2

**🚀 直接执行 Prompt**:
```
执行 Task 1.4.3：前后端联调 Markdown 编辑器功能，测试图片上传流程（前端→后端→存储→返回URL）、图片插入到编辑器、编辑器保存文档、新建和编辑文档完整流程、代码高亮/数学公式/Mermaid 渲染，并修复发现的问题。
```

**详细步骤**:
1. 测试图片上传流程（前端 → 后端 → 存储 → 返回 URL）
2. 测试图片插入到编辑器
3. 测试编辑器保存文档
4. 测试新建和编辑文档完整流程
5. 测试代码高亮、数学公式、Mermaid 渲染
6. 修复发现的问题

**验收标准**:
- 完整的编辑流程正常
- 图片上传和显示正常
- 所有插件功能正常

---

### Phase 1 总结验收

#### Task 1.5 Phase 1 端到端测试
**状态**: ⏳
**负责**: Agent 1 + Agent 2

**🚀 直接执行 Prompt**:
```
执行 Task 1.5：Phase 1 完整功能测试，测试完整用户流程（注册→登录→创建文件夹→创建文档→编辑文档→保存）、文档管理（列表、筛选、删除、恢复）、文件夹管理（创建、删除、筛选）、编辑器（文本编辑、图片上传、代码高亮、数学公式、Mermaid），记录所有 Bug 并修复，更新文档。
```

**详细步骤**:
1. 测试完整用户流程：注册 → 登录 → 创建文件夹 → 创建文档 → 编辑文档 → 保存
2. 测试文档管理：列表、筛选、删除、恢复
3. 测试文件夹管理：创建、删除、筛选
4. 测试编辑器：文本编辑、图片上传、代码高亮、数学公式、Mermaid
5. 记录所有 Bug 并修复
6. 更新文档

**验收标准**:
- MVP 核心功能完整可用
- 无严重 Bug
- 文档更新完整

---

## Phase 2: 增强功能（11天）

### 执行策略
- **前后端并行开发**
- **按照原设计实现完整功能**

---

### 2.1 全文搜索功能（4天）

#### Task 2.1.1 [并发] 后端全文搜索实现
**状态**: ⏳
**负责**: Agent 1

**🚀 直接执行 Prompt**:
```
根据 md-assistant/mds/0002-design.md，执行 Task 2.1.1：实现后端全文搜索功能（使用 FTS5），包括创建 SearchIndex 模型、创建 FTS5 虚拟表（search_index_fts5）、实现搜索服务（services/search_service.py，包含文档内容索引更新、FTS5 全文搜索实现、搜索结果排序、支持中文分词集成 jieba）、实现搜索 API（api/v1/search.py 的 GET /search?q=关键词&page=1&page_size=20）、实现触发器或应用层逻辑自动更新 SearchIndex，并测试搜索接口。
```

**详细步骤**:
1. 创建 SearchIndex 模型
2. 创建 FTS5 虚拟表（search_index_fts5）
3. 实现搜索服务（services/search_service.py）：
   - 文档内容索引更新（标题 + 正文，去除 Markdown 语法）
   - FTS5 全文搜索实现
   - 搜索结果排序（标题权重更高）
   - 支持中文分词（集成 jieba）
4. 实现搜索 API（api/v1/search.py）：
   - GET /search?q=关键词&page=1&page_size=20
5. 实现触发器或应用层逻辑，自动更新 SearchIndex
6. 测试搜索接口

**验收标准**:
- FTS5 全文搜索功能正常
- 中文分词正常
- 搜索结果排序正确
- SearchIndex 自动更新正常

---

#### Task 2.1.2 [并发] 前端搜索功能实现
**状态**: ⏳
**负责**: Agent 2

**🚀 直接执行 Prompt**:
```
根据 md-assistant/mds/0002-design.md，执行 Task 2.1.2：实现前端搜索功能，包括创建搜索栏组件（components/SearchBar.vue）、创建搜索 API 封装（api/search.ts）、更新首页顶部添加搜索栏、实现实时搜索（防抖 300ms）、实现搜索结果显示，并测试搜索功能。
```

**详细步骤**:
1. 创建搜索栏组件（components/SearchBar.vue）
2. 创建搜索 API 封装（api/search.ts）
3. 更新首页：顶部添加搜索栏
4. 实现实时搜索（防抖 300ms）
5. 实现搜索结果显示
6. 测试搜索功能

**验收标准**:
- 搜索栏正常工作
- 实时搜索正常
- 搜索结果正确显示

---

#### Task 2.1.3 搜索功能联调测试
**状态**: ⏳
**负责**: Agent 1 + Agent 2

**🚀 直接执行 Prompt**:
```
执行 Task 2.1.3：前后端联调搜索功能，测试搜索标题、搜索内容、搜索结果分页、搜索性能（创建多个文档测试），并修复发现的问题。
```

**详细步骤**:
1. 测试搜索标题
2. 测试搜索内容
3. 测试搜索结果分页
4. 测试搜索性能（创建多个文档测试）
5. 修复发现的问题

**验收标准**:
- 搜索功能完整可用
- 性能可接受

---

### 2.2 标签系统（3天）

#### Task 2.2.1 [并发] 后端标签系统实现
**状态**: ⏳
**负责**: Agent 1

**🚀 直接执行 Prompt**:
```
根据 md-assistant/mds/0002-design.md，执行 Task 2.2.1：实现后端标签系统功能，包括创建 Tag 模型和 DocumentTag 关联表（models/tag.py）、标签 Schema（schemas/tag.py）、标签服务（services/tag_service.py，包含创建、获取、更新、删除、关联文档）、标签 API（api/v1/tags.py，包含 GET /tags 获取所有标签、POST /tags 创建标签、PUT /tags/{id} 更新标签、DELETE /tags/{id} 删除标签、POST /documents/{id}/tags 添加标签、DELETE /documents/{id}/tags/{tag_id} 移除标签），并测试标签接口。
```

**详细步骤**:
1. 创建 Tag 模型和 DocumentTag 关联表（models/tag.py）
2. 创建标签相关 Schema（schemas/tag.py）
3. 实现标签服务（services/tag_service.py）：创建、获取、更新、删除、关联文档
4. 实现标签 API（api/v1/tags.py）：
   - GET /tags（获取所有标签）
   - POST /tags（创建标签）
   - PUT /tags/{id}（更新标签）
   - DELETE /tags/{id}（删除标签）
   - POST /documents/{id}/tags（添加标签）
   - DELETE /documents/{id}/tags/{tag_id}（移除标签）
5. 测试标签接口

**验收标准**:
- 标签 CRUD 功能完整
- 文档标签关联正常
- API 文档正确

---

#### Task 2.2.2 [并发] 前端标签系统实现
**状态**: ⏳
**负责**: Agent 2

**🚀 直接执行 Prompt**:
```
根据 md-assistant/mds/0002-design.md，执行 Task 2.2.2：实现前端标签系统功能，包括创建标签 Store（stores/tag.ts）、标签 API 封装（api/tags.ts）、标签管理组件（components/TagManager.vue）、文档标签组件（components/DocumentTags.vue）、更新编辑器页面集成标签组件、更新文档列表显示标签并支持按标签筛选，并测试标签功能。
```

**详细步骤**:
1. 创建标签 Store（stores/tag.ts）
2. 创建标签 API 封装（api/tags.ts）
3. 创建标签管理组件（components/TagManager.vue）
4. 创建文档标签组件（components/DocumentTags.vue）
5. 更新编辑器页面：集成标签组件
6. 更新文档列表：显示标签，支持按标签筛选
7. 测试标签功能

**验收标准**:
- 标签管理功能正常
- 文档可以添加/移除标签
- 按标签筛选正常

---

#### Task 2.2.3 标签系统联调测试
**状态**: ⏳
**负责**: Agent 1 + Agent 2

**🚀 直接执行 Prompt**:
```
执行 Task 2.2.3：前后端联调标签系统功能，测试标签创建/编辑/删除、文档添加/移除标签、按标签筛选文档、标签颜色显示，并修复发现的问题。
```

**详细步骤**:
1. 测试标签创建、编辑、删除
2. 测试文档添加/移除标签
3. 测试按标签筛选文档
4. 测试标签颜色显示
5. 修复发现的问题

**验收标准**:
- 标签系统完整可用
- 文档标签关联正常

---

### 2.3 分享功能（4天）

#### Task 2.3.1 [并发] 后端分享功能实现
**状态**: ⏳
**负责**: Agent 1

**🚀 直接执行 Prompt**:
```
根据 md-assistant/mds/0002-design.md，执行 Task 2.3.1：实现后端分享功能，包括创建 Share 模型（models/share.py）、分享 Schema（schemas/share.py）、分享服务（services/share_service.py，包含创建分享、验证密码、检查过期）、分享 API（api/v1/shares.py，包含 POST /documents/{id}/share 创建分享链接、GET /shares/{share_id} 获取分享文档需验证密码、GET /documents/{id}/shares 获取文档的所有分享链接、DELETE /shares/{share_id} 取消分享）、实现分享密码加密（bcrypt），并测试分享接口。
```

**详细步骤**:
1. 创建 Share 模型（models/share.py）
2. 创建分享相关 Schema（schemas/share.py）
3. 实现分享服务（services/share_service.py）：创建分享、验证密码、检查过期
4. 实现分享 API（api/v1/shares.py）：
   - POST /documents/{id}/share（创建分享链接）
   - GET /shares/{share_id}（获取分享文档，需验证密码）
   - GET /documents/{id}/shares（获取文档的所有分享链接）
   - DELETE /shares/{share_id}（取消分享）
5. 实现分享密码加密（bcrypt）
6. 测试分享接口

**验收标准**:
- 分享功能完整
- 密码验证正常
- 过期时间检查正常

---

#### Task 2.3.2 [并发] 前端分享功能实现
**状态**: ⏳
**负责**: Agent 2

**🚀 直接执行 Prompt**:
```
根据 md-assistant/mds/0002-design.md，执行 Task 2.3.2：实现前端分享功能，包括创建分享对话框组件（components/ShareDialog.vue）、分享页面（views/Share.vue）、分享 API 封装（api/shares.ts）、更新编辑器页面添加分享按钮、实现分享链接生成和复制、实现密码输入和验证、实现分享页面只读展示，并测试分享功能。
```

**详细步骤**:
1. 创建分享对话框组件（components/ShareDialog.vue）
2. 创建分享页面（views/Share.vue）
3. 创建分享 API 封装（api/shares.ts）
4. 更新编辑器页面：添加分享按钮
5. 实现分享链接生成和复制
6. 实现密码输入和验证
7. 实现分享页面只读展示
8. 测试分享功能

**验收标准**:
- 分享对话框正常工作
- 分享链接可以复制
- 分享页面正常显示
- 密码保护正常

---

#### Task 2.3.3 分享功能联调测试
**状态**: ⏳
**负责**: Agent 1 + Agent 2

**🚀 直接执行 Prompt**:
```
执行 Task 2.3.3：前后端联调分享功能，测试创建分享链接（无密码）、创建分享链接（有密码）、分享链接访问、密码验证、过期时间功能、移动端适配，并修复发现的问题。
```

**详细步骤**:
1. 测试创建分享链接（无密码）
2. 测试创建分享链接（有密码）
3. 测试分享链接访问
4. 测试密码验证
5. 测试过期时间功能
6. 测试移动端适配
7. 修复发现的问题

**验收标准**:
- 分享功能完整可用
- 密码保护正常
- 移动端显示正常

---

### Phase 2 总结验收

#### Task 2.4 Phase 2 端到端测试
**状态**: ⏳
**负责**: Agent 1 + Agent 2

**🚀 直接执行 Prompt**:
```
执行 Task 2.4：Phase 2 完整功能测试，测试搜索功能（搜索标题、内容、分页）、标签系统（创建标签、关联文档、筛选）、分享功能（创建分享、密码保护、访问分享页）、完整流程（创建文档→添加标签→分享→搜索），记录所有 Bug 并修复，更新文档。
```

**详细步骤**:
1. 测试搜索功能：搜索标题、内容、分页
2. 测试标签系统：创建标签、关联文档、筛选
3. 测试分享功能：创建分享、密码保护、访问分享页
4. 测试完整流程：创建文档 → 添加标签 → 分享 → 搜索
5. 记录所有 Bug 并修复
6. 更新文档

**验收标准**:
- Phase 2 所有功能完整可用
- 无严重 Bug
- 文档更新完整

---

## Phase 3: 高级功能（7天）

### 执行策略
- **前后端并行开发**
- **基于简化设计，云同步直接备份 SQLite 文件**

---

### 3.1 回收站功能（2天）

#### Task 3.1.1 [并发] 后端回收站实现
**状态**: ⏳
**负责**: Agent 1

**🚀 直接执行 Prompt**:
```
根据 md-assistant/mds/0002-design.md，执行 Task 3.1.1：实现后端回收站功能，包括实现回收站 API（api/v1/documents.py 的 GET /documents/trash 获取回收站列表、DELETE /documents/{id}/permanent 永久删除）、更新文档服务确保软删除正常工作，并测试回收站接口。
```

**详细步骤**:
1. 实现回收站 API（api/v1/documents.py）：
   - GET /documents/trash（获取回收站列表）
   - DELETE /documents/{id}/permanent（永久删除）
2. 更新文档服务：确保软删除正常工作
3. 测试回收站接口

**验收标准**:
- 回收站列表正常
- 恢复功能正常
- 永久删除功能正常

---

#### Task 3.1.2 [并发] 前端回收站实现
**状态**: ⏳
**负责**: Agent 2

**🚀 直接执行 Prompt**:
```
根据 md-assistant/mds/0002-design.md，执行 Task 3.1.2：实现前端回收站功能，包括创建回收站页面（views/Trash.vue）、更新导航栏添加回收站入口、实现恢复文档功能、实现永久删除功能、实现清空回收站功能，并测试回收站功能。
```

**详细步骤**:
1. 创建回收站页面（views/Trash.vue）
2. 更新导航栏：添加回收站入口
3. 实现恢复文档功能
4. 实现永久删除功能
5. 实现清空回收站功能
6. 测试回收站功能

**验收标准**:
- 回收站页面正常显示
- 恢复功能正常
- 永久删除功能正常

---

#### Task 3.1.3 回收站功能联调测试
**状态**: ⏳
**负责**: Agent 1 + Agent 2

**🚀 直接执行 Prompt**:
```
执行 Task 3.1.3：前后端联调回收站功能，测试删除文档到回收站、从回收站恢复文档、永久删除文档、清空回收站，并修复发现的问题。
```

**详细步骤**:
1. 测试删除文档到回收站
2. 测试从回收站恢复文档
3. 测试永久删除文档
4. 测试清空回收站
5. 修复发现的问题

**验收标准**:
- 回收站功能完整可用
- 软删除和恢复正常

---

### 3.2 云同步功能（5天）

#### Task 3.2.1 [并发] 后端云同步实现
**状态**: ⏳
**负责**: Agent 1

**🚀 直接执行 Prompt**:
```
根据 md-assistant/mds/0002-design.md，执行 Task 3.2.1：实现后端云同步功能（导出为文件系统结构），包括安装和配置 huggingface_hub、实现 HF Token 加密存储（AES-256）、实现同步服务（services/sync_service.py，包含导出数据为文件结构、上传文件到 HF 仓库、增量同步、Git Commit 创建、从 HF 仓库拉取备份、数据恢复和冲突处理）、实现同步 API（api/v1/sync.py，包含 GET /sync/config 获取同步配置、PUT /sync/config 更新 HF 配置、POST /sync/backup 手动触发备份异步任务、GET /sync/status 获取同步状态）、实现后台任务队列（使用 Celery 或简单线程池），并测试同步接口。
```

**详细步骤**:
1. 安装和配置 huggingface_hub
2. 实现 HF Token 加密存储（AES-256）
3. 实现同步服务（services/sync_service.py）：
   - 导出数据为文件结构（文档、图片、metadata.json）
   - 上传文件到 HF 仓库
   - 增量同步（仅上传变更文件）
   - Git Commit 创建（记录变更摘要）
   - 从 HF 仓库拉取备份
   - 数据恢复和冲突处理
4. 实现同步 API（api/v1/sync.py）：
   - GET /sync/config（获取同步配置）
   - PUT /sync/config（更新 HF 配置）
   - POST /sync/backup（手动触发备份，异步任务）
   - GET /sync/status（获取同步状态）
5. 实现后台任务队列（使用 Celery 或简单线程池）
6. 测试同步接口

**验收标准**:
- HF Token 加密存储正常
- 可以导出为文件系统结构
- 增量同步功能正常
- 可以从 HF 恢复数据
- 异步任务正常工作

---

#### Task 3.2.2 [并发] 前端云同步实现
**状态**: ⏳
**负责**: Agent 2

**🚀 直接执行 Prompt**:
```
根据 md-assistant/mds/0002-design.md，执行 Task 3.2.2：实现前端云同步功能，包括创建设置页面（views/Settings.vue）、创建同步管理组件（components/SyncManager.vue）、创建同步 API 封装（api/sync.ts）、实现 HF 配置表单（Token 和 Repo ID）、实现手动备份按钮、实现备份进度显示（轮询状态）、实现备份历史记录显示，并测试同步功能。
```

**详细步骤**:
1. 创建设置页面（views/Settings.vue）
2. 创建同步管理组件（components/SyncManager.vue）
3. 创建同步 API 封装（api/sync.ts）
4. 实现 HF 配置表单（Token 和 Repo ID）
5. 实现手动备份按钮
6. 实现备份进度显示（轮询状态）
7. 实现备份历史记录显示
8. 测试同步功能

**验收标准**:
- 可以配置 HF Token 和 Repo ID
- 可以手动触发备份
- 备份进度正常显示
- 备份历史记录正常显示

---

#### Task 3.2.3 云同步功能联调测试
**状态**: ⏳
**负责**: Agent 1 + Agent 2

**🚀 直接执行 Prompt**:
```
执行 Task 3.2.3：前后端联调云同步功能，测试 HF 配置保存、手动备份功能、备份文件上传到 HF、从 HF 恢复数据（可选）、错误处理（网络错误、认证失败等），并修复发现的问题。
```

**详细步骤**:
1. 测试 HF 配置保存
2. 测试手动备份功能
3. 测试备份文件上传到 HF
4. 测试从 HF 恢复数据（可选）
5. 测试错误处理（网络错误、认证失败等）
6. 修复发现的问题

**验收标准**:
- 云同步功能完整可用
- 备份和恢复正常
- 错误处理正常

---

### Phase 3 总结验收

#### Task 3.3 Phase 3 端到端测试
**状态**: ⏳
**负责**: Agent 1 + Agent 2

**🚀 直接执行 Prompt**:
```
执行 Task 3.3：Phase 3 完整功能测试，测试回收站（删除、恢复、永久删除）、云同步（配置、备份、恢复）、完整流程（创建文档→删除→恢复→备份到云端），记录所有 Bug 并修复，更新文档。
```

**详细步骤**:
1. 测试回收站：删除、恢复、永久删除
2. 测试云同步：配置、备份、恢复
3. 测试完整流程：创建文档 → 删除 → 恢复 → 备份到云端
4. 记录所有 Bug 并修复
5. 更新文档

**验收标准**:
- Phase 3 所有功能完整可用
- 无严重 Bug
- 文档更新完整

---

## 快速执行指南

### 单 Agent 顺序执行

如果您只使用一个 Agent，建议按以下顺序执行：

```
Phase 0: 项目初始化
→ Task 0.1: 后端项目结构搭建
→ Task 0.2: 前端项目结构搭建
→ Task 0.3: 项目文档和 Git 初始化

Phase 1: MVP 核心功能
→ Task 1.1.1: 后端用户认证实现
→ Task 1.1.2: 前端用户认证实现
→ Task 1.1.3: 用户认证联调测试
→ Task 1.2.1: 后端文档 CRUD 实现
→ Task 1.2.2: 前端文档管理实现
→ Task 1.2.3: 文档管理联调测试
→ Task 1.3.1: 后端文件夹管理实现
→ Task 1.3.2: 前端文件夹管理实现
→ Task 1.3.3: 文件夹管理联调测试
→ Task 1.4.1: 后端图片上传实现
→ Task 1.4.2: 前端 Markdown 编辑器实现
→ Task 1.4.3: Markdown 编辑器联调测试
→ Task 1.5: Phase 1 端到端测试

Phase 2: 增强功能
→ Task 2.1.1: 后端简单搜索实现
→ Task 2.1.2: 前端搜索功能实现
→ Task 2.1.3: 搜索功能联调测试
→ Task 2.2.1: 后端标签系统实现
→ Task 2.2.2: 前端标签系统实现
→ Task 2.2.3: 标签系统联调测试
→ Task 2.3.1: 后端分享功能实现
→ Task 2.3.2: 前端分享功能实现
→ Task 2.3.3: 分享功能联调测试
→ Task 2.4: Phase 2 端到端测试

Phase 3: 高级功能
→ Task 3.1.1: 后端回收站实现
→ Task 3.1.2: 前端回收站实现
→ Task 3.1.3: 回收站功能联调测试
→ Task 3.2.1: 后端云同步实现
→ Task 3.2.2: 前端云同步实现
→ Task 3.2.3: 云同步功能联调测试
→ Task 3.3: Phase 3 端到端测试
```

---

### 双 Agent 并发执行

如果您使用两个 Agent 并发工作，建议按以下策略：

#### Phase 0（1天）
```
Agent 1: Task 0.1 后端项目结构搭建
Agent 2: Task 0.2 前端项目结构搭建
[并发执行，完成后]
Agent 1 或 2: Task 0.3 项目文档和 Git 初始化
```

#### Phase 1（14天）
```
# 1.1 用户认证（3天）
Agent 1: Task 1.1.1 后端用户认证实现
Agent 2: Task 1.1.2 前端用户认证实现
[并发执行，完成后]
Agent 1 + 2: Task 1.1.3 用户认证联调测试

# 1.2 文档管理（4天）
Agent 1: Task 1.2.1 后端文档 CRUD 实现
Agent 2: Task 1.2.2 前端文档管理实现
[并发执行，完成后]
Agent 1 + 2: Task 1.2.3 文档管理联调测试

# 1.3 文件夹管理（3天）
Agent 1: Task 1.3.1 后端文件夹管理实现
Agent 2: Task 1.3.2 前端文件夹管理实现
[并发执行，完成后]
Agent 1 + 2: Task 1.3.3 文件夹管理联调测试

# 1.4 Markdown 编辑器（4天）
Agent 1: Task 1.4.1 后端图片上传实现
Agent 2: Task 1.4.2 前端 Markdown 编辑器实现
[并发执行，完成后]
Agent 1 + 2: Task 1.4.3 Markdown 编辑器联调测试

# Phase 1 验收
Agent 1 + 2: Task 1.5 Phase 1 端到端测试
```

#### Phase 2（11天）
```
# 2.1 搜索功能（2天）
Agent 1: Task 2.1.1 后端简单搜索实现
Agent 2: Task 2.1.2 前端搜索功能实现
[并发执行，完成后]
Agent 1 + 2: Task 2.1.3 搜索功能联调测试

# 2.2 标签系统（3天）
Agent 1: Task 2.2.1 后端标签系统实现
Agent 2: Task 2.2.2 前端标签系统实现
[并发执行，完成后]
Agent 1 + 2: Task 2.2.3 标签系统联调测试

# 2.3 分享功能（4天）
Agent 1: Task 2.3.1 后端分享功能实现
Agent 2: Task 2.3.2 前端分享功能实现
[并发执行，完成后]
Agent 1 + 2: Task 2.3.3 分享功能联调测试

# Phase 2 验收
Agent 1 + 2: Task 2.4 Phase 2 端到端测试
```

#### Phase 3（7天）
```
# 3.1 回收站（2天）
Agent 1: Task 3.1.1 后端回收站实现
Agent 2: Task 3.1.2 前端回收站实现
[并发执行，完成后]
Agent 1 + 2: Task 3.1.3 回收站功能联调测试

# 3.2 云同步（3天）
Agent 1: Task 3.2.1 后端云同步实现
Agent 2: Task 3.2.2 前端云同步实现
[并发执行，完成后]
Agent 1 + 2: Task 3.2.3 云同步功能联调测试

# Phase 3 验收
Agent 1 + 2: Task 3.3 Phase 3 端到端测试
```

---

## 任务总结

### 任务统计

| Phase | 任务数量 | 并发任务 | 联调任务 | 预计时间 |
|-------|---------|---------|---------|---------|
| Phase 0 | 3 | 2 | 0 | 1天 |
| Phase 1 | 13 | 8 | 4 | 14天 |
| Phase 2 | 10 | 6 | 3 | 13天 |
| Phase 3 | 7 | 4 | 2 | 9天 |
| **总计** | **33** | **20** | **9** | **37天** |

### 时间估算

- **单 Agent 顺序执行**: 约 37 个工作日（7.5周）
- **双 Agent 并发执行**: 约 20-22 个工作日（4-4.5周）
- **并发效率提升**: 约 40-45%

### 时间调整说明

相比简化设计，原设计增加了以下复杂度：
- **搜索功能**: 从 LIKE 查询改为 FTS5 全文搜索（+2天）
- **云同步**: 从直接备份改为文件系统导出（+2天）
- **总增加**: 4天

---

## 使用示例

### 示例 1：开始 Phase 0

**单句执行命令**（复制给 Agent）：
```
根据 0002-design.md 和 0004-tasks.md，执行 Task 0.1：创建后端项目结构，包括目录结构、requirements.txt、配置文件、数据库模块、应用入口，并验证可以启动。
```

### 示例 2：开始 Phase 1.1（双 Agent 并发）

**Agent 1 执行命令**：
```
根据 0002-design.md 和 0004-tasks.md，执行 Task 1.1.1：实现后端用户认证功能，包括 User 模型、认证服务、认证 API、认证依赖，并测试所有接口。
```

**Agent 2 执行命令**：
```
根据 0002-design.md 和 0004-tasks.md，执行 Task 1.1.2：实现前端用户认证功能，包括认证 Store、登录页面、注册页面、路由守卫，并测试登录注册流程。
```

### 示例 3：联调测试

**联调执行命令**（两个 Agent 协作）：
```
根据 0004-tasks.md，执行 Task 1.1.3：前后端联调用户认证功能，测试注册、登录、Token 验证、路由守卫，并修复发现的问题。
```

---

## 注意事项

### 执行前准备

1. **阅读设计文档**：确保理解 0002-design.md 的完整设计
2. **检查依赖**：确保 Python 3.10+ 和 Node.js 18+ 环境已安装
3. **准备工具**：确保有代码编辑器和浏览器
4. **清华镜像**：使用清华镜像源安装依赖

### 执行中注意

1. **遵循简化设计**：不要过度设计，按照简化版实现
2. **及时测试**：每个任务完成后立即测试
3. **记录问题**：发现问题及时记录，联调时统一解决
4. **保持沟通**：双 Agent 并发时，注意 API 契约的一致性
5. **标记完成**：每完成一个任务，在文档中标记 ✅

### 执行后验收

1. **功能完整**：确保所有功能点都已实现
2. **测试通过**：确保所有测试用例通过
3. **文档更新**：及时更新相关文档
4. **代码提交**：及时提交代码到 Git

---

## 下一步行动

### 立即开始

如果您准备好开始开发，可以直接复制以下命令：

**Phase 0 - 后端初始化（Agent 1）**：
```
根据 0002-design.md 和 0004-tasks.md，执行 Task 0.1：创建后端项目结构
```

**Phase 0 - 前端初始化（Agent 2）**：
```
根据 0002-design.md 和 0004-tasks.md，执行 Task 0.2：创建前端项目结构
```

### 进度跟踪建议

建议在文档中直接标记任务状态：
- ⏳ → 🔄 → ✅
- 每完成一个 Phase，在文档中标记"已完成"

---

## 文档版本

- **版本**: v1.0
- **创建日期**: 2026-01-17
- **基于文档**: 0001-spec.md, 0002-design.md, 0003-plan.md
- **适用场景**: 单 Agent 或双 Agent 并发开发
- **预计完成时间**: 单 Agent 7.5周 / 双 Agent 4-4.5周

---

**祝开发顺利，鲁滨逊先生！** 🚀

