"""
后台管理相关路由
"""
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from sqlalchemy import func
from app import db
from app.models import User, Book, Order, Config
from app.utils.decorators import admin_required
from app.utils.export import export_to_csv, export_to_excel

bp = Blueprint('admin', __name__)


@bp.route('/users', methods=['GET'])
@jwt_required()
@admin_required
def get_users():
    """
    获取用户列表
    ---
    tags:
      - 管理
    security:
      - Bearer: []
    """
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    keyword = request.args.get('keyword', '')
    
    query = User.query
    
    if keyword:
        query = query.filter(
            (User.username.like(f'%{keyword}%')) |
            (User.email.like(f'%{keyword}%'))
        )
    
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    
    return jsonify({
        'code': 200,
        'msg': '获取成功',
        'data': {
            'items': [user.to_dict() for user in pagination.items],
            'total': pagination.total,
            'page': page,
            'per_page': per_page
        }
    }), 200


@bp.route('/books/pending', methods=['GET'])
@jwt_required()
@admin_required
def get_pending_books():
    """
    获取待审核书籍
    ---
    tags:
      - 管理
    security:
      - Bearer: []
    """
    books = Book.query.filter_by(status='pending')\
        .order_by(Book.created_at.desc())\
        .all()
    
    return jsonify({
        'code': 200,
        'msg': '获取成功',
        'data': [book.to_dict() for book in books]
    }), 200


@bp.route('/books/<int:book_id>/approve', methods=['POST'])
@jwt_required()
@admin_required
def approve_book(book_id):
    """
    审核通过书籍
    ---
    tags:
      - 管理
    security:
      - Bearer: []
    """
    book = Book.query.get_or_404(book_id)
    data = request.get_json()
    action = data.get('action', 'approve')  # approve 或 reject
    
    if action == 'approve':
        book.status = 'approved'
        msg = '审核通过'
    else:
        book.status = 'rejected'
        msg = '审核拒绝'
    
    try:
        db.session.commit()
        return jsonify({
            'code': 200,
            'msg': msg,
            'data': book.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'code': 500, 'msg': f'操作失败: {str(e)}', 'data': None}), 500


@bp.route('/orders', methods=['GET'])
@jwt_required()
@admin_required
def get_all_orders():
    """
    获取所有订单
    ---
    tags:
      - 管理
    security:
      - Bearer: []
    """
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    status = request.args.get('status')
    
    query = Order.query
    
    if status:
        query = query.filter_by(status=status)
    
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    
    return jsonify({
        'code': 200,
        'msg': '获取成功',
        'data': {
            'items': [order.to_dict() for order in pagination.items],
            'total': pagination.total,
            'page': page,
            'per_page': per_page
        }
    }), 200


@bp.route('/config', methods=['GET'])
@jwt_required()
@admin_required
def get_config():
    """
    获取系统配置
    ---
    tags:
      - 管理
    security:
      - Bearer: []
    """
    configs = Config.query.all()
    data = {cfg.config_key: {
        'value': cfg.config_value,
        'description': cfg.description
    } for cfg in configs}
    
    return jsonify({
        'code': 200,
        'msg': '获取成功',
        'data': data
    }), 200


@bp.route('/config', methods=['PUT'])
@jwt_required()
@admin_required
def update_config():
    """
    更新系统配置
    ---
    tags:
      - 管理
    security:
      - Bearer: []
    """
    data = request.get_json()
    
    for key, value in data.items():
        if isinstance(value, dict):
            Config.set_value(key, value.get('value'), value.get('description'))
        else:
            Config.set_value(key, str(value))
    
    # 更新所有书籍的热卖指数
    books = Book.query.all()
    for book in books:
        book.update_score()
    
    db.session.commit()
    
    return jsonify({
        'code': 200,
        'msg': '配置更新成功',
        'data': None
    }), 200


@bp.route('/export/books', methods=['GET'])
@jwt_required()
@admin_required
def export_books():
    """
    导出书籍数据
    ---
    tags:
      - 管理
    security:
      - Bearer: []
    parameters:
      - in: query
        name: format
        type: string
        enum: [csv, excel]
        default: excel
    """
    format_type = request.args.get('format', 'excel')
    books = Book.query.all()
    
    data = [book.to_dict() for book in books]
    
    if format_type == 'csv':
        return export_to_csv(data, 'books')
    else:
        return export_to_excel(data, 'books')


@bp.route('/export/orders', methods=['GET'])
@jwt_required()
@admin_required
def export_orders():
    """
    导出订单数据
    ---
    tags:
      - 管理
    security:
      - Bearer: []
    """
    format_type = request.args.get('format', 'excel')
    orders = Order.query.all()
    
    data = [order.to_dict() for order in orders]
    
    if format_type == 'csv':
        return export_to_csv(data, 'orders')
    else:
        return export_to_excel(data, 'orders')

