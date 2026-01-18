# 设计文档：md-assistant 系统设计

## 1. 系统架构设计

### 1.1 整体架构
- **前后端分离**：FastAPI 后端 + Vue 3 前端
- **数据存储**：SQLite（本地热数据）+ Hugging Face Datasets（云端备份）
- **部署方式**：单机部署，支持 Docker 容器化

### 1.2 核心模块划分
```
md-assistant/
├── backend/          # FastAPI 后端
│   ├── api/         # API 路由
│   │   ├── auth.py  # 认证相关路由
│   │   ├── documents.py  # 文档管理路由
│   │   ├── folders.py    # 文件夹路由
│   │   ├── tags.py       # 标签路由
│   │   ├── shares.py     # 分享路由
│   │   ├── upload.py     # 文件上传路由
│   │   └── sync.py       # 云同步路由
│   ├── models/      # SQLModel 数据模型
│   │   ├── user.py
│   │   ├── document.py
│   │   ├── folder.py
│   │   ├── tag.py
│   │   └── share.py
│   ├── services/    # 业务逻辑层
│   │   ├── auth_service.py      # 认证服务
│   │   ├── document_service.py  # 文档服务
│   │   ├── search_service.py    # 搜索服务
│   │   ├── sync_service.py      # 同步服务
│   │   └── markdown_service.py  # Markdown 处理服务
│   ├── utils/       # 工具函数
│   │   ├── security.py    # 密码加密、JWT
│   │   ├── database.py    # 数据库连接
│   │   ├── hf_client.py   # Hugging Face 客户端
│   │   └── validators.py  # 数据验证
│   ├── middleware/  # 中间件
│   │   ├── auth.py        # 认证中间件
│   │   └── logging.py     # 日志中间件
│   ├── config.py    # 配置管理
│   └── main.py      # 应用入口
├── frontend/         # Vue 3 前端
│   ├── src/
│   │   ├── views/   # 页面组件
│   │   │   ├── Home.vue
│   │   │   ├── Editor.vue
│   │   │   ├── Viewer.vue
│   │   │   ├── Share.vue
│   │   │   └── Settings.vue
│   │   ├── components/  # 通用组件
│   │   │   ├── DocumentTree.vue
│   │   │   ├── DocumentList.vue
│   │   │   ├── MarkdownEditor.vue
│   │   │   ├── ShareDialog.vue
│   │   │   └── SearchBar.vue
│   │   ├── stores/  # Pinia 状态管理
│   │   │   ├── auth.ts
│   │   │   ├── document.ts
│   │   │   ├── folder.ts
│   │   │   └── tag.ts
│   │   ├── api/     # API 调用
│   │   │   └── client.ts
│   │   ├── utils/   # 工具函数
│   │   │   ├── markdown.ts
│   │   │   └── storage.ts
│   │   └── router/  # 路由配置
│   │       └── index.ts
│   └── public/
└── storage/          # 本地存储目录
    ├── db/          # SQLite 数据库
    │   └── md_assistant.db
    └── uploads/     # 上传的图片资源
        └── images/  # 按日期分目录存储
```

### 1.3 数据流设计

#### 1.3.1 文档创建流程
1. 前端：用户点击"新建文档" → 路由跳转到 `/editor`
2. 前端：编辑器组件初始化，加载 ByteMD
3. 用户：输入标题和内容
4. 前端：实时保存到 localStorage（防丢失）
5. 用户：点击保存按钮
6. 前端：发送 `POST /api/documents` 请求
7. 后端：验证 Token → 创建 Document 记录 → 更新 SearchIndex
8. 后端：返回文档 ID 和完整信息
9. 前端：更新路由为 `/editor/{id}`，更新状态管理

#### 1.3.2 文档编辑流程
1. 前端：用户打开文档 → 发送 `GET /api/documents/{id}`
2. 后端：验证权限 → 返回文档内容
3. 前端：加载到编辑器，启用自动保存（防抖 2 秒）
4. 前端：内容变更时发送 `PUT /api/documents/{id}`（节流 5 秒）
5. 后端：更新数据库 → 更新 SearchIndex → 返回成功
6. 前端：显示保存状态提示

#### 1.3.3 分享访问流程
1. 用户：访问 `/share/{share_id}`
2. 前端：检查是否需要密码 → 显示密码输入框
3. 前端：发送 `GET /api/shares/{share_id}`（带密码）
4. 后端：验证密码 → 检查过期时间 → 更新访问计数
5. 后端：返回文档内容（只读）
6. 前端：渲染 Markdown，隐藏编辑功能

### 1.4 请求响应流程

#### 1.4.1 认证流程
1. 用户登录 → 后端验证用户名密码
2. 生成 JWT Token（包含 user_id、username、exp）
3. 返回 Token 给前端
4. 前端存储 Token 到 localStorage
5. 后续请求在 Header 中携带 `Authorization: Bearer {token}`
6. 后端中间件验证 Token，提取 user_id
7. 业务逻辑中使用 user_id 进行数据隔离

#### 1.4.2 错误处理流程
1. 后端捕获异常 → 记录日志 → 返回标准错误格式
2. 前端拦截响应 → 判断状态码
3. 401：清除 Token，跳转登录页
4. 403：显示权限不足提示
5. 404：显示资源不存在
6. 500：显示服务器错误，记录错误信息

---

## 2. 数据库详细设计

### 2.1 表结构设计

#### User 表
- `id`: 主键，自增整数，NOT NULL
- `username`: 用户名，VARCHAR(50)，唯一索引，NOT NULL，长度限制 3-50 字符
- `password_hash`: bcrypt 加密的密码哈希，VARCHAR(255)，NOT NULL
- `hf_token`: Hugging Face Token（AES 加密存储），TEXT，可为 NULL
- `hf_repo_id`: HF 仓库 ID，VARCHAR(100)，可为 NULL
- `email`: 邮箱地址，VARCHAR(100)，可为 NULL，用于找回密码（未来功能）
- `avatar_url`: 头像 URL，VARCHAR(255)，可为 NULL
- `is_active`: 账户是否激活，BOOLEAN，默认 True
- `last_login_at`: 最后登录时间，DATETIME，可为 NULL
- `created_at`: 创建时间，DATETIME，NOT NULL，默认 CURRENT_TIMESTAMP
- `updated_at`: 更新时间，DATETIME，NOT NULL，默认 CURRENT_TIMESTAMP，ON UPDATE CURRENT_TIMESTAMP

**约束说明**：
- username 必须唯一，注册时检查
- password_hash 使用 bcrypt，salt rounds = 12
- hf_token 使用 AES-256 加密存储，密钥存储在环境变量

#### Folder 表
- `id`: 主键，自增整数，NOT NULL
- `name`: 文件夹名称，VARCHAR(100)，NOT NULL，长度限制 1-100 字符
- `parent_id`: 父文件夹 ID（NULL 表示根目录），INTEGER，外键指向 Folder.id，ON DELETE CASCADE
- `user_id`: 所属用户 ID，INTEGER，NOT NULL，外键指向 User.id，ON DELETE CASCADE
- `path`: 完整路径（如 `/docs/project`），VARCHAR(500)，NOT NULL，用于快速查询
- `order`: 排序序号，INTEGER，默认 0，用于自定义排序
- `created_at`: 创建时间，DATETIME，NOT NULL，默认 CURRENT_TIMESTAMP
- `updated_at`: 更新时间，DATETIME，NOT NULL，默认 CURRENT_TIMESTAMP

**约束说明**：
- name 在同一父文件夹下不能重复（同一 user_id + parent_id 组合唯一）
- path 格式：`/{folder1}/{folder2}/...`，根目录为 `/`
- 删除文件夹时，级联删除子文件夹和文档（软删除）
- path 字段通过触发器或应用层维护，确保一致性

#### Document 表
- `id`: 主键，自增整数，NOT NULL
- `title`: 文档标题，VARCHAR(200)，NOT NULL，长度限制 1-200 字符
- `content`: Markdown 内容，TEXT，NOT NULL，默认空字符串
- `folder_id`: 所属文件夹 ID，INTEGER，外键指向 Folder.id，可为 NULL（表示根目录）
- `user_id`: 所属用户 ID，INTEGER，NOT NULL，外键指向 User.id，ON DELETE CASCADE
- `is_deleted`: 软删除标记，BOOLEAN，NOT NULL，默认 False
- `deleted_at`: 删除时间，DATETIME，可为 NULL
- `word_count`: 字数统计，INTEGER，默认 0，用于快速显示
- `read_count`: 阅读次数，INTEGER，默认 0
- `order`: 排序序号，INTEGER，默认 0
- `created_at`: 创建时间，DATETIME，NOT NULL，默认 CURRENT_TIMESTAMP
- `updated_at`: 更新时间，DATETIME，NOT NULL，默认 CURRENT_TIMESTAMP

**约束说明**：
- title 在同一文件夹下不能重复（同一 user_id + folder_id 组合唯一，考虑 NULL）
- content 支持最大 10MB（SQLite TEXT 类型理论上无限制，应用层限制）
- 删除文档时，不删除 Share 记录，但分享链接失效（检查 is_deleted）
- word_count 通过触发器或应用层维护，更新 content 时自动计算
- updated_at 通过触发器自动更新，或应用层在每次更新时设置

#### Tag 表
- `id`: 主键，自增整数，NOT NULL
- `name`: 标签名称，VARCHAR(50)，NOT NULL，长度限制 1-50 字符
- `color`: 标签颜色，VARCHAR(7)，NOT NULL，默认 '#1890ff'，格式 #RRGGBB
- `user_id`: 所属用户 ID，INTEGER，NOT NULL，外键指向 User.id，ON DELETE CASCADE
- `document_count`: 使用该标签的文档数量，INTEGER，默认 0，用于统计
- `created_at`: 创建时间，DATETIME，NOT NULL，默认 CURRENT_TIMESTAMP

**约束说明**：
- name 在同一用户下必须唯一（user_id + name 联合唯一索引）
- color 必须是有效的十六进制颜色值
- document_count 通过触发器或应用层维护，关联文档时自动增减

#### DocumentTag 表（多对多关系）
- `document_id`: 文档 ID，外键指向 Document.id
- `tag_id`: 标签 ID，外键指向 Tag.id
- 联合主键：`(document_id, tag_id)`

#### Share 表
- `id`: UUID 主键，VARCHAR(36)，NOT NULL，格式如 `a1b2c3d4-e5f6-7890-abcd-ef1234567890`
- `document_id`: 文档 ID，INTEGER，NOT NULL，外键指向 Document.id，ON DELETE CASCADE
- `password_hash`: 访问密码哈希（bcrypt），VARCHAR(255)，可为 NULL（无密码）
- `expired_at`: 过期时间，DATETIME，可为 NULL（永久有效）
- `created_at`: 创建时间，DATETIME，NOT NULL，默认 CURRENT_TIMESTAMP
- `access_count`: 访问次数统计，INTEGER，默认 0
- `last_accessed_at`: 最后访问时间，DATETIME，可为 NULL

**约束说明**：
- 一个文档可以创建多个分享链接（支持不同密码、不同有效期）
- password_hash 使用 bcrypt，salt rounds = 10（分享密码强度要求较低）
- expired_at 为空表示永久有效，否则必须大于当前时间
- 访问分享链接时，检查 expired_at 和 document.is_deleted

#### SearchIndex 表（全文搜索）
- `id`: 主键，自增整数，NOT NULL
- `document_id`: 文档 ID，INTEGER，NOT NULL，外键指向 Document.id，ON DELETE CASCADE，唯一索引
- `content`: 可搜索内容，TEXT，NOT NULL，包含标题和正文（去除 Markdown 语法标记）

**FTS5 虚拟表**：
- 创建虚拟表 `search_index_fts5`，使用 FTS5 扩展
- 字段：`document_id`（INTEGER）、`title`（TEXT）、`content`（TEXT）
- 触发器：当 Document 或 SearchIndex 更新时，同步更新 FTS5 表
- 支持中文分词：集成 jieba 分词库，预处理搜索内容

**搜索策略**：
- 标题权重更高：搜索时优先匹配标题
- 支持短语搜索：使用双引号包裹精确短语
- 支持排除词：使用减号排除特定关键词

### 2.2 索引设计

#### 单列索引
- `User.username`: 唯一索引（UNIQUE INDEX）
- `Folder.path`: 普通索引（INDEX），用于路径查询和排序
- `Folder.user_id`: 索引，用于查询用户的所有文件夹
- `Folder.parent_id`: 索引，用于查询子文件夹
- `Document.folder_id`: 索引，用于查询文件夹下的文档
- `Document.user_id`: 索引，用于查询用户的所有文档
- `Document.is_deleted`: 索引，用于过滤已删除文档
- `Document.created_at`: 索引，用于按时间排序
- `Document.updated_at`: 索引，用于按更新时间排序
- `Tag.user_id`: 索引，用于查询用户的所有标签
- `Tag.name`: 索引（与 user_id 联合唯一）
- `Share.document_id`: 索引，用于查询文档的分享链接
- `Share.id`: 主键索引（UUID）
- `SearchIndex.document_id`: 唯一索引

#### 联合索引
- `(Folder.user_id, Folder.parent_id)`: 用于查询用户特定父文件夹下的子文件夹
- `(Document.user_id, Document.folder_id)`: 用于查询用户特定文件夹下的文档
- `(Document.user_id, Document.is_deleted)`: 用于查询用户的回收站
- `(Tag.user_id, Tag.name)`: 联合唯一索引，确保用户标签名唯一
- `(DocumentTag.document_id, DocumentTag.tag_id)`: 联合主键索引

### 2.3 数据库约束和触发器

#### 外键约束
- 所有外键启用 `ON DELETE CASCADE`，确保数据一致性
- 删除用户时，级联删除其所有文件夹、文档、标签、分享链接

#### 触发器设计
1. **Folder.path 自动维护**：
   - INSERT 时：根据 parent_id 计算 path
   - UPDATE parent_id 时：更新自身及所有子文件夹的 path

2. **Document.word_count 自动计算**：
   - INSERT/UPDATE content 时：统计字数并更新 word_count

3. **Tag.document_count 自动维护**：
   - DocumentTag INSERT 时：tag.document_count += 1
   - DocumentTag DELETE 时：tag.document_count -= 1

4. **SearchIndex 同步更新**：
   - Document INSERT/UPDATE 时：更新或创建 SearchIndex 记录
   - Document DELETE 时：删除 SearchIndex 记录
   - 同步更新 FTS5 虚拟表

5. **Document.updated_at 自动更新**：
   - UPDATE 时：自动设置为 CURRENT_TIMESTAMP

### 2.4 数据迁移策略

#### 初始迁移
- 使用 Alembic 管理数据库迁移
- 初始迁移创建所有表、索引、触发器
- 支持回滚操作

#### 版本升级
- 版本号存储在 `schema_migrations` 表
- 升级时检查当前版本，执行增量迁移脚本
- 支持数据迁移（如字段重命名、数据转换）

### 2.5 数据库性能考虑

#### 查询优化
- 避免全表扫描：所有查询都使用索引
- 分页查询：使用 LIMIT/OFFSET，避免加载大量数据
- 预加载关联：使用 SQLAlchemy 的 `joinedload` 或 `selectinload`

#### 写入优化
- 批量插入：使用 `bulk_insert_mappings` 提高性能
- 事务控制：批量操作使用事务，减少提交次数
- 异步更新：SearchIndex 更新可以异步处理（使用后台任务）

#### 数据库维护
- 定期 VACUUM：清理删除数据后的空间碎片
- 定期 ANALYZE：更新统计信息，优化查询计划
- 备份策略：每日自动备份 SQLite 文件

---

## 3. API 设计

### 3.1 统一响应格式

#### 成功响应
```json
{
  "code": 200,
  "message": "success",
  "data": { ... }
}
```

#### 错误响应
```json
{
  "code": 400,
  "message": "错误描述",
  "detail": "详细错误信息（可选）"
}
```

#### 分页响应
```json
{
  "code": 200,
  "message": "success",
  "data": {
    "items": [ ... ],
    "total": 100,
    "page": 1,
    "page_size": 20,
    "total_pages": 5
  }
}
```

### 3.2 错误码定义

| 错误码 | HTTP 状态码 | 说明 |
|--------|------------|------|
| 200 | 200 | 成功 |
| 400 | 400 | 请求参数错误 |
| 401 | 401 | 未认证（Token 无效或过期） |
| 403 | 403 | 无权限访问资源 |
| 404 | 404 | 资源不存在 |
| 409 | 409 | 资源冲突（如用户名已存在） |
| 422 | 422 | 数据验证失败 |
| 500 | 500 | 服务器内部错误 |

### 3.3 认证相关 API

#### POST /api/auth/register
**请求体**：
```json
{
  "username": "string (3-50字符)",
  "password": "string (6-50字符)"
}
```

**响应**：
```json
{
  "code": 200,
  "data": {
    "id": 1,
    "username": "user1",
    "created_at": "2024-01-01T00:00:00"
  }
}
```

**错误**：
- 400: 用户名或密码格式错误
- 409: 用户名已存在

#### POST /api/auth/login
**请求体**：
```json
{
  "username": "string",
  "password": "string"
}
```

**响应**：
```json
{
  "code": 200,
  "data": {
    "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "token_type": "bearer",
    "expires_in": 86400,
    "user": {
      "id": 1,
      "username": "user1"
    }
  }
}
```

**错误**：
- 401: 用户名或密码错误

#### GET /api/auth/me
**请求头**：`Authorization: Bearer {token}`

**响应**：
```json
{
  "code": 200,
  "data": {
    "id": 1,
    "username": "user1",
    "email": "user@example.com",
    "created_at": "2024-01-01T00:00:00"
  }
}
```

### 3.4 文档管理 API

#### GET /api/documents
**查询参数**：
- `page`: 页码，默认 1
- `page_size`: 每页数量，默认 20，最大 100
- `folder_id`: 文件夹 ID（可选）
- `tag_id`: 标签 ID（可选）
- `search`: 搜索关键词（可选）
- `order_by`: 排序字段（created_at/updated_at/title），默认 updated_at
- `order`: 排序方向（asc/desc），默认 desc
- `include_deleted`: 是否包含已删除文档，默认 false

**响应**：分页响应格式

#### GET /api/documents/{id}
**响应**：
```json
{
  "code": 200,
  "data": {
    "id": 1,
    "title": "文档标题",
    "content": "# Markdown 内容",
    "folder_id": 2,
    "folder_name": "文件夹名",
    "tags": [
      {"id": 1, "name": "标签1", "color": "#1890ff"}
    ],
    "word_count": 1000,
    "read_count": 10,
    "created_at": "2024-01-01T00:00:00",
    "updated_at": "2024-01-01T00:00:00"
  }
}
```

#### POST /api/documents
**请求体**：
```json
{
  "title": "文档标题",
  "content": "# Markdown 内容",
  "folder_id": 2  // 可选，NULL 表示根目录
}
```

**响应**：返回创建的文档信息

#### PUT /api/documents/{id}
**请求体**：
```json
{
  "title": "新标题",
  "content": "# 新内容",
  "folder_id": 3  // 可选，移动文档
}
```

**响应**：返回更新后的文档信息

#### DELETE /api/documents/{id}
**响应**：
```json
{
  "code": 200,
  "message": "文档已删除"
}
```

#### POST /api/documents/{id}/restore
**响应**：返回恢复后的文档信息

#### GET /api/documents/trash
**查询参数**：同 GET /api/documents（自动设置 include_deleted=true）

### 3.5 文件夹管理 API

#### GET /api/folders
**查询参数**：
- `tree`: 是否返回树结构，默认 true
- `include_documents`: 是否包含文档列表，默认 false

**响应（树结构）**：
```json
{
  "code": 200,
  "data": [
    {
      "id": 1,
      "name": "文件夹1",
      "path": "/folder1",
      "parent_id": null,
      "children": [
        {
          "id": 2,
          "name": "子文件夹",
          "path": "/folder1/subfolder",
          "parent_id": 1,
          "children": []
        }
      ],
      "document_count": 5
    }
  ]
}
```

#### POST /api/folders
**请求体**：
```json
{
  "name": "文件夹名",
  "parent_id": 1  // 可选，NULL 表示根目录
}
```

#### PUT /api/folders/{id}
**请求体**：
```json
{
  "name": "新名称",
  "parent_id": 2  // 可选，移动文件夹
}
```

**注意**：移动文件夹时，需要更新所有子文件夹的 path

#### DELETE /api/folders/{id}
**错误**：
- 409: 文件夹包含文档或子文件夹，无法删除

### 3.6 标签管理 API

#### GET /api/tags
**响应**：
```json
{
  "code": 200,
  "data": [
    {
      "id": 1,
      "name": "标签1",
      "color": "#1890ff",
      "document_count": 10
    }
  ]
}
```

#### POST /api/tags
**请求体**：
```json
{
  "name": "标签名",
  "color": "#1890ff"  // 可选，默认 #1890ff
}
```

#### POST /api/documents/{id}/tags
**请求体**：
```json
{
  "tag_id": 1
}
```

#### DELETE /api/documents/{id}/tags/{tag_id}
**响应**：返回更新后的文档信息（包含标签列表）

### 3.7 搜索功能 API

#### GET /api/search
**查询参数**：
- `q`: 搜索关键词（必需）
- `folder_id`: 限制文件夹（可选）
- `tag_id`: 限制标签（可选）
- `page`: 页码，默认 1
- `page_size`: 每页数量，默认 20

**响应**：分页响应，每个结果包含：
```json
{
  "id": 1,
  "title": "文档标题",
  "content_snippet": "匹配的内容片段...",
  "folder_name": "文件夹名",
  "tags": [...],
  "created_at": "2024-01-01T00:00:00"
}
```

**搜索逻辑**：
- 使用 FTS5 全文搜索
- 标题匹配权重更高
- 支持中文分词（jieba）
- 高亮匹配关键词（前端处理）

### 3.8 分享功能 API

#### POST /api/documents/{id}/share
**请求体**：
```json
{
  "password": "1234",  // 可选，4-6 位数字
  "expires_in": 86400  // 可选，秒数（24小时=86400，7天=604800），NULL 表示永久
}
```

**响应**：
```json
{
  "code": 200,
  "data": {
    "share_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
    "share_url": "/share/a1b2c3d4-e5f6-7890-abcd-ef1234567890",
    "password": "1234",  // 仅创建时返回
    "expired_at": "2024-01-02T00:00:00",
    "created_at": "2024-01-01T00:00:00"
  }
}
```

#### GET /api/shares/{share_id}
**请求头**（如果设置了密码）：
```json
{
  "X-Share-Password": "1234"
}
```

**响应**：返回文档内容（只读格式）

**错误**：
- 401: 密码错误
- 404: 分享链接不存在或已过期
- 410: 文档已删除

#### GET /api/documents/{id}/shares
**响应**：返回文档的所有分享链接列表

#### DELETE /api/shares/{share_id}
**响应**：删除成功

### 3.9 文件上传 API

#### POST /api/upload/image
**请求方式**：
1. multipart/form-data：`file` 字段
2. application/json：`{"data": "data:image/png;base64,..."}`

**响应**：
```json
{
  "code": 200,
  "data": {
    "url": "/uploads/images/2024/01/01/uuid.png",
    "filename": "uuid.png",
    "size": 102400,
    "width": 800,
    "height": 600
  }
}
```

**限制**：
- 文件类型：jpg, jpeg, png, gif, webp
- 文件大小：最大 5MB
- 自动压缩：超过 2MB 的图片自动压缩
- 存储路径：`/uploads/images/{YYYY}/{MM}/{DD}/{uuid}.{ext}`

### 3.10 云同步 API

#### GET /api/sync/config
**响应**：
```json
{
  "code": 200,
  "data": {
    "hf_repo_id": "username/repo-name",
    "is_configured": true,
    "last_sync_at": "2024-01-01T00:00:00",
    "last_sync_status": "success"
  }
}
```

#### PUT /api/sync/config
**请求体**：
```json
{
  "hf_token": "hf_xxx...",
  "hf_repo_id": "username/repo-name"
}
```

**响应**：返回更新后的配置

#### POST /api/sync/backup
**响应**：
```json
{
  "code": 200,
  "data": {
    "task_id": "uuid",
    "status": "pending",
    "message": "备份任务已创建"
  }
}
```

**注意**：备份是异步任务，需要轮询状态

#### GET /api/sync/status
**查询参数**：`task_id`（可选，查询特定任务）

**响应**：
```json
{
  "code": 200,
  "data": {
    "status": "success",  // pending/running/success/failed
    "progress": 100,
    "message": "备份完成",
    "backup_time": "2024-01-01T00:00:00",
    "files_count": 100,
    "total_size": 10485760
  }
}
```

---

## 4. 前端架构设计

### 4.1 技术栈选择理由
- **Vue 3 + TypeScript**: 类型安全，组合式 API 更灵活
- **ByteMD**: 插件生态丰富，支持数学公式、Mermaid、代码高亮
- **Naive UI**: 组件库轻量，TypeScript 支持好，样式可定制
- **Pinia**: 状态管理，替代 Vuex，更简洁
- **Vue Router**: 路由管理

### 4.2 页面结构
- `/` - 首页（文档列表 + 侧边栏目录树）
- `/editor/:id?` - 编辑器页面（新建/编辑）
- `/view/:id` - 文档查看页（只读）
- `/share/:share_id` - 分享页（只读，移动端适配）
- `/settings` - 设置页（HF 配置、用户信息）

### 4.3 组件设计
- `DocumentTree` - 目录树组件（递归渲染）
- `DocumentList` - 文档列表组件（支持筛选、排序）
- `MarkdownEditor` - Markdown 编辑器（集成 ByteMD）
- `ShareDialog` - 分享对话框（生成链接、设置密码、有效期）
- `SearchBar` - 搜索栏组件（实时搜索建议）

### 4.4 状态管理

#### authStore
- `token`: JWT Token 字符串
- `user`: 当前用户信息对象
- `isAuthenticated`: 是否已认证（计算属性）
- `login(username, password)`: 登录方法
- `logout()`: 登出方法
- `refreshToken()`: 刷新 Token 方法

#### documentStore
- `documents`: 文档列表数组
- `currentDocument`: 当前编辑/查看的文档
- `trashDocuments`: 回收站文档列表
- `loading`: 加载状态
- `fetchDocuments(params)`: 获取文档列表
- `fetchDocument(id)`: 获取单个文档
- `createDocument(data)`: 创建文档
- `updateDocument(id, data)`: 更新文档
- `deleteDocument(id)`: 删除文档
- `restoreDocument(id)`: 恢复文档

#### folderStore
- `folders`: 文件夹树结构
- `expandedFolders`: 展开的文件夹 ID 集合
- `fetchFolders()`: 获取文件夹树
- `createFolder(data)`: 创建文件夹
- `updateFolder(id, data)`: 更新文件夹
- `deleteFolder(id)`: 删除文件夹
- `toggleFolder(id)`: 切换文件夹展开/收起状态

#### tagStore
- `tags`: 标签列表
- `fetchTags()`: 获取所有标签
- `createTag(data)`: 创建标签
- `updateTag(id, data)`: 更新标签
- `deleteTag(id)`: 删除标签

### 4.5 前端路由设计

#### 路由守卫
- **认证守卫**：未登录用户访问受保护路由时，重定向到登录页
- **分享页守卫**：分享页不需要认证，但需要验证分享链接有效性

#### 路由配置
- `/login` - 登录页（未认证用户）
- `/` - 首页（文档列表 + 侧边栏）
- `/editor` - 新建文档编辑器
- `/editor/:id` - 编辑文档
- `/view/:id` - 查看文档（只读）
- `/share/:share_id` - 分享页（公开访问）
- `/settings` - 设置页（用户信息、HF 配置）

### 4.6 组件交互设计

#### DocumentTree 组件
- **功能**：递归渲染文件夹树
- **交互**：
  - 点击文件夹：展开/收起
  - 右键菜单：新建文件夹、重命名、删除
  - 拖拽：移动文件夹或文档
- **性能优化**：虚拟滚动（如果文件夹数量 > 100）

#### MarkdownEditor 组件
- **功能**：集成 ByteMD 编辑器
- **特性**：
  - 双栏模式：编辑 + 预览
  - 单栏模式：仅编辑或仅预览
  - 工具栏：格式化按钮、插入图片、插入链接
  - 快捷键：Ctrl+S 保存、Ctrl+B 加粗等
- **自动保存**：
  - 防抖 2 秒：用户停止输入 2 秒后自动保存到 localStorage
  - 节流 5 秒：每 5 秒最多一次请求后端保存
  - 离开页面提示：有未保存内容时提示用户

#### ShareDialog 组件
- **功能**：创建和管理分享链接
- **交互**：
  - 生成链接：点击"创建分享"生成 UUID 链接
  - 设置密码：可选，4-6 位数字
  - 设置有效期：永久/24小时/7天
  - 复制链接：一键复制到剪贴板
  - 查看统计：访问次数、最后访问时间
  - 取消分享：删除分享链接

#### SearchBar 组件
- **功能**：实时搜索建议
- **交互**：
  - 输入关键词：实时搜索（防抖 300ms）
  - 显示建议：下拉列表显示前 5 条结果
  - 高亮匹配：关键词高亮显示
  - 快捷键：Ctrl+K 聚焦搜索框

### 4.7 用户体验优化

#### 加载状态
- **骨架屏**：列表加载时显示骨架屏
- **加载动画**：按钮点击时显示加载状态
- **进度条**：大文件上传时显示进度条

#### 错误提示
- **Toast 通知**：操作成功/失败提示
- **表单验证**：实时验证输入，显示错误信息
- **网络错误**：显示友好的错误提示，支持重试

#### 响应式设计
- **桌面端**：侧边栏 + 主内容区
- **平板端**：可折叠侧边栏
- **移动端**：底部导航栏，全屏内容区

#### 无障碍设计
- **键盘导航**：支持 Tab 键导航，Enter 键确认
- **屏幕阅读器**：添加 ARIA 标签
- **颜色对比度**：符合 WCAG AA 标准
- **焦点指示**：清晰的焦点样式

---

## 5. 安全设计

### 5.1 认证机制
- **JWT Token**: 登录后返回 Token，前端存储在 localStorage
- **Token 过期**: 24 小时有效期，支持刷新机制
- **密码加密**: 使用 bcrypt，salt rounds = 12

### 5.2 授权机制
- **资源隔离**: 所有 API 请求验证用户 ID，确保用户只能访问自己的数据
- **分享密码**: 使用 bcrypt 加密存储，前端传输时使用 HTTPS

### 5.3 数据安全
- **SQL 注入防护**: SQLModel ORM 自动参数化查询
- **XSS 防护**: 前端渲染 Markdown 时使用 DOMPurify 清理
- **CSRF 防护**: 使用 SameSite Cookie 策略

### 5.4 文件上传安全
- **文件类型验证**: 仅允许图片格式（jpg, png, gif, webp）
- **文件大小限制**: 单文件最大 5MB
- **存储路径**: 使用 UUID 文件名，避免路径遍历攻击
- **文件内容验证**: 检查文件魔数（Magic Number），防止伪造扩展名
- **病毒扫描**: 生产环境可集成 ClamAV 扫描（可选）

### 5.5 敏感数据保护
- **HF Token 加密**: 使用 AES-256 加密存储，密钥存储在环境变量
- **密码传输**: 登录和注册时使用 HTTPS，密码不记录日志
- **分享密码**: 使用 bcrypt 加密，即使数据库泄露也无法直接获取明文

### 5.6 访问控制
- **资源隔离**: 所有数据查询自动添加 `user_id` 过滤条件
- **分享链接验证**: 访问分享链接时验证密码、过期时间、文档状态
- **API 限流**: 使用令牌桶算法，防止暴力破解
  - 登录接口：5 次/分钟
  - 其他接口：100 次/分钟

### 5.7 安全审计
- **操作日志**: 记录关键操作（登录、删除文档、创建分享）
- **异常检测**: 监控异常登录行为（IP 变化、频繁失败）
- **数据备份**: 定期备份，防止数据丢失

---

## 6. 云同步机制设计

### 6.1 备份策略
- **数据结构**: 将 SQLite 数据导出为文件系统结构
  ```
  repo/
  ├── documents/
  │   ├── folder1/
  │   │   ├── doc1.md
  │   │   └── doc2.md
  │   └── doc3.md
  ├── images/
  │   └── {uuid}.png
  └── metadata.json  # 文档元数据（ID映射、标签、分享链接）
  ```

### 6.2 同步流程
1. **导出阶段**: 遍历所有文档，生成 `.md` 文件，保持文件夹结构
2. **上传阶段**: 使用 `huggingface_hub` 上传文件到 HF Datasets
3. **版本控制**: 每次备份创建一个 Git Commit，记录时间戳和变更摘要
4. **增量同步**: 仅上传变更的文件（通过 `updated_at` 判断）

### 6.3 恢复机制
- **拉取备份**: 从 HF 仓库下载文件，解析后导入 SQLite
- **冲突处理**: 以本地数据为准，或提供手动合并界面
- **版本对比**: 显示本地和远程版本的差异，用户选择保留哪个

### 6.4 同步策略详细设计

#### 6.4.1 导出数据结构
```
repo/
├── documents/
│   ├── folder1/
│   │   ├── doc1.md
│   │   └── doc2.md
│   └── doc3.md
├── images/
│   └── {uuid}.png
├── metadata.json
└── .gitattributes  # Git LFS 配置
```

#### 6.4.2 metadata.json 格式
```json
{
  "version": "1.0",
  "exported_at": "2024-01-01T00:00:00",
  "user_id": 1,
  "documents": [
    {
      "id": 1,
      "title": "文档标题",
      "file_path": "documents/folder1/doc1.md",
      "folder_id": 2,
      "tags": [1, 2],
      "created_at": "2024-01-01T00:00:00",
      "updated_at": "2024-01-01T00:00:00"
    }
  ],
  "folders": [
    {
      "id": 2,
      "name": "folder1",
      "path": "/folder1",
      "parent_id": null
    }
  ],
  "tags": [
    {"id": 1, "name": "标签1", "color": "#1890ff"}
  ],
  "shares": [
    {
      "share_id": "uuid",
      "document_id": 1,
      "expired_at": "2024-01-02T00:00:00"
    }
  ]
}
```

#### 6.4.3 增量同步算法
1. **计算变更**：
   - 查询 `updated_at > last_sync_at` 的文档
   - 查询 `updated_at > last_sync_at` 的文件夹
   - 查询新增的标签和分享链接

2. **文件对比**：
   - 计算文件的 MD5 哈希值
   - 对比远程文件的哈希值
   - 仅上传变更的文件

3. **提交信息**：
   - Commit 消息格式：`[Backup] {timestamp} - {changed_files_count} files changed`
   - 记录变更摘要：新增/修改/删除的文件列表

#### 6.4.4 错误处理
- **网络错误**: 重试 3 次，指数退避
- **认证失败**: 提示用户更新 HF Token
- **仓库不存在**: 自动创建仓库
- **冲突处理**: 记录冲突文件，用户手动解决

### 6.5 Git LFS 配置
- **大文件**: 使用 Git LFS 存储图片文件（> 100KB）
- **配置**: `.gitattributes` 文件配置 LFS 跟踪规则
- **优势**: 减少仓库体积，提高克隆速度

---

## 7. 性能优化方案

### 7.1 数据库优化
- **连接池**: SQLAlchemy 连接池，最大连接数 10
- **查询优化**: 使用 `select_related` 减少 N+1 查询
- **全文搜索**: SQLite FTS5 索引，支持中文分词（需集成 jieba）

### 7.2 前端优化
- **代码分割**: 路由级别的懒加载
- **图片优化**: 上传时自动压缩，WebP 格式优先
- **缓存策略**: 文档列表使用内存缓存，5 分钟过期

### 7.3 API 优化
- **分页**: 列表接口默认每页 20 条
- **字段筛选**: 支持 `fields` 参数，仅返回需要的字段
- **压缩**: 启用 gzip 压缩响应
- **ETag 缓存**: 文档内容使用 ETag，减少重复传输
- **条件请求**: 支持 If-None-Match，304 响应

### 7.4 前端性能优化

#### 7.4.1 代码分割
- **路由级别**: 每个路由组件单独打包
- **组件级别**: 大型组件（如编辑器）按需加载
- **第三方库**: 单独打包，利用浏览器缓存

#### 7.4.2 资源优化
- **图片懒加载**: 列表中的图片使用 Intersection Observer
- **图片格式**: 优先使用 WebP，不支持时降级到 PNG/JPEG
- **CDN**: 静态资源使用 CDN 加速（可选）

#### 7.4.3 缓存策略
- **API 缓存**: 
  - 文档列表：5 分钟缓存
  - 文件夹树：10 分钟缓存
  - 标签列表：30 分钟缓存
- **本地存储**:
  - 编辑器内容：实时保存到 localStorage
  - 用户设置：持久化到 localStorage
  - Token：存储在 localStorage（考虑安全性，可改用 httpOnly Cookie）

#### 7.4.4 渲染优化
- **虚拟滚动**: 文档列表超过 100 条时使用虚拟滚动
- **防抖节流**: 搜索、自动保存使用防抖/节流
- **批量更新**: 多个状态更新合并为一次渲染

### 7.5 数据库性能优化

#### 7.5.1 查询优化
- **索引覆盖**: 查询时尽量使用覆盖索引，避免回表
- **分页优化**: 使用 `LIMIT/OFFSET` 时，OFFSET 过大时改用游标分页
- **批量查询**: 使用 `IN` 查询替代多次单独查询

#### 7.5.2 写入优化
- **批量插入**: 使用 `bulk_insert_mappings` 批量插入
- **延迟更新**: SearchIndex 更新可以延迟到后台任务
- **事务优化**: 减少事务范围，避免长时间锁定

#### 7.5.3 数据库配置
- **WAL 模式**: SQLite 启用 WAL（Write-Ahead Logging）模式
- **页面大小**: 设置为 4096 字节
- **缓存大小**: 设置为 -2000（约 8MB）
- **同步模式**: 设置为 NORMAL（平衡性能和安全性）

---

## 8. 部署方案

### 8.1 开发环境
- **后端**: `uvicorn main:app --reload`
- **前端**: `npm run dev` (Vite 开发服务器)
- **数据库**: SQLite 文件，无需额外配置

### 8.2 生产环境
- **Docker Compose**: 
  - 后端容器（FastAPI + uvicorn）
  - 前端容器（Nginx 静态文件服务）
  - 数据卷挂载（SQLite + 上传文件）
- **反向代理**: Nginx 配置，前端 `/`，后端 `/api`
- **环境变量**: 使用 `.env` 文件管理配置（数据库路径、JWT Secret 等）

### 8.3 数据备份
- **定期备份**: Cron 任务每日凌晨备份 SQLite 到 HF
- **本地备份**: 保留最近 7 天的本地 SQLite 快照
- **备份验证**: 备份后验证文件完整性（MD5 校验）

### 8.4 环境配置

#### 8.4.1 开发环境变量
```
DATABASE_URL=sqlite:///./storage/db/md_assistant.db
SECRET_KEY=dev-secret-key-change-in-production
JWT_SECRET_KEY=dev-jwt-secret-change-in-production
JWT_ALGORITHM=HS256
JWT_EXPIRATION_HOURS=24
CORS_ORIGINS=http://localhost:5173
UPLOAD_DIR=./storage/uploads
MAX_UPLOAD_SIZE=5242880
HF_ENCRYPTION_KEY=dev-hf-key-change-in-production
```

#### 8.4.2 生产环境变量
```
DATABASE_URL=sqlite:///./storage/db/md_assistant.db
SECRET_KEY={随机生成，至少32字符}
JWT_SECRET_KEY={随机生成，至少32字符}
JWT_ALGORITHM=HS256
JWT_EXPIRATION_HOURS=24
CORS_ORIGINS=https://yourdomain.com
UPLOAD_DIR=./storage/uploads
MAX_UPLOAD_SIZE=5242880
HF_ENCRYPTION_KEY={随机生成，32字符}
LOG_LEVEL=INFO
```

### 8.5 Docker 部署配置

#### 8.5.1 Dockerfile（后端）
```
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

#### 8.5.2 Dockerfile（前端）
```
FROM node:18-alpine AS builder
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=builder /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/nginx.conf
```

#### 8.5.3 docker-compose.yml
```yaml
version: '3.8'
services:
  backend:
    build: ./backend
    ports:
      - "8000:8000"
    volumes:
      - ./storage:/app/storage
    environment:
      - DATABASE_URL=sqlite:///./storage/db/md_assistant.db
    env_file:
      - .env

  frontend:
    build: ./frontend
    ports:
      - "80:80"
    depends_on:
      - backend
```

### 8.6 监控和日志

#### 8.6.1 日志配置
- **日志级别**: DEBUG（开发）/ INFO（生产）
- **日志格式**: JSON 格式，便于解析
- **日志轮转**: 按天轮转，保留 30 天
- **日志内容**:
  - 请求日志：方法、路径、状态码、响应时间
  - 错误日志：异常堆栈、请求上下文
  - 业务日志：关键操作（创建文档、分享等）

#### 8.6.2 监控指标
- **性能指标**: 
  - API 响应时间（P50/P95/P99）
  - 数据库查询时间
  - 文件上传耗时
- **业务指标**:
  - 用户注册数
  - 文档创建数
  - 分享链接访问数
- **系统指标**:
  - CPU 使用率
  - 内存使用率
  - 磁盘使用率
  - SQLite 数据库大小

#### 8.6.3 告警规则
- **错误率**: 5 分钟内错误率 > 5%
- **响应时间**: P95 响应时间 > 2 秒
- **磁盘空间**: 使用率 > 80%
- **备份失败**: 连续 3 次备份失败

---

## 9. 扩展性考虑

### 9.1 多用户支持
- 当前设计已支持多用户（通过 `user_id` 隔离）
- 未来可扩展为 SaaS 模式，支持团队协作

### 9.2 插件系统
- 编辑器插件：支持自定义 ByteMD 插件
- 后端插件：支持 Webhook 通知、导出为 PDF 等

### 9.3 移动端适配
- 分享页已考虑移动端（响应式布局）
- 未来可开发 PWA 应用，支持离线编辑

### 9.4 国际化支持
- **多语言**: 支持中文、英文（使用 vue-i18n）
- **时区处理**: 所有时间戳使用 UTC，前端根据用户时区显示
- **日期格式**: 根据用户语言环境格式化日期

### 9.5 插件系统设计

#### 9.5.1 编辑器插件
- **自定义插件**: 支持注册 ByteMD 插件
- **插件市场**: 未来可开发插件市场（可选）
- **内置插件**:
  - 数学公式（KaTeX）
  - 代码高亮（Prism.js）
  - Mermaid 图表
  - 目录生成（TOC）
  - 任务列表（Checkbox）

#### 9.5.2 后端插件
- **Webhook**: 文档更新时触发 Webhook
- **导出功能**: 导出为 PDF、HTML、Word
- **导入功能**: 从其他平台导入文档（Notion、Obsidian 等）

### 9.6 协作功能（未来）
- **多人编辑**: 使用 WebSocket 实现实时协作
- **评论系统**: 文档评论和讨论
- **权限管理**: 文件夹级别的权限控制（读/写/管理）
- **版本历史**: 记录文档修改历史，支持版本对比和回滚

---

## 10. 开发优先级

### Phase 1 (MVP)
1. 用户注册/登录
2. 文档 CRUD
3. 基础编辑器（ByteMD）
4. 文件夹管理

### Phase 2
1. 全文搜索
2. 标签系统
3. 分享功能

### Phase 3
1. 云同步
2. 回收站
3. 性能优化

---

## 11. 测试策略

### 11.1 后端测试

#### 11.1.1 单元测试
- **覆盖率目标**: 80% 以上
- **测试框架**: pytest
- **测试内容**:
  - 业务逻辑层（services）
  - 工具函数（utils）
  - 数据验证（validators）

#### 11.1.2 集成测试
- **测试框架**: pytest + FastAPI TestClient
- **测试内容**:
  - API 端点测试
  - 数据库操作测试
  - 认证授权测试

#### 11.1.3 测试数据
- **测试数据库**: 使用内存 SQLite 或临时文件
- **测试 Fixtures**: 使用 pytest fixtures 创建测试数据
- **数据清理**: 每个测试后清理测试数据

### 11.2 前端测试

#### 11.2.1 单元测试
- **测试框架**: Vitest
- **测试内容**:
  - 组件渲染测试
  - 组件交互测试
  - Store 状态管理测试

#### 11.2.2 E2E 测试
- **测试框架**: Playwright 或 Cypress
- **测试场景**:
  - 用户注册登录流程
  - 文档创建编辑流程
  - 分享链接访问流程

### 11.3 性能测试
- **负载测试**: 使用 Locust 或 k6 进行 API 负载测试
- **压力测试**: 测试系统在高负载下的表现
- **基准测试**: 记录关键操作的性能基准

---

## 12. 错误处理和异常场景

### 12.1 常见错误场景

#### 12.1.1 网络错误
- **场景**: 网络断开、超时
- **处理**: 显示友好提示，支持重试
- **前端**: 使用 axios 拦截器统一处理

#### 12.1.2 数据冲突
- **场景**: 并发编辑同一文档
- **处理**: 最后写入获胜，或提示用户解决冲突
- **优化**: 未来可实现乐观锁或操作转换（OT）

#### 12.1.3 存储空间不足
- **场景**: 磁盘空间不足、数据库文件过大
- **处理**: 提示用户清理数据，或扩展存储
- **监控**: 定期检查磁盘使用率

#### 12.1.4 同步失败
- **场景**: HF 同步失败（网络、认证、仓库问题）
- **处理**: 记录错误日志，提示用户检查配置
- **重试**: 支持手动重试，或自动重试（指数退避）

### 12.2 异常恢复机制

#### 12.2.1 数据库损坏
- **检测**: 启动时检查数据库完整性
- **恢复**: 从备份恢复，或使用 `.recover` 命令修复
- **预防**: 定期备份，使用 WAL 模式

#### 12.2.2 文件丢失
- **场景**: 上传的图片文件丢失
- **处理**: 文档中显示占位符，提示文件丢失
- **预防**: 定期校验文件完整性

---

## 13. 数据迁移和升级

### 13.1 数据库迁移
- **工具**: Alembic
- **迁移脚本**: 版本化迁移脚本
- **回滚支持**: 支持回滚到上一版本

### 13.2 数据导入导出
- **导出格式**: JSON 或 Markdown 文件
- **导入格式**: 支持从 Markdown 文件导入
- **批量操作**: 支持批量导入导出

### 13.3 版本兼容性
- **向后兼容**: 新版本兼容旧版本数据格式
- **迁移工具**: 提供数据迁移工具（CLI）
- **文档**: 详细的迁移文档和步骤

---

## 14. 用户体验设计

### 14.1 界面设计原则
- **简洁**: 界面简洁，避免冗余元素
- **一致性**: 统一的视觉风格和交互模式
- **反馈**: 及时的操作反馈（成功/失败提示）
- **容错**: 友好的错误提示，支持撤销操作

### 14.2 交互设计
- **快捷键**: 支持常用快捷键（Ctrl+S 保存、Ctrl+K 搜索）
- **拖拽**: 支持文件夹和文档的拖拽排序
- **右键菜单**: 上下文相关的右键菜单
- **批量操作**: 支持批量选择、删除、移动

### 14.3 视觉设计
- **主题**: 支持亮色/暗色主题切换
- **字体**: 编辑器使用等宽字体（Monaco、Consolas）
- **间距**: 合理的间距和留白
- **图标**: 使用统一的图标库（如 Feather Icons）

---

## 15. 文档和规范

### 15.1 代码规范
- **Python**: 遵循 PEP 8，使用 Black 格式化
- **TypeScript**: 遵循 ESLint 规则，使用 Prettier 格式化
- **提交规范**: 使用 Conventional Commits

### 15.2 API 文档
- **Swagger**: FastAPI 自动生成 Swagger 文档
- **示例**: 提供请求/响应示例
- **错误码**: 详细的错误码说明

### 15.3 用户文档
- **使用指南**: 详细的使用教程
- **FAQ**: 常见问题解答
- **更新日志**: 版本更新记录

---

## 16. 项目管理和协作

### 16.1 版本控制
- **Git Flow**: 使用 Git Flow 工作流
- **分支策略**: 
  - `main`: 生产环境
  - `develop`: 开发环境
  - `feature/*`: 功能分支
  - `hotfix/*`: 热修复分支

### 16.2 项目管理
- **任务管理**: 使用 GitHub Issues 或项目管理工具
- **里程碑**: 按 Phase 划分里程碑
- **优先级**: P0/P1/P2 优先级管理

### 16.3 代码审查
- **Pull Request**: 所有代码变更通过 PR
- **审查要求**: 至少一人审查通过
- **自动化**: CI/CD 自动运行测试和检查

