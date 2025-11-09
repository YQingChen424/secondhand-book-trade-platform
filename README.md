# 校园二手书交易平台

一个基于 Flask + Vue3 的校园二手书交易平台，支持书籍发布、搜索、订单管理、即时聊天和数据可视化。

## 技术栈

- **后端**: Python 3.8+ + Flask + SQLAlchemy + JWT
- **前端**: Vue3 + Element Plus + Axios + ECharts
- **数据库**: MySQL 8.0+
- **容器化**: Docker + Docker Compose
- **Web服务器**: Nginx

## 项目结构

```
.
├── backend/                 # Flask后端
│   ├── app/
│   │   ├── __init__.py
│   │   ├── models.py       # 数据模型
│   │   ├── routes/         # 路由模块
│   │   ├── utils/          # 工具函数
│   │   └── config.py       # 配置
│   ├── migrations/         # 数据库迁移
│   ├── tests/              # 测试
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/               # Vue3前端
│   ├── src/
│   │   ├── components/     # 组件
│   │   ├── views/          # 页面
│   │   ├── router/         # 路由
│   │   ├── api/            # API接口
│   │   └── utils/          # 工具
│   ├── package.json
│   └── Dockerfile
├── database/               # 数据库脚本
│   └── init.sql
├── nginx/                  # Nginx配置
│   └── nginx.conf
├── docker-compose.yml      # Docker编排
└── README.md

```

## 功能特性

### 用户功能
- ✅ 用户注册/登录（JWT认证）
- ✅ 书籍发布、编辑、下架
- ✅ 书籍搜索和筛选
- ✅ 订单管理（下单、支付、发货、完成、评价）
- ✅ 即时聊天
- ✅ 个人中心

### 管理功能
- ✅ 用户管理
- ✅ 图书审核
- ✅ 订单监控
- ✅ 系统配置（热卖指数参数）
- ✅ 数据导出（CSV/Excel）

### 数据可视化
- ✅ 热卖排行榜
- ✅ 浏览-转化漏斗
- ✅ 时间热力图
- ✅ 学院/专业分布
- ✅ 库存预警

## 快速开始

### 使用Docker（推荐）

```bash
# 启动所有服务
docker-compose up -d

# 查看日志
docker-compose logs -f

# 停止服务
docker-compose down
```

访问：
- 前端: http://localhost:80
- 后端API: http://localhost:5000
- API文档: http://localhost:5000/api/docs

### 本地开发

#### 后端

```bash
cd backend
pip install -r requirements.txt

# 配置环境变量
export FLASK_APP=app
export FLASK_ENV=development
export DATABASE_URL=mysql://user:password@localhost/bookstore

# 初始化数据库
flask db init
flask db migrate
flask db upgrade

# 运行
flask run
```

#### 前端

```bash
cd frontend
npm install
npm run serve
```

## 数据库初始化

首次运行会自动创建数据库表。也可以手动执行：

```bash
mysql -u root -p < database/init.sql
```

## API文档

启动后端服务后访问: http://localhost:5000/api/docs

## 测试

```bash
# 后端测试
cd backend
pytest --cov=app tests/

# 前端测试
cd frontend
npm run test
```

## 部署

详见 [部署文档](docs/deployment.md)

## 许可证

MIT License

