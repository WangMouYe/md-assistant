# md-assistant

一个基于 FastAPI + Vue 3 的 Markdown 文档管理系统，支持文档编辑、文件夹管理、标签分类、全文搜索和云端同步。

## 项目简介

md-assistant 是一个轻量级的个人 Markdown 文档管理工具，旨在提供简洁高效的文档编辑和管理体验。

### 核心特性

- **Markdown 编辑器**：基于 ByteMD，支持实时预览、代码高亮、数学公式、Mermaid 图表
- **文件夹管理**：树形结构组织文档，支持拖拽移动
- **标签系统**：多标签分类，快速筛选文档
- **全文搜索**：基于 SQLite FTS5，支持中文分词
- **分享功能**：生成分享链接，支持密码保护和有效期设置
- **云端同步**：支持同步到 Hugging Face Datasets，数据安全备份
- **用户隔离**：多用户支持，数据完全隔离

## 技术栈

### 后端
- **FastAPI** - 现代化的 Python Web 框架
- **SQLModel** - 基于 Pydantic 的 ORM
- **SQLite** - 轻量级数据库，支持 FTS5 全文搜索
- **JWT** - 用户认证
- **Hugging Face Hub** - 云端数据同步

### 前端
- **Vue 3** - 渐进式 JavaScript 框架
- **TypeScript** - 类型安全
- **Vite** - 快速的构建工具
- **Vue Router** - 路由管理
- **Pinia** - 状态管理
- **Naive UI** - UI 组件库
- **ByteMD** - Markdown 编辑器
- **Axios** - HTTP 客户端

## 项目结构

```
md-assistant/
├── backend/          # FastAPI 后端
│   ├── api/         # API 路由
│   ├── models/      # 数据模型
│   ├── services/    # 业务逻辑
│   ├── utils/       # 工具函数
│   ├── middleware/  # 中间件
│   ├── config.py    # 配置管理
│   └── main.py      # 应用入口
├── frontend/         # Vue 3 前端
│   ├── src/
│   │   ├── views/   # 页面组件
│   │   ├── components/  # 通用组件
│   │   ├── stores/  # Pinia 状态管理
│   │   ├── api/     # API 调用
│   │   ├── utils/   # 工具函数
│   │   └── router/  # 路由配置
│   └── public/
├── storage/          # 本地存储
│   ├── db/          # SQLite 数据库
│   └── uploads/     # 上传的图片
└── mds/             # 设计文档
```

## 快速开始

### 环境要求

- Python 3.10+
- Node.js 18+
- npm 或 yarn

### 后端启动

```bash
# 进入后端目录
cd backend

# 创建虚拟环境（推荐）
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt

# 配置环境变量
cp .env.example .env
# 编辑 .env 文件，设置必要的配置

# 启动开发服务器
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

后端服务将运行在 `http://localhost:8000`

API 文档：`http://localhost:8000/docs`

### 前端启动

```bash
# 进入前端目录
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

前端服务将运行在 `http://localhost:5173`

### 首次使用

1. 访问 `http://localhost:5173`
2. 注册新用户账号
3. 登录后即可开始使用

## 开发指南

### 后端开发

```bash
# 运行测试
pytest

# 代码格式化
black .

# 类型检查
mypy .
```

### 前端开发

```bash
# 构建生产版本
npm run build

# 预览生产构建
npm run preview

# 代码检查
npm run lint
```

## 部署

### Docker 部署（推荐）

```bash
# 构建镜像
docker-compose build

# 启动服务
docker-compose up -d
```

### 手动部署

详见 [部署文档](./mds/0002-design.md#8-部署方案)

## 配置说明

### 后端环境变量

- `DATABASE_URL` - 数据库连接字符串
- `SECRET_KEY` - 应用密钥
- `JWT_SECRET_KEY` - JWT 密钥
- `CORS_ORIGINS` - 允许的跨域源
- `UPLOAD_DIR` - 文件上传目录
- `HF_ENCRYPTION_KEY` - Hugging Face Token 加密密钥

### 前端环境变量

- `VITE_API_BASE_URL` - 后端 API 地址

## 文档

- [需求文档](./mds/0001-requirements.md)
- [设计文档](./mds/0002-design.md)

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！

## 联系方式

如有问题或建议，请提交 Issue。
