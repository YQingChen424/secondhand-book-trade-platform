"""
聊天消息相关路由
"""
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import Message, Order

bp = Blueprint('messages', __name__)


@bp.route('', methods=['POST'])
@jwt_required()
def send_message():
    """
    发送消息
    ---
    tags:
      - 消息
    security:
      - Bearer: []
    """
    user_id = get_jwt_identity()
    data = request.get_json()
    
    if not data.get('receiver_id') or not data.get('content'):
        return jsonify({'code': 400, 'msg': '接收者ID和消息内容不能为空', 'data': None}), 400
    
    # 如果有关联订单，验证订单是否存在且用户有权限
    order_id = data.get('order_id')
    if order_id:
        order = Order.query.get(order_id)
        if not order:
            return jsonify({'code': 404, 'msg': '订单不存在', 'data': None}), 404
        if order.buyer_id != user_id and order.seller_id != user_id:
            return jsonify({'code': 403, 'msg': '无权限发送此订单的消息', 'data': None}), 403
    
    message = Message(
        sender_id=user_id,
        receiver_id=data['receiver_id'],
        order_id=order_id,
        content=data['content']
    )
    
    try:
        db.session.add(message)
        db.session.commit()
        return jsonify({
            'code': 200,
            'msg': '发送成功',
            'data': message.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'code': 500, 'msg': f'发送失败: {str(e)}', 'data': None}), 500


@bp.route('', methods=['GET'])
@jwt_required()
def get_messages():
    """
    获取消息列表
    ---
    tags:
      - 消息
    security:
      - Bearer: []
    parameters:
      - in: query
        name: user_id
        type: integer
        description: 对话对象ID（获取与某用户的聊天记录）
      - in: query
        name: order_id
        type: integer
        description: 订单ID（获取某订单的聊天记录）
    """
    user_id = get_jwt_identity()
    target_user_id = request.args.get('user_id', type=int)
    order_id = request.args.get('order_id', type=int)
    
    # 构建查询：获取用户发送或接收的消息
    query = Message.query.filter(
        (Message.sender_id == user_id) | (Message.receiver_id == user_id)
    )
    
    if target_user_id:
        query = query.filter(
            ((Message.sender_id == user_id) & (Message.receiver_id == target_user_id)) |
            ((Message.sender_id == target_user_id) & (Message.receiver_id == user_id))
        )
    
    if order_id:
        query = query.filter(Message.order_id == order_id)
    
    messages = query.order_by(Message.created_at.asc()).all()
    
    return jsonify({
        'code': 200,
        'msg': '获取成功',
        'data': [msg.to_dict() for msg in messages]
    }), 200


@bp.route('/<int:message_id>/read', methods=['PUT'])
@jwt_required()
def mark_as_read(message_id):
    """
    标记消息为已读
    ---
    tags:
      - 消息
    security:
      - Bearer: []
    """
    user_id = get_jwt_identity()
    message = Message.query.get_or_404(message_id)
    
    # 只有接收者可以标记为已读
    if message.receiver_id != user_id:
        return jsonify({'code': 403, 'msg': '无权限', 'data': None}), 403
    
    message.is_read = True
    
    try:
        db.session.commit()
        return jsonify({
            'code': 200,
            'msg': '标记成功',
            'data': message.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'code': 500, 'msg': f'标记失败: {str(e)}', 'data': None}), 500


@bp.route('/unread-count', methods=['GET'])
@jwt_required()
def get_unread_count():
    """
    获取未读消息数
    ---
    tags:
      - 消息
    security:
      - Bearer: []
    """
    user_id = get_jwt_identity()
    count = Message.query.filter_by(receiver_id=user_id, is_read=False).count()
    
    return jsonify({
        'code': 200,
        'msg': '获取成功',
        'data': {'count': count}
    }), 200

