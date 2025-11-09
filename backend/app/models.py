"""
数据模型
"""
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from app import db
import uuid


class User(db.Model):
    """用户模型"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False, index=True)
    email = db.Column(db.String(100), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.Enum('student', 'admin'), default='student', index=True)
    college = db.Column(db.String(100))
    major = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    avatar = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # 关系
    books = db.relationship('Book', backref='owner', lazy='dynamic', foreign_keys='Book.user_id')
    orders_bought = db.relationship('Order', backref='buyer', lazy='dynamic', foreign_keys='Order.buyer_id')
    orders_sold = db.relationship('Order', backref='seller', lazy='dynamic', foreign_keys='Order.seller_id')
    
    def set_password(self, password):
        """设置密码"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """验证密码"""
        return check_password_hash(self.password_hash, password)
    
    def to_dict(self, include_sensitive=False):
        """转换为字典"""
        data = {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'role': self.role,
            'college': self.college,
            'major': self.major,
            'phone': self.phone,
            'avatar': self.avatar,
            'created_at': self.created_at.isoformat() if self.created_at else None,
        }
        return data


class Book(db.Model):
    """书籍模型"""
    __tablename__ = 'books'
    
    id = db.Column(db.Integer, primary_key=True)
    isbn = db.Column(db.String(20), nullable=False, index=True)
    title = db.Column(db.String(200), nullable=False, index=True)
    author = db.Column(db.String(100), nullable=False, index=True)
    publisher = db.Column(db.String(100))
    edition = db.Column(db.String(20))
    price = db.Column(db.Numeric(10, 2), nullable=False)
    condition_level = db.Column(db.Integer, default=5)
    stock = db.Column(db.Integer, default=1)
    cover_image = db.Column(db.String(255))
    description = db.Column(db.Text)
    tags = db.Column(db.String(200))
    college = db.Column(db.String(100))
    major = db.Column(db.String(100))
    user_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False, index=True)
    status = db.Column(db.Enum('pending', 'approved', 'rejected', 'sold_out', 'offline'), 
                       default='pending', index=True)
    view_cnt = db.Column(db.Integer, default=0)
    sale_cnt = db.Column(db.Integer, default=0)
    favorite_cnt = db.Column(db.Integer, default=0)
    score = db.Column(db.Numeric(10, 2), default=0, index=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # 关系
    orders = db.relationship('Order', backref='book', lazy='dynamic')
    favorites = db.relationship('Favorite', backref='book', lazy='dynamic', cascade='all, delete-orphan')
    
    def update_score(self):
        """更新热卖指数"""
        from app.models import Config
        alpha = float(Config.get_value('hot_score_alpha', 0.3))
        beta = float(Config.get_value('hot_score_beta', 0.5))
        gamma = float(Config.get_value('hot_score_gamma', 0.2))
        self.score = alpha * self.view_cnt + beta * self.sale_cnt + gamma * self.favorite_cnt
    
    def to_dict(self):
        """转换为字典"""
        return {
            'id': self.id,
            'isbn': self.isbn,
            'title': self.title,
            'author': self.author,
            'publisher': self.publisher,
            'edition': self.edition,
            'price': float(self.price),
            'condition_level': self.condition_level,
            'stock': self.stock,
            'cover_image': self.cover_image,
            'description': self.description,
            'tags': self.tags.split(',') if self.tags else [],
            'college': self.college,
            'major': self.major,
            'user_id': self.user_id,
            'owner': self.owner.username if self.owner else None,
            'status': self.status,
            'view_cnt': self.view_cnt,
            'sale_cnt': self.sale_cnt,
            'favorite_cnt': self.favorite_cnt,
            'score': float(self.score),
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
        }


class Order(db.Model):
    """订单模型"""
    __tablename__ = 'orders'
    
    id = db.Column(db.Integer, primary_key=True)
    order_no = db.Column(db.String(50), unique=True, nullable=False, index=True)
    buyer_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False, index=True)
    seller_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False, index=True)
    book_id = db.Column(db.Integer, db.ForeignKey('books.id', ondelete='CASCADE'), nullable=False)
    quantity = db.Column(db.Integer, default=1)
    total_price = db.Column(db.Numeric(10, 2), nullable=False)
    status = db.Column(db.Enum('pending_payment', 'paid', 'shipped', 'completed', 'cancelled', 'refunded'),
                       default='pending_payment', index=True)
    shipping_address = db.Column(db.Text)
    payment_method = db.Column(db.String(50))
    payment_time = db.Column(db.DateTime)
    ship_time = db.Column(db.DateTime)
    complete_time = db.Column(db.DateTime)
    rating = db.Column(db.Integer)
    review = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # 关系
    messages = db.relationship('Message', backref='order', lazy='dynamic')
    
    @staticmethod
    def generate_order_no():
        """生成订单号"""
        return f'ORD{datetime.now().strftime("%Y%m%d%H%M%S")}{uuid.uuid4().hex[:8].upper()}'
    
    def to_dict(self):
        """转换为字典"""
        return {
            'id': self.id,
            'order_no': self.order_no,
            'buyer_id': self.buyer_id,
            'buyer': self.buyer.username if self.buyer else None,
            'seller_id': self.seller_id,
            'seller': self.seller.username if self.seller else None,
            'book_id': self.book_id,
            'book': self.book.to_dict() if self.book else None,
            'quantity': self.quantity,
            'total_price': float(self.total_price),
            'status': self.status,
            'shipping_address': self.shipping_address,
            'payment_method': self.payment_method,
            'payment_time': self.payment_time.isoformat() if self.payment_time else None,
            'ship_time': self.ship_time.isoformat() if self.ship_time else None,
            'complete_time': self.complete_time.isoformat() if self.complete_time else None,
            'rating': self.rating,
            'review': self.review,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
        }


class Message(db.Model):
    """聊天消息模型"""
    __tablename__ = 'messages'
    
    id = db.Column(db.Integer, primary_key=True)
    sender_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False, index=True)
    receiver_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False, index=True)
    order_id = db.Column(db.Integer, db.ForeignKey('orders.id', ondelete='SET NULL'), index=True)
    content = db.Column(db.Text, nullable=False)
    is_read = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    
    # 关系
    sender = db.relationship('User', foreign_keys=[sender_id], backref='sent_messages')
    receiver = db.relationship('User', foreign_keys=[receiver_id], backref='received_messages')
    
    def to_dict(self):
        """转换为字典"""
        return {
            'id': self.id,
            'sender_id': self.sender_id,
            'sender': self.sender.username if self.sender else None,
            'receiver_id': self.receiver_id,
            'receiver': self.receiver.username if self.receiver else None,
            'order_id': self.order_id,
            'content': self.content,
            'is_read': self.is_read,
            'created_at': self.created_at.isoformat() if self.created_at else None,
        }


class Favorite(db.Model):
    """收藏模型"""
    __tablename__ = 'favorites'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False, index=True)
    book_id = db.Column(db.Integer, db.ForeignKey('books.id', ondelete='CASCADE'), nullable=False, index=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    __table_args__ = (db.UniqueConstraint('user_id', 'book_id', name='uk_user_book'),)
    
    def to_dict(self):
        """转换为字典"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'book_id': self.book_id,
            'book': self.book.to_dict() if self.book else None,
            'created_at': self.created_at.isoformat() if self.created_at else None,
        }


class Config(db.Model):
    """系统配置模型"""
    __tablename__ = 'config'
    
    id = db.Column(db.Integer, primary_key=True)
    config_key = db.Column(db.String(50), unique=True, nullable=False)
    config_value = db.Column(db.String(255), nullable=False)
    description = db.Column(db.String(255))
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    @staticmethod
    def get_value(key, default=None):
        """获取配置值"""
        config = Config.query.filter_by(config_key=key).first()
        return config.config_value if config else default
    
    @staticmethod
    def set_value(key, value, description=None):
        """设置配置值"""
        config = Config.query.filter_by(config_key=key).first()
        if config:
            config.config_value = value
            if description:
                config.description = description
        else:
            config = Config(config_key=key, config_value=value, description=description)
            db.session.add(config)
        db.session.commit()
        return config

