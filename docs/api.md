# API 文档

## 基础信息

- Base URL: `http://localhost:5000/api`
- 认证方式: JWT Bearer Token
- 响应格式: JSON

## 统一响应格式

```json
{
  "code": 200,
  "msg": "操作成功",
  "data": {}
}
```

## 认证接口

### 用户注册

```
POST /auth/register
```

请求体：
```json
{
  "username": "string",
  "email": "string",
  "password": "string",
  "college": "string (可选)",
  "major": "string (可选)",
  "phone": "string (可选)"
}
```

### 用户登录

```
POST /auth/login
```

请求体：
```json
{
  "username": "string",
  "password": "string"
}
```

响应：
```json
{
  "code": 200,
  "msg": "登录成功",
  "data": {
    "token": "jwt_token",
    "user": {}
  }
}
```

### 获取用户信息

```
GET /auth/profile
Headers: Authorization: Bearer {token}
```

## 书籍接口

### 获取书籍列表

```
GET /books?page=1&per_page=20&keyword=xxx&sort=score
```

查询参数：
- `page`: 页码
- `per_page`: 每页数量
- `keyword`: 关键词搜索
- `isbn`: ISBN 搜索
- `author`: 作者搜索
- `college`: 学院筛选
- `major`: 专业筛选
- `min_price`: 最低价格
- `max_price`: 最高价格
- `condition_level`: 成色筛选
- `sort`: 排序方式（score/price_asc/price_desc/created_at）

### 获取书籍详情

```
GET /books/{id}
```

### 发布书籍

```
POST /books
Headers: Authorization: Bearer {token}
```

请求体：
```json
{
  "isbn": "string",
  "title": "string",
  "author": "string",
  "publisher": "string (可选)",
  "edition": "string (可选)",
  "price": 50.00,
  "condition_level": 5,
  "stock": 1,
  "cover_image": "string (可选)",
  "description": "string (可选)",
  "tags": ["tag1", "tag2"],
  "college": "string (可选)",
  "major": "string (可选)"
}
```

### 编辑书籍

```
PUT /books/{id}
Headers: Authorization: Bearer {token}
```

### 下架书籍

```
DELETE /books/{id}
Headers: Authorization: Bearer {token}
```

### 获取热卖书籍

```
GET /books/hot
```

### 收藏/取消收藏

```
POST /books/{id}/favorite
DELETE /books/{id}/favorite
Headers: Authorization: Bearer {token}
```

## 订单接口

### 创建订单

```
POST /orders
Headers: Authorization: Bearer {token}
```

请求体：
```json
{
  "book_id": 1,
  "quantity": 1,
  "shipping_address": "string",
  "payment_method": "online"
}
```

### 获取订单列表

```
GET /orders?role=buyer&status=paid
Headers: Authorization: Bearer {token}
```

查询参数：
- `role`: buyer（我购买的）或 seller（我出售的）
- `status`: 订单状态筛选

### 获取订单详情

```
GET /orders/{id}
Headers: Authorization: Bearer {token}
```

### 更新订单状态

```
PATCH /orders/{id}/status
Headers: Authorization: Bearer {token}
```

请求体：
```json
{
  "status": "paid|shipped|completed|cancelled|refunded"
}
```

### 评价订单

```
POST /orders/{id}/review
Headers: Authorization: Bearer {token}
```

请求体：
```json
{
  "rating": 5,
  "review": "评价内容"
}
```

## 消息接口

### 发送消息

```
POST /messages
Headers: Authorization: Bearer {token}
```

请求体：
```json
{
  "receiver_id": 2,
  "order_id": 1,
  "content": "消息内容"
}
```

### 获取消息列表

```
GET /messages?user_id=2&order_id=1
Headers: Authorization: Bearer {token}
```

### 标记消息已读

```
PUT /messages/{id}/read
Headers: Authorization: Bearer {token}
```

## 数据分析接口

### 热卖排行榜

```
GET /analytics/hotbooks
```

### 浏览-转化漏斗

```
GET /analytics/funnel
```

### 时间热力图

```
GET /analytics/heatmap
```

### 学院/专业分布

```
GET /analytics/distribution?type=college
```

### 库存预警

```
GET /analytics/inventory-alert
Headers: Authorization: Bearer {token}
```

## 管理接口

### 获取用户列表

```
GET /admin/users?page=1&per_page=20
Headers: Authorization: Bearer {admin_token}
```

### 获取待审核书籍

```
GET /admin/books/pending
Headers: Authorization: Bearer {admin_token}
```

### 审核书籍

```
POST /admin/books/{id}/approve
Headers: Authorization: Bearer {admin_token}
```

请求体：
```json
{
  "action": "approve|reject"
}
```

### 获取系统配置

```
GET /admin/config
Headers: Authorization: Bearer {admin_token}
```

### 更新系统配置

```
PUT /admin/config
Headers: Authorization: Bearer {admin_token}
```

请求体：
```json
{
  "hot_score_alpha": { "value": "0.3" },
  "hot_score_beta": { "value": "0.5" },
  "hot_score_gamma": { "value": "0.2" }
}
```

### 导出数据

```
GET /admin/export/books?format=excel
GET /admin/export/orders?format=csv
Headers: Authorization: Bearer {admin_token}
```

## 错误码说明

- 200: 成功
- 400: 请求参数错误
- 401: 未认证或认证失败
- 403: 无权限
- 404: 资源不存在
- 500: 服务器内部错误

