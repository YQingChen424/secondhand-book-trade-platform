# 部署文档

## 使用 Docker Compose 部署（推荐）

### 前置要求

- Docker 20.10+
- Docker Compose 2.0+

### 部署步骤

1. **克隆项目**

```bash
git clone <repository-url>
cd secondhand-book-trade-platform
```

2. **配置环境变量**

创建 `.env` 文件（可选，docker-compose.yml 中已包含默认配置）：

```env
DATABASE_URL=mysql+pymysql://bookstore:bookstore123@mysql:3306/bookstore
SECRET_KEY=your-secret-key
JWT_SECRET_KEY=your-jwt-secret-key
```

3. **启动服务**

```bash
docker-compose up -d
```

4. **查看日志**

```bash
docker-compose logs -f
```

5. **停止服务**

```bash
docker-compose down
```

### 访问地址

- 前端: http://localhost:80
- 后端API: http://localhost:5000
- API文档: http://localhost:5000/api/docs
- Nginx代理: http://localhost:8080

## 本地开发部署

### 后端

1. **安装依赖**

```bash
cd backend
pip install -r requirements.txt
```

2. **配置数据库**

创建 MySQL 数据库：

```bash
mysql -u root -p < ../database/init.sql
```

或手动执行：

```sql
CREATE DATABASE bookstore;
USE bookstore;
-- 执行 init.sql 中的 SQL 语句
```

3. **配置环境变量**

创建 `.env` 文件：

```env
DATABASE_URL=mysql+pymysql://root:password@localhost/bookstore
SECRET_KEY=dev-secret-key
JWT_SECRET_KEY=dev-jwt-secret-key
FLASK_ENV=development
```

4. **初始化数据库**

```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

5. **运行应用**

```bash
python run.py
```

### 前端

1. **安装依赖**

```bash
cd frontend
npm install
```

2. **配置环境变量**

创建 `.env` 文件：

```env
VUE_APP_API_BASE_URL=http://localhost:5000/api
```

3. **运行开发服务器**

```bash
npm run serve
```

4. **构建生产版本**

```bash
npm run build
```

## 生产环境部署建议

1. **安全配置**
   - 修改默认的 SECRET_KEY 和 JWT_SECRET_KEY
   - 使用强密码
   - 启用 HTTPS
   - 配置防火墙规则

2. **数据库优化**
   - 定期备份数据库
   - 配置数据库连接池
   - 优化查询索引

3. **性能优化**
   - 使用 Redis 缓存
   - 配置 CDN 加速静态资源
   - 启用 Gzip 压缩

4. **监控与日志**
   - 配置日志收集系统
   - 设置监控告警
   - 定期检查系统资源

