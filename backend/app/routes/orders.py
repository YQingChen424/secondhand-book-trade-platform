"""
订单相关路由
"""
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime
from app import db
from app.models import Order, Book, User

bp = Blueprint('orders', __name__)


@bp.route('', methods=['POST'])
@jwt_required()
def create_order():
    """
    创建订单
    ---
    tags:
      - 订单
    security:
      - Bearer: []
    """
    user_id = get_jwt_identity()
    data = request.get_json()
    
    # 验证必填字段
    if not data.get('book_id') or not data.get('quantity'):
        return jsonify({'code': 400, 'msg': '书籍ID和数量不能为空', 'data': None}), 400
    
    book = Book.query.get_or_404(data['book_id'])
    
    # 检查库存
    if book.stock < data['quantity']:
        return jsonify({'code': 400, 'msg': '库存不足', 'data': None}), 400
    
    # 不能购买自己的书籍
    if book.user_id == user_id:
        return jsonify({'code': 400, 'msg': '不能购买自己发布的书籍', 'data': None}), 400
    
    # 检查书籍状态
    if book.status != 'approved':
        return jsonify({'code': 400, 'msg': '书籍不可购买', 'data': None}), 400
    
    # 创建订单
    total_price = float(book.price) * data['quantity']
    order = Order(
        order_no=Order.generate_order_no(),
        buyer_id=user_id,
        seller_id=book.user_id,
        book_id=book.id,
        quantity=data['quantity'],
        total_price=total_price,
        shipping_address=data.get('shipping_address'),
        payment_method=data.get('payment_method', 'online')
    )
    
    # 减少库存
    book.stock -= data['quantity']
    if book.stock == 0:
        book.status = 'sold_out'
    
    try:
        db.session.add(order)
        db.session.commit()
        return jsonify({
            'code': 200,
            'msg': '订单创建成功',
            'data': order.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'code': 500, 'msg': f'创建订单失败: {str(e)}', 'data': None}), 500


@bp.route('', methods=['GET'])
@jwt_required()
def get_orders():
    """
    获取订单列表
    ---
    tags:
      - 订单
    security:
      - Bearer: []
    parameters:
      - in: query
        name: role
        type: string
        enum: [buyer, seller]
        default: buyer
      - in: query
        name: status
        type: string
    """
    user_id = get_jwt_identity()
    role = request.args.get('role', 'buyer')
    status = request.args.get('status')
    
    if role == 'buyer':
        query = Order.query.filter_by(buyer_id=user_id)
    else:
        query = Order.query.filter_by(seller_id=user_id)
    
    if status:
        query = query.filter_by(status=status)
    
    orders = query.order_by(Order.created_at.desc()).all()
    
    return jsonify({
        'code': 200,
        'msg': '获取成功',
        'data': [order.to_dict() for order in orders]
    }), 200


@bp.route('/<int:order_id>', methods=['GET'])
@jwt_required()
def get_order(order_id):
    """
    获取订单详情
    ---
    tags:
      - 订单
    security:
      - Bearer: []
    """
    user_id = get_jwt_identity()
    order = Order.query.get_or_404(order_id)
    
    # 检查权限（买家或卖家可以查看）
    if order.buyer_id != user_id and order.seller_id != user_id:
        return jsonify({'code': 403, 'msg': '无权限查看此订单', 'data': None}), 403
    
    return jsonify({
        'code': 200,
        'msg': '获取成功',
        'data': order.to_dict()
    }), 200


@bp.route('/<int:order_id>/status', methods=['PATCH'])
@jwt_required()
def update_order_status(order_id):
    """
    更新订单状态
    ---
    tags:
      - 订单
    security:
      - Bearer: []
    """
    user_id = get_jwt_identity()
    order = Order.query.get_or_404(order_id)
    data = request.get_json()
    
    new_status = data.get('status')
    if not new_status:
        return jsonify({'code': 400, 'msg': '状态不能为空', 'data': None}), 400
    
    # 状态流转验证
    valid_transitions = {
        'pending_payment': ['paid', 'cancelled'],
        'paid': ['shipped', 'refunded'],
        'shipped': ['completed'],
        'completed': [],
        'cancelled': [],
        'refunded': []
    }
    
    if new_status not in valid_transitions.get(order.status, []):
        return jsonify({'code': 400, 'msg': '无效的状态流转', 'data': None}), 400
    
    # 权限检查
    if new_status == 'paid':
        # 只有买家可以支付
        if order.buyer_id != user_id:
            return jsonify({'code': 403, 'msg': '无权限', 'data': None}), 403
        order.payment_time = datetime.utcnow()
    elif new_status == 'shipped':
        # 只有卖家可以发货
        if order.seller_id != user_id:
            return jsonify({'code': 403, 'msg': '无权限', 'data': None}), 403
        order.ship_time = datetime.utcnow()
    elif new_status == 'completed':
        # 买家确认收货
        if order.buyer_id != user_id:
            return jsonify({'code': 403, 'msg': '无权限', 'data': None}), 403
        order.complete_time = datetime.utcnow()
        # 更新书籍销量
        order.book.sale_cnt += order.quantity
        order.book.update_score()
    
    order.status = new_status
    
    # 如果是退款，恢复库存
    if new_status == 'refunded' or new_status == 'cancelled':
        order.book.stock += order.quantity
        if order.book.status == 'sold_out':
            order.book.status = 'approved'
    
    try:
        db.session.commit()
        return jsonify({
            'code': 200,
            'msg': '状态更新成功',
            'data': order.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'code': 500, 'msg': f'更新失败: {str(e)}', 'data': None}), 500


@bp.route('/<int:order_id>/review', methods=['POST'])
@jwt_required()
def review_order(order_id):
    """
    评价订单
    ---
    tags:
      - 订单
    security:
      - Bearer: []
    """
    user_id = get_jwt_identity()
    order = Order.query.get_or_404(order_id)
    
    # 只有买家可以评价，且订单必须已完成
    if order.buyer_id != user_id:
        return jsonify({'code': 403, 'msg': '无权限评价', 'data': None}), 403
    
    if order.status != 'completed':
        return jsonify({'code': 400, 'msg': '订单未完成，无法评价', 'data': None}), 400
    
    data = request.get_json()
    rating = data.get('rating')
    review = data.get('review', '')
    
    if not rating or not (1 <= rating <= 5):
        return jsonify({'code': 400, 'msg': '评分必须在1-5之间', 'data': None}), 400
    
    order.rating = rating
    order.review = review
    
    try:
        db.session.commit()
        return jsonify({
            'code': 200,
            'msg': '评价成功',
            'data': order.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'code': 500, 'msg': f'评价失败: {str(e)}', 'data': None}), 500

