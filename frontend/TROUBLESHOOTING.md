# 前端问题排查指南

## 常见问题及解决方案

### 1. 无法启动开发服务器

#### 问题：`npm run serve` 报错

**可能原因：**
- 未安装依赖
- Node.js版本不兼容
- 端口被占用

**解决方案：**

```bash
# 1. 删除node_modules和package-lock.json
rm -rf node_modules package-lock.json

# 2. 清理npm缓存
npm cache clean --force

# 3. 重新安装依赖
npm install

# 4. 启动开发服务器
npm run serve
```

**如果使用Windows：**
```powershell
# 删除文件夹
Remove-Item -Recurse -Force node_modules
Remove-Item package-lock.json

# 重新安装
npm install
npm run serve
```

### 2. 页面空白或报错

#### 问题：浏览器控制台报错

**检查步骤：**

1. **打开浏览器开发者工具（F12）**
2. **查看Console标签页的错误信息**
3. **查看Network标签页，检查资源是否加载成功**

**常见错误及解决：**

#### 错误：`Cannot find module '@/xxx'`
- **原因：** 路径别名配置问题
- **解决：** 确保存在 `jsconfig.json` 文件（已创建）

#### 错误：`ElementPlus is not defined`
- **原因：** Element Plus未正确安装
- **解决：**
```bash
npm install element-plus @element-plus/icons-vue
```

#### 错误：`echarts is not defined`
- **原因：** ECharts未正确安装
- **解决：**
```bash
npm install echarts
```

### 3. 页面显示但功能不工作

#### 问题：API请求失败

**检查：**
1. 后端服务是否启动（应运行在 http://localhost:5000）
2. 检查浏览器Network标签，查看API请求状态
3. 检查CORS配置

**解决方案：**
```bash
# 确保后端服务运行
cd backend
python run.py

# 前端应该能正常访问API
```

### 4. 路由不工作

#### 问题：点击菜单无反应或404

**检查：**
1. 确保所有路由组件文件存在
2. 检查 `router/index.js` 配置
3. 检查浏览器控制台错误

### 5. 样式不显示

#### 问题：Element Plus样式丢失

**检查：**
1. 确保 `main.js` 中导入了样式：
```javascript
import 'element-plus/dist/index.css'
```
2. 检查浏览器Network标签，确认CSS文件加载成功

### 6. 图标不显示

#### 问题：Element Plus图标无法显示

**检查：**
1. 确保已安装 `@element-plus/icons-vue`
2. 确保 `main.js` 中正确注册了图标

## 完整启动步骤

### 首次运行

```bash
# 1. 进入前端目录
cd frontend

# 2. 安装依赖（如果还没安装）
npm install

# 3. 检查Node.js版本（需要14+）
node -v

# 4. 启动开发服务器
npm run serve
```

### 启动后

- 开发服务器地址：http://localhost:8080
- 如果8080端口被占用，会自动使用下一个可用端口

### 访问页面

- 首页：http://localhost:8080/
- 书籍列表：http://localhost:8080/books
- 数据可视化：http://localhost:8080/analytics

## 依赖检查清单

确保以下依赖已正确安装：

```bash
# 检查package.json中的依赖
npm list vue
npm list vue-router
npm list vuex
npm list element-plus
npm list echarts
npm list axios
npm list @element-plus/icons-vue
```

如果某个依赖缺失，运行：
```bash
npm install
```

## 环境要求

- **Node.js**: 14.x 或更高版本
- **npm**: 6.x 或更高版本
- **浏览器**: Chrome、Firefox、Edge（最新版本）

## 快速修复命令

如果遇到问题，按顺序执行：

```bash
# 1. 清理并重新安装
rm -rf node_modules package-lock.json
npm cache clean --force
npm install

# 2. 检查配置文件
# 确保存在以下文件：
# - babel.config.js
# - vue.config.js
# - jsconfig.json
# - package.json

# 3. 重新启动
npm run serve
```

## 如果问题仍然存在

1. **查看完整错误信息**
   - 打开浏览器开发者工具（F12）
   - 查看Console和Network标签
   - 复制错误信息

2. **检查文件完整性**
   - 确保所有文件都存在
   - 检查文件内容是否正确

3. **尝试创建新项目测试**
   ```bash
   # 测试Vue CLI是否正常
   npm list -g @vue/cli
   ```

## 联系支持

如果以上方法都无法解决问题，请提供：
- Node.js版本
- npm版本
- 完整的错误信息（从浏览器控制台）
- 执行的操作步骤

