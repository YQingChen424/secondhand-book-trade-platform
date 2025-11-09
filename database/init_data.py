"""
项目展示用测试数据生成脚本
用于生成丰富的测试数据以展示所有功能
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend'))

from app import create_app, db
from app.models import User, Book, Order, Message, Favorite, Config
from werkzeug.security import generate_password_hash
from datetime import datetime, timedelta
import random
from sqlalchemy import text

app = create_app()

# 测试数据
COLLEGES = ['计算机学院', '经济管理学院', '文学院', '理学院', '工学院', '医学院', '法学院', '艺术学院']
MAJORS = {
    '计算机学院': ['计算机科学与技术', '软件工程', '信息安全', '数据科学与大数据技术'],
    '经济管理学院': ['经济学', '工商管理', '会计学', '金融学'],
    '文学院': ['汉语言文学', '新闻学', '广告学', '英语'],
    '理学院': ['数学与应用数学', '物理学', '化学', '统计学'],
    '工学院': ['机械工程', '电气工程', '土木工程', '材料工程'],
    '医学院': ['临床医学', '护理学', '药学', '生物医学工程'],
    '法学院': ['法学', '社会工作', '政治学与行政学'],
    '艺术学院': ['音乐学', '美术学', '设计学', '表演']
}

BOOK_CATEGORIES = {
    '计算机学院': [
        {'title': 'Python编程从入门到实践', 'author': 'Eric Matthes', 'isbn': '9787115428028', 'price': 89.00},
        {'title': 'Java核心技术', 'author': 'Cay S. Horstmann', 'isbn': '9787111213826', 'price': 139.00},
        {'title': '算法导论', 'author': 'Thomas H. Cormen', 'isbn': '9787111407010', 'price': 128.00},
        {'title': '数据结构与算法分析', 'author': 'Mark Allen Weiss', 'isbn': '9787111544937', 'price': 99.00},
        {'title': '深入理解计算机系统', 'author': 'Randal E. Bryant', 'isbn': '9787111321316', 'price': 139.00},
    ],
    '经济管理学院': [
        {'title': '经济学原理', 'author': 'N.格里高利·曼昆', 'isbn': '9787300278382', 'price': 88.00},
        {'title': '管理学', 'author': '斯蒂芬·P·罗宾斯', 'isbn': '9787300278383', 'price': 75.00},
        {'title': '会计学原理', 'author': 'John J. Wild', 'isbn': '9787300278384', 'price': 65.00},
        {'title': '金融学', 'author': '兹维·博迪', 'isbn': '9787300278385', 'price': 95.00},
    ],
    '文学院': [
        {'title': '中国文学史', 'author': '袁行霈', 'isbn': '9787300278386', 'price': 58.00},
        {'title': '新闻学概论', 'author': '李良荣', 'isbn': '9787300278387', 'price': 42.00},
        {'title': '现代汉语', 'author': '黄伯荣', 'isbn': '9787300278388', 'price': 38.00},
        {'title': '英语语法新思维', 'author': '张满胜', 'isbn': '9787300278389', 'price': 68.00},
    ],
    '理学院': [
        {'title': '高等数学', 'author': '同济大学数学系', 'isbn': '9787300278390', 'price': 78.00},
        {'title': '大学物理', 'author': '马文蔚', 'isbn': '9787300278391', 'price': 56.00},
        {'title': '有机化学', 'author': '邢其毅', 'isbn': '9787300278392', 'price': 88.00},
        {'title': '概率论与数理统计', 'author': '盛骤', 'isbn': '9787300278393', 'price': 48.00},
    ],
}


def create_users():
    """创建测试用户"""
    print("创建用户数据...")
    
    # 创建管理员
    admin = User(
        username='admin',
        email='admin@university.edu',
        password_hash=generate_password_hash('admin123'),
        role='admin',
        college='计算机学院',
        major='计算机科学与技术',
        phone='13800138000'
    )
    db.session.add(admin)
    
    # 创建学生用户
    users = []
    for i in range(1, 21):  # 创建20个学生用户
        college = random.choice(COLLEGES)
        major = random.choice(MAJORS.get(college, ['计算机科学与技术']))
        
        user = User(
            username=f'student{i:02d}',
            email=f'student{i:02d}@university.edu',
            password_hash=generate_password_hash('123456'),
            role='student',
            college=college,
            major=major,
            phone=f'1380000{i:04d}'
        )
        users.append(user)
        db.session.add(user)
    
    db.session.commit()
    print(f"✓ 创建了1个管理员和{len(users)}个学生用户")
    return [admin] + users


def create_books(users):
    """创建测试书籍"""
    print("创建书籍数据...")
    
    books = []
    student_users = [u for u in users if u.role == 'student']
    
    # 为每个学院创建书籍
    for college, book_list in BOOK_CATEGORIES.items():
        for book_data in book_list:
            # 随机选择发布者
            owner = random.choice(student_users)
            
            # 随机设置成色和库存
            condition = random.randint(6, 10)
            stock = random.randint(1, 5)
            
            # 随机浏览量、销量、收藏数（用于展示热卖指数）
            view_cnt = random.randint(10, 500)
            sale_cnt = random.randint(0, 50)
            favorite_cnt = random.randint(0, 30)
            
            book = Book(
                isbn=book_data['isbn'],
                title=book_data['title'],
                author=book_data['author'],
                publisher='高等教育出版社',
                edition=f'第{random.randint(1, 3)}版',
                price=book_data['price'] * random.uniform(0.3, 0.8),  # 二手价格是原价的30%-80%
                condition_level=condition,
                stock=stock,
                cover_image=f'/images/book_{len(books)+1}.jpg',
                description=f'这是一本{book_data["title"]}的二手书籍，成色{condition}/10，适合{college}的学生使用。',
                tags=f'专业教材,{college},{book_data["title"].split(" ")[0]}',
                college=college,
                major=random.choice(MAJORS.get(college, ['通用'])),
                user_id=owner.id,
                status='approved',  # 直接设置为已审核通过
                view_cnt=view_cnt,
                sale_cnt=sale_cnt,
                favorite_cnt=favorite_cnt
            )
            books.append(book)
            db.session.add(book)
    
    db.session.commit()
    
    # 更新所有书籍的热卖指数
    for book in books:
        book.update_score()
    db.session.commit()
    
    print(f"✓ 创建了{len(books)}本书籍")
    return books


def create_orders(users, books):
    """创建测试订单"""
    print("创建订单数据...")
    
    orders = []
    student_users = [u for u in users if u.role == 'student']
    
    # 创建各种状态的订单
    statuses = ['pending_payment', 'paid', 'shipped', 'completed', 'cancelled']
    status_counts = [5, 8, 6, 15, 2]  # 不同状态的订单数量
    
    for status, count in zip(statuses, status_counts):
        for i in range(count):
            # 随机选择买家和书籍
            buyer = random.choice(student_users)
            book = random.choice(books)
            
            # 确保不是购买自己的书籍
            while book.user_id == buyer.id:
                book = random.choice(books)
            
            # 确保库存足够
            if book.stock <= 0:
                book.stock = 1
            
            quantity = random.randint(1, 2)
            total_price = float(book.price) * quantity
            
            # 创建订单
            order = Order(
                order_no=Order.generate_order_no(),
                buyer_id=buyer.id,
                seller_id=book.user_id,
                book_id=book.id,
                quantity=quantity,
                total_price=total_price,
                status=status,
                shipping_address=f'{buyer.college}学生宿舍{random.randint(1, 10)}号{random.randint(100, 999)}室',
                payment_method='online',
                payment_time=datetime.utcnow() - timedelta(days=random.randint(1, 30)) if status != 'pending_payment' else None,
                ship_time=datetime.utcnow() - timedelta(days=random.randint(1, 20)) if status in ['shipped', 'completed'] else None,
                complete_time=datetime.utcnow() - timedelta(days=random.randint(1, 10)) if status == 'completed' else None,
                rating=random.randint(4, 5) if status == 'completed' else None,
                review='书籍质量很好，卖家很负责，推荐！' if status == 'completed' and random.random() > 0.3 else None
            )
            
            # 更新书籍销量和库存
            if status in ['paid', 'shipped', 'completed']:
                book.sale_cnt += quantity
                book.stock -= quantity
                if book.stock < 0:
                    book.stock = 0
                book.update_score()
            
            orders.append(order)
            db.session.add(order)
    
    db.session.commit()
    print(f"✓ 创建了{len(orders)}个订单（包含各种状态）")
    return orders


def create_messages(users, orders):
    """创建测试消息"""
    print("创建消息数据...")
    
    messages = []
    completed_orders = [o for o in orders if o.status == 'completed']
    
    # 为每个已完成的订单创建一些聊天消息
    for order in completed_orders[:10]:  # 为前10个已完成订单创建消息
        buyer = order.buyer
        seller = order.seller
        
        # 创建几条消息
        msg_contents = [
            '你好，我想了解一下这本书的详细信息',
            '这本书的成色怎么样？',
            '可以包邮吗？',
            '好的，我下单了',
            '已付款，请尽快发货',
            '已收到，谢谢！'
        ]
        
        for i, content in enumerate(msg_contents[:3]):  # 每个订单3条消息
            message = Message(
                sender_id=buyer.id if i % 2 == 0 else seller.id,
                receiver_id=seller.id if i % 2 == 0 else buyer.id,
                order_id=order.id,
                content=content,
                is_read=i < 2,  # 前两条已读
                created_at=datetime.utcnow() - timedelta(days=random.randint(1, 15), hours=random.randint(0, 23))
            )
            messages.append(message)
            db.session.add(message)
    
    # 创建一些普通聊天消息
    for i in range(10):
        user1, user2 = random.sample(users, 2)
        message = Message(
            sender_id=user1.id,
            receiver_id=user2.id,
            content=f'你好，我想咨询一下关于书籍的问题',
            is_read=random.choice([True, False]),
            created_at=datetime.utcnow() - timedelta(hours=random.randint(1, 48))
        )
        messages.append(message)
        db.session.add(message)
    
    db.session.commit()
    print(f"✓ 创建了{len(messages)}条消息")
    return messages


def create_favorites(users, books):
    """创建收藏数据"""
    print("创建收藏数据...")
    
    favorites = []
    student_users = [u for u in users if u.role == 'student']
    
    # 每个用户随机收藏3-8本书
    for user in student_users:
        favorite_books = random.sample(books, random.randint(3, 8))
        for book in favorite_books:
            favorite = Favorite(
                user_id=user.id,
                book_id=book.id,
                created_at=datetime.utcnow() - timedelta(days=random.randint(1, 30))
            )
            favorites.append(favorite)
            db.session.add(favorite)
            
            # 更新书籍收藏数
            book.favorite_cnt += 1
            book.update_score()
    
    db.session.commit()
    print(f"✓ 创建了{len(favorites)}个收藏记录")
    return favorites


def init_config():
    """初始化系统配置"""
    print("初始化系统配置...")
    
    # 确保配置存在
    Config.set_value('hot_score_alpha', '0.3', '热卖指数权重：浏览量')
    Config.set_value('hot_score_beta', '0.5', '热卖指数权重：销量')
    Config.set_value('hot_score_gamma', '0.2', '热卖指数权重：收藏数')
    
    print("✓ 系统配置初始化完成")


def main():
    """主函数"""
    print("=" * 50)
    print("开始生成测试数据...")
    print("=" * 50)
    
    with app.app_context():
        # 检查数据库连接
        try:
            db.session.execute(text('SELECT 1'))
            print("✓ 数据库连接成功")
        except Exception as e:
            print(f"✗ 数据库连接失败: {e}")
            print("请确保数据库服务已启动，并且配置正确")
            return
        
        # 初始化配置
        init_config()
        
        # 创建数据
        try:
            users = create_users()
            books = create_books(users)
            orders = create_orders(users, books)
            messages = create_messages(users, orders)
            favorites = create_favorites(users, books)
            
            print("=" * 50)
            print("数据生成完成！")
            print("=" * 50)
            print("\n📊 数据统计：")
            print(f"  - 用户: {len(users)}个（1管理员 + {len(users)-1}学生）")
            print(f"  - 书籍: {len(books)}本")
            print(f"  - 订单: {len(orders)}个")
            print(f"  - 消息: {len(messages)}条")
            print(f"  - 收藏: {len(favorites)}条")
            print("\n🔑 测试账号信息：")
            print("管理员账号：")
            print("  用户名: admin")
            print("  密码: admin123")
            print("\n学生账号（可使用任意一个）：")
            for i in range(1, 6):
                print(f"  用户名: student{i:02d}")
                print(f"  密码: 123456")
            print("\n✅ 所有功能已准备就绪，可以开始展示！")
            print("\n💡 提示：")
            print("  - 访问前端页面查看效果")
            print("  - 使用管理员账号查看后台管理")
            print("  - 访问 /analytics 查看数据可视化")
            
        except Exception as e:
            print(f"\n✗ 数据生成过程中出错: {e}")
            print("请检查数据库表结构是否正确创建")
            import traceback
            traceback.print_exc()


if __name__ == '__main__':
    main()

