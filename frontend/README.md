# 前端项目说明

## 快速启动

```bash
# 1. 安装依赖
npm install

# 2. 启动开发服务器
npm run serve

# 3. 访问 http://localhost:8080
```

## 项目结构

```
frontend/
├── public/          # 静态资源
├── src/
│   ├── api/        # API接口
│   ├── router/     # 路由配置
│   ├── store/      # Vuex状态管理
│   ├── views/      # 页面组件
│   ├── App.vue     # 根组件
│   └── main.js     # 入口文件
├── babel.config.js # Babel配置
├── vue.config.js   # Vue CLI配置
├── jsconfig.json   # 路径别名配置
└── package.json    # 依赖配置
```

## 环境要求

- Node.js >= 14
- npm >= 6

## 常见问题

详见 [TROUBLESHOOTING.md](./TROUBLESHOOTING.md)

## 开发

```bash
# 开发模式
npm run serve

# 构建生产版本
npm run build
```

## 依赖说明

- Vue 3 - 前端框架
- Vue Router - 路由管理
- Vuex - 状态管理
- Element Plus - UI组件库
- ECharts - 数据可视化
- Axios - HTTP客户端

