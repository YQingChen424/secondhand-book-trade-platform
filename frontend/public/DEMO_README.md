# 二手书交易平台 - 演示页面说明

本目录包含5个独立的演示页面，展示二手书交易平台的所有核心功能。

## 📄 演示页面列表

### 1. demo-home.html - 首页演示
**功能展示：**
- ✅ 用户登录/注册功能
- ✅ 书籍搜索功能（支持书名、作者、学院搜索）
- ✅ 热卖排行榜 Top 10 展示
- ✅ 书籍卡片列表展示
- ✅ 点击书籍跳转到详情页

**访问方式：**
直接在浏览器中打开 `demo-home.html`

### 2. demo-book-detail.html - 书籍详情页
**功能展示：**
- ✅ 书籍详细信息展示（ISBN、作者、出版社、版本等）
- ✅ 浏览量、收藏量、销量统计
- ✅ 书籍成色显示
- ✅ 库存状态
- ✅ 立即购买功能
- ✅ 收藏/取消收藏功能
- ✅ 联系卖家功能

**访问方式：**
- 从首页点击书籍卡片
- 或直接访问：`demo-book-detail.html?id=1`

### 3. demo-orders.html - 订单管理页
**功能展示：**
- ✅ 创建新订单（选择书籍、数量、地址、支付方式）
- ✅ "我购买的"订单列表
- ✅ "我出售的"订单列表
- ✅ 订单状态管理：
  - 待付款 (pending_payment)
  - 已付款 (paid)
  - 已发货 (shipped)
  - 已完成 (completed)
  - 已取消 (cancelled)
  - 已退款 (refunded)
- ✅ 订单操作（支付、发货、确认收货、取消订单）
- ✅ 查看订单详情
- ✅ 联系订单对方

**访问方式：**
直接在浏览器中打开 `demo-orders.html`

### 4. demo-chat.html - 聊天功能页
**功能展示：**
- ✅ 消息列表（显示对话对象、最后消息、未读数量）
- ✅ 选择对话对象开始聊天
- ✅ 发送消息功能
- ✅ 消息时间显示
- ✅ 订单关联显示（如果消息关联订单）
- ✅ 查看关联订单

**访问方式：**
- 直接访问：`demo-chat.html`
- 从其他页面跳转：`demo-chat.html?userId=2` （指定对话用户）
- 从订单页面跳转：`demo-chat.html?userId=2&orderId=1` （关联订单）

### 5. demo-analytics.html - 数据可视化页
**功能展示：**
- ✅ 热卖排行榜 Top 10（柱状图）
- ✅ 订单时间分布（最近30天，柱状图）
- ✅ 学院/专业分布（饼图，可切换）
- ✅ 浏览-转化漏斗（漏斗图）
- ✅ 库存预警表格（库存≤5的书籍）

**访问方式：**
直接在浏览器中打开 `demo-analytics.html`

## 📊 模拟数据说明

所有演示页面都包含完整的模拟数据：

- **20个学生用户**：用户名 student1 ~ student20
- **30本书籍**：涵盖不同学院和专业
- **8个学院**：计算机学院、经济管理学院、文学院、理学院、工学院、医学院、艺术学院、法学院
- **36个订单**：包含各种订单状态
- **40条消息**：用户间的聊天记录
- **收藏信息**：书籍收藏数据

## 🚀 使用说明

### 方式一：直接打开HTML文件
1. 进入 `frontend/public/` 目录
2. 双击任意 `demo-*.html` 文件在浏览器中打开

### 方式二：通过本地服务器访问
```bash
# 进入前端目录
cd frontend

# 启动开发服务器（如果已安装）
npm run serve

# 然后访问：
# http://localhost:8080/demo-home.html
# http://localhost:8080/demo-book-detail.html
# http://localhost:8080/demo-orders.html
# http://localhost:8080/demo-chat.html
# http://localhost:8080/demo-analytics.html
```

### 方式三：通过静态文件服务器
```bash
# 使用Python启动简单HTTP服务器
cd frontend/public
python -m http.server 8000

# 然后访问：
# http://localhost:8000/demo-home.html
```

## 🎯 功能演示流程

### 完整演示流程：
1. **首页** (`demo-home.html`)
   - 点击"登录"按钮，输入用户名（如：student1）和任意密码
   - 使用搜索框搜索书籍
   - 查看热卖排行榜
   - 点击书籍卡片查看详情

2. **书籍详情** (`demo-book-detail.html`)
   - 查看书籍详细信息
   - 点击"收藏"按钮
   - 点击"立即购买"创建订单
   - 点击"联系卖家"进入聊天

3. **订单管理** (`demo-orders.html`)
   - 切换到"创建订单"标签，创建新订单
   - 切换到"我购买的"查看购买订单
   - 切换到"我出售的"查看出售订单
   - 点击"支付"、"发货"等按钮更新订单状态

4. **聊天功能** (`demo-chat.html`)
   - 从左侧消息列表选择对话
   - 发送消息
   - 查看关联订单信息

5. **数据可视化** (`demo-analytics.html`)
   - 查看各种图表
   - 点击"刷新"按钮更新数据
   - 切换学院/专业分布视图

## 📝 注意事项

1. **数据持久化**：所有数据都是前端模拟数据，刷新页面后会重置
2. **用户状态**：登录状态在页面刷新后会丢失
3. **跨页面数据**：页面间的数据传递通过URL参数实现
4. **浏览器兼容性**：建议使用现代浏览器（Chrome、Firefox、Edge）

## 🎨 技术特点

- **纯前端实现**：无需后端服务器，可直接打开使用
- **响应式设计**：适配不同屏幕尺寸
- **数据可视化**：使用 ECharts 5.4.3 实现丰富的图表
- **交互体验**：完整的用户交互和状态管理
- **模拟数据**：包含完整的业务数据模拟

## 📦 文件结构

```
frontend/public/
├── demo-home.html          # 首页演示
├── demo-book-detail.html   # 书籍详情演示
├── demo-orders.html        # 订单管理演示
├── demo-chat.html          # 聊天功能演示
├── demo-analytics.html     # 数据可视化演示
└── DEMO_README.md         # 本说明文档
```

## 🔗 页面间跳转关系

```
demo-home.html
  ├─→ demo-book-detail.html (点击书籍)
  │     ├─→ demo-orders.html (立即购买)
  │     └─→ demo-chat.html (联系卖家)
  │
  └─→ demo-analytics.html (数据可视化)

demo-orders.html
  └─→ demo-chat.html (联系对方)

demo-chat.html
  └─→ demo-orders.html (查看关联订单)
```

---

**提示**：所有演示页面都是独立的，可以单独打开使用，也可以按照上述流程进行完整的功能演示。

