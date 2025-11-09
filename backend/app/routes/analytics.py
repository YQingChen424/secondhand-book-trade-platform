"""
数据分析相关路由
"""
from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required
from sqlalchemy import func, extract
from datetime import datetime, timedelta
from app import db
from app.models import Book, Order, User, Message

bp = Blueprint('analytics', __name__)


@bp.route('/hotbooks', methods=['GET'])
def get_hotbooks_analytics():
    """
    热卖排行榜数据（用于柱状图）
    ---
    tags:
      - 数据分析
    """
    books = Book.query.filter(Book.status == 'approved')\
        .order_by(Book.score.desc())\
        .limit(10)\
        .all()
    
    # ECharts格式
    data = {
        'xAxis': [book.title for book in books],
        'series': [float(book.score) for book in books]
    }
    
    return jsonify({
        'code': 200,
        'msg': '获取成功',
        'data': data
    }), 200


@bp.route('/funnel', methods=['GET'])
def get_funnel_analytics():
    """
    浏览-转化漏斗数据
    ---
    tags:
      - 数据分析
    """
    # 浏览量
    total_views = db.session.query(func.sum(Book.view_cnt)).scalar() or 0
    
    # 收藏数
    total_favorites = db.session.query(func.sum(Book.favorite_cnt)).scalar() or 0
    
    # 下单数
    total_orders = Order.query.count()
    
    # 完成订单数
    completed_orders = Order.query.filter_by(status='completed').count()
    
    data = {
        'xAxis': ['浏览', '收藏', '下单', '完成'],
        'series': [
            int(total_views),
            int(total_favorites),
            total_orders,
            completed_orders
        ]
    }
    
    return jsonify({
        'code': 200,
        'msg': '获取成功',
        'data': data
    }), 200


@bp.route('/heatmap', methods=['GET'])
def get_heatmap_analytics():
    """
    时间热力图数据（最近30天每天的订单数）
    ---
    tags:
      - 数据分析
    """
    end_date = datetime.utcnow()
    start_date = end_date - timedelta(days=30)
    
    # 按天统计订单数
    orders = db.session.query(
        func.date(Order.created_at).label('date'),
        func.count(Order.id).label('count')
    ).filter(
        Order.created_at >= start_date,
        Order.created_at <= end_date
    ).group_by(func.date(Order.created_at)).all()
    
    # 转换为ECharts热力图格式
    data = []
    for order in orders:
        date_str = order.date.strftime('%Y-%m-%d')
        data.append([date_str, order.count])
    
    return jsonify({
        'code': 200,
        'msg': '获取成功',
        'data': data
    }), 200


@bp.route('/distribution', methods=['GET'])
def get_distribution_analytics():
    """
    学院/专业分布数据（饼图）
    ---
    tags:
      - 数据分析
    parameters:
      - in: query
        name: type
        type: string
        enum: [college, major]
        default: college
    """
    type_param = request.args.get('type', 'college')
    
    if type_param == 'college':
        # 学院分布
        result = db.session.query(
            Book.college,
            func.count(Book.id).label('count')
        ).filter(
            Book.college.isnot(None),
            Book.status == 'approved'
        ).group_by(Book.college).all()
    else:
        # 专业分布
        result = db.session.query(
            Book.major,
            func.count(Book.id).label('count')
        ).filter(
            Book.major.isnot(None),
            Book.status == 'approved'
        ).group_by(Book.major).all()
    
    # ECharts饼图格式
    data = [{'name': item[0] or '未知', 'value': item[1]} for item in result]
    
    return jsonify({
        'code': 200,
        'msg': '获取成功',
        'data': data
    }), 200


@bp.route('/inventory-alert', methods=['GET'])
@jwt_required()
def get_inventory_alert():
    """
    库存预警数据
    ---
    tags:
      - 数据分析
    security:
      - Bearer: []
    """
    # 库存小于等于5的书籍
    books = Book.query.filter(
        Book.stock <= 5,
        Book.status == 'approved'
    ).order_by(Book.stock.asc()).all()
    
    data = [{
        'title': book.title,
        'stock': book.stock,
        'status': 'critical' if book.stock == 0 else 'warning'
    } for book in books]
    
    return jsonify({
        'code': 200,
        'msg': '获取成功',
        'data': data
    }), 200


@bp.route('/stats', methods=['GET'])
def get_stats():
    """
    总体统计数据
    ---
    tags:
      - 数据分析
    """
    total_books = Book.query.filter_by(status='approved').count()
    total_users = User.query.count()
    total_orders = Order.query.count()
    total_sales = db.session.query(func.sum(Order.total_price)).filter_by(status='completed').scalar() or 0
    
    data = {
        'total_books': total_books,
        'total_users': total_users,
        'total_orders': total_orders,
        'total_sales': float(total_sales)
    }
    
    return jsonify({
        'code': 200,
        'msg': '获取成功',
        'data': data
    }), 200

