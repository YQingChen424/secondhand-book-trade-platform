"""
认证相关路由
"""
from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from app import db
from app.models import User
from app.utils.validators import validate_email, validate_password

bp = Blueprint('auth', __name__)


@bp.route('/register', methods=['POST'])
def register():
    """
    用户注册
    ---
    tags:
      - 认证
    parameters:
      - in: body
        name: body
        schema:
          type: object
          required:
            - username
            - email
            - password
          properties:
            username:
              type: string
            email:
              type: string
            password:
              type: string
            college:
              type: string
            major:
              type: string
            phone:
              type: string
    responses:
      200:
        description: 注册成功
      400:
        description: 参数错误
    """
    data = request.get_json()
    
    # 验证必填字段
    if not data.get('username') or not data.get('email') or not data.get('password'):
        return jsonify({'code': 400, 'msg': '用户名、邮箱和密码不能为空', 'data': None}), 400
    
    # 验证邮箱格式
    if not validate_email(data['email']):
        return jsonify({'code': 400, 'msg': '邮箱格式不正确', 'data': None}), 400
    
    # 验证密码强度
    if not validate_password(data['password']):
        return jsonify({'code': 400, 'msg': '密码至少6位', 'data': None}), 400
    
    # 检查用户名是否已存在
    if User.query.filter_by(username=data['username']).first():
        return jsonify({'code': 400, 'msg': '用户名已存在', 'data': None}), 400
    
    # 检查邮箱是否已存在
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'code': 400, 'msg': '邮箱已被注册', 'data': None}), 400
    
    # 创建用户
    user = User(
        username=data['username'],
        email=data['email'],
        college=data.get('college'),
        major=data.get('major'),
        phone=data.get('phone')
    )
    user.set_password(data['password'])
    
    try:
        db.session.add(user)
        db.session.commit()
        return jsonify({
            'code': 200,
            'msg': '注册成功',
            'data': user.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'code': 500, 'msg': f'注册失败: {str(e)}', 'data': None}), 500


@bp.route('/login', methods=['POST'])
def login():
    """
    用户登录
    ---
    tags:
      - 认证
    parameters:
      - in: body
        name: body
        schema:
          type: object
          required:
            - username
            - password
          properties:
            username:
              type: string
            password:
              type: string
    responses:
      200:
        description: 登录成功，返回JWT token
      401:
        description: 用户名或密码错误
    """
    data = request.get_json()
    
    if not data.get('username') or not data.get('password'):
        return jsonify({'code': 400, 'msg': '用户名和密码不能为空', 'data': None}), 400
    
    # 查找用户（支持用户名或邮箱登录）
    user = User.query.filter(
        (User.username == data['username']) | (User.email == data['username'])
    ).first()
    
    if not user or not user.check_password(data['password']):
        return jsonify({'code': 401, 'msg': '用户名或密码错误', 'data': None}), 401
    
    # 生成JWT token
    access_token = create_access_token(identity=user.id)
    
    return jsonify({
        'code': 200,
        'msg': '登录成功',
        'data': {
            'token': access_token,
            'user': user.to_dict()
        }
    }), 200


@bp.route('/profile', methods=['GET'])
@jwt_required()
def get_profile():
    """
    获取当前用户信息
    ---
    tags:
      - 认证
    security:
      - Bearer: []
    responses:
      200:
        description: 用户信息
    """
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    
    if not user:
        return jsonify({'code': 404, 'msg': '用户不存在', 'data': None}), 404
    
    return jsonify({
        'code': 200,
        'msg': '获取成功',
        'data': user.to_dict()
    }), 200


@bp.route('/profile', methods=['PUT'])
@jwt_required()
def update_profile():
    """
    更新用户信息
    ---
    tags:
      - 认证
    security:
      - Bearer: []
    """
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    
    if not user:
        return jsonify({'code': 404, 'msg': '用户不存在', 'data': None}), 404
    
    data = request.get_json()
    
    # 更新允许的字段
    if 'college' in data:
        user.college = data['college']
    if 'major' in data:
        user.major = data['major']
    if 'phone' in data:
        user.phone = data['phone']
    if 'avatar' in data:
        user.avatar = data['avatar']
    
    try:
        db.session.commit()
        return jsonify({
            'code': 200,
            'msg': '更新成功',
            'data': user.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'code': 500, 'msg': f'更新失败: {str(e)}', 'data': None}), 500

