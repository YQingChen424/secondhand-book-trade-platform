# 快速启动指南

## ⚠️ 如果网页打不开，按以下步骤操作：

### 步骤1：检查依赖是否安装

```bash
cd frontend
npm install
```

如果安装失败，尝试：
```bash
npm install --legacy-peer-deps
```

### 步骤2：检查配置文件

确保以下文件存在：
- ✅ `babel.config.js` - 已创建
- ✅ `vue.config.js` - 已存在
- ✅ `jsconfig.json` - 已创建
- ✅ `package.json` - 已存在

### 步骤3：启动开发服务器

```bash
npm run serve
```

如果报错，查看具体错误信息。

### 步骤4：常见错误修复

#### 错误1：找不到模块 '@vue/cli-service'
```bash
npm install -D @vue/cli-service @vue/cli-plugin-babel
```

#### 错误2：端口被占用
修改 `vue.config.js` 中的端口号：
```javascript
devServer: {
  port: 8081,  // 改为其他端口
}
```

#### 错误3：路径别名错误
确保 `jsconfig.json` 存在且内容正确（已创建）

#### 错误4：Element Plus图标错误
```bash
npm install @element-plus/icons-vue
```

### 步骤5：完整重新安装（如果以上都不行）

```bash
# Windows PowerShell
Remove-Item -Recurse -Force node_modules
Remove-Item package-lock.json
npm cache clean --force
npm install
npm run serve

# Linux/Mac
rm -rf node_modules package-lock.json
npm cache clean --force
npm install
npm run serve
```

## 检查清单

运行前检查：

- [ ] Node.js 版本 >= 14
- [ ] npm 已安装
- [ ] 已进入 frontend 目录
- [ ] 已运行 `npm install`
- [ ] 所有配置文件存在
- [ ] 后端服务已启动（如果需要API功能）

## 访问地址

启动成功后，访问：
- http://localhost:8080

如果8080被占用，会提示使用其他端口。

## 如果还是不行

1. 打开浏览器开发者工具（F12）
2. 查看Console标签的错误信息
3. 查看Network标签，检查资源加载
4. 复制错误信息，根据错误信息排查

## 最小测试

创建一个最简单的测试文件 `test.html`：

```html
<!DOCTYPE html>
<html>
<head>
  <title>Test</title>
</head>
<body>
  <h1>如果这个能显示，说明浏览器正常</h1>
  <script>
    console.log('JavaScript正常工作');
  </script>
</body>
</html>
```

如果能正常显示，说明浏览器没问题，问题在Vue项目配置。

