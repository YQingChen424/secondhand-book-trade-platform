<template>
  <div class="help">
    <el-card>
      <h1>使用帮助</h1>
      
      <el-collapse>
        <el-collapse-item title="如何注册账号？" name="1">
          <p>点击顶部导航栏的"登录"按钮，然后选择"注册"选项，填写用户名、邮箱、密码等信息即可完成注册。</p>
        </el-collapse-item>
        
        <el-collapse-item title="如何发布书籍？" name="2">
          <p>登录后，点击"发布书籍"菜单，填写书籍信息（ISBN、书名、作者、价格等），上传封面图片，提交后等待管理员审核。</p>
        </el-collapse-item>
        
        <el-collapse-item title="如何购买书籍？" name="3">
          <p>在书籍列表或详情页，点击"立即购买"按钮，填写收货地址和支付方式，创建订单后完成支付即可。</p>
        </el-collapse-item>
        
        <el-collapse-item title="订单状态说明" name="4">
          <ul>
            <li><strong>待付款：</strong>订单已创建，等待买家支付</li>
            <li><strong>已付款：</strong>买家已支付，等待卖家发货</li>
            <li><strong>已发货：</strong>卖家已发货，等待买家确认收货</li>
            <li><strong>已完成：</strong>交易完成，可以评价</li>
            <li><strong>已取消：</strong>订单已取消</li>
            <li><strong>已退款：</strong>订单已退款</li>
          </ul>
        </el-collapse-item>
        
        <el-collapse-item title="热卖指数如何计算？" name="5">
          <p>热卖指数 = α × 浏览量 + β × 销量 + γ × 收藏数</p>
          <p>其中 α、β、γ 为权重系数，管理员可以在后台配置页面调整。</p>
        </el-collapse-item>
        
        <el-collapse-item title="如何使用聊天功能？" name="6">
          <p>在"消息"页面，可以选择对话对象进行聊天。如果订单已创建，可以在订单详情页直接与对方聊天。</p>
        </el-collapse-item>
      </el-collapse>
    </el-card>
  </div>
</template>

<script>
export default {
  name: 'Help'
}
</script>

<style scoped>
.help {
  max-width: 1000px;
  margin: 0 auto;
}
</style>

