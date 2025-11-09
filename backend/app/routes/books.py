"""
书籍相关路由
"""
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from sqlalchemy import or_, and_
from app import db
from app.models import Book, User, Favorite

bp = Blueprint('books', __name__)


@bp.route('', methods=['GET'])
def get_books():
    """
    获取书籍列表（支持分页、搜索、过滤）
    ---
    tags:
      - 书籍
    parameters:
      - in: query
        name: page
        type: integer
        default: 1
      - in: query
        name: per_page
        type: integer
        default: 20
      - in: query
        name: keyword
        type: string
      - in: query
        name: isbn
        type: string
      - in: query
        name: author
        type: string
      - in: query
        name: college
        type: string
      - in: query
        name: major
        type: string
      - in: query
        name: min_price
        type: number
      - in: query
        name: max_price
        type: number
      - in: query
        name: condition_level
        type: integer
      - in: query
        name: sort
        type: string
        enum: [score, price_asc, price_desc, created_at]
    """
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    keyword = request.args.get('keyword', '')
    isbn = request.args.get('isbn', '')
    author = request.args.get('author', '')
    college = request.args.get('college', '')
    major = request.args.get('major', '')
    min_price = request.args.get('min_price', type=float)
    max_price = request.args.get('max_price', type=float)
    condition_level = request.args.get('condition_level', type=int)
    sort = request.args.get('sort', 'score')
    
    # 构建查询
    query = Book.query.filter(Book.status == 'approved')
    
    # 搜索条件
    if keyword:
        query = query.filter(
            or_(
                Book.title.like(f'%{keyword}%'),
                Book.author.like(f'%{keyword}%'),
                Book.isbn.like(f'%{keyword}%'),
                Book.tags.like(f'%{keyword}%')
            )
        )
    
    if isbn:
        query = query.filter(Book.isbn == isbn)
    
    if author:
        query = query.filter(Book.author.like(f'%{author}%'))
    
    if college:
        query = query.filter(Book.college == college)
    
    if major:
        query = query.filter(Book.major == major)
    
    if min_price is not None:
        query = query.filter(Book.price >= min_price)
    
    if max_price is not None:
        query = query.filter(Book.price <= max_price)
    
    if condition_level:
        query = query.filter(Book.condition_level >= condition_level)
    
    # 排序
    if sort == 'score':
        query = query.order_by(Book.score.desc())
    elif sort == 'price_asc':
        query = query.order_by(Book.price.asc())
    elif sort == 'price_desc':
        query = query.order_by(Book.price.desc())
    elif sort == 'created_at':
        query = query.order_by(Book.created_at.desc())
    
    # 分页
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    
    return jsonify({
        'code': 200,
        'msg': '获取成功',
        'data': {
            'items': [book.to_dict() for book in pagination.items],
            'total': pagination.total,
            'page': page,
            'per_page': per_page,
            'pages': pagination.pages
        }
    }), 200


@bp.route('/<int:book_id>', methods=['GET'])
def get_book(book_id):
    """
    获取书籍详情
    ---
    tags:
      - 书籍
    parameters:
      - in: path
        name: book_id
        type: integer
        required: true
    """
    book = Book.query.get_or_404(book_id)
    
    # 增加浏览量
    book.view_cnt += 1
    book.update_score()
    db.session.commit()
    
    return jsonify({
        'code': 200,
        'msg': '获取成功',
        'data': book.to_dict()
    }), 200


@bp.route('', methods=['POST'])
@jwt_required()
def create_book():
    """
    发布书籍
    ---
    tags:
      - 书籍
    security:
      - Bearer: []
    """
    user_id = get_jwt_identity()
    data = request.get_json()
    
    # 验证必填字段
    required_fields = ['isbn', 'title', 'author', 'price']
    for field in required_fields:
        if not data.get(field):
            return jsonify({'code': 400, 'msg': f'{field}不能为空', 'data': None}), 400
    
    # 创建书籍
    book = Book(
        isbn=data['isbn'],
        title=data['title'],
        author=data['author'],
        publisher=data.get('publisher'),
        edition=data.get('edition'),
        price=data['price'],
        condition_level=data.get('condition_level', 5),
        stock=data.get('stock', 1),
        cover_image=data.get('cover_image'),
        description=data.get('description'),
        tags=','.join(data.get('tags', [])) if isinstance(data.get('tags'), list) else data.get('tags', ''),
        college=data.get('college'),
        major=data.get('major'),
        user_id=user_id,
        status='pending'  # 待审核
    )
    
    try:
        db.session.add(book)
        db.session.commit()
        return jsonify({
            'code': 200,
            'msg': '发布成功，等待审核',
            'data': book.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'code': 500, 'msg': f'发布失败: {str(e)}', 'data': None}), 500


@bp.route('/<int:book_id>', methods=['PUT'])
@jwt_required()
def update_book(book_id):
    """
    编辑书籍
    ---
    tags:
      - 书籍
    security:
      - Bearer: []
    """
    user_id = get_jwt_identity()
    book = Book.query.get_or_404(book_id)
    
    # 检查权限（只能编辑自己的书籍）
    if book.user_id != user_id:
        return jsonify({'code': 403, 'msg': '无权限编辑此书籍', 'data': None}), 403
    
    data = request.get_json()
    
    # 更新字段
    if 'title' in data:
        book.title = data['title']
    if 'author' in data:
        book.author = data['author']
    if 'publisher' in data:
        book.publisher = data['publisher']
    if 'edition' in data:
        book.edition = data['edition']
    if 'price' in data:
        book.price = data['price']
    if 'condition_level' in data:
        book.condition_level = data['condition_level']
    if 'stock' in data:
        book.stock = data['stock']
    if 'cover_image' in data:
        book.cover_image = data['cover_image']
    if 'description' in data:
        book.description = data['description']
    if 'tags' in data:
        book.tags = ','.join(data['tags']) if isinstance(data['tags'], list) else data['tags']
    if 'college' in data:
        book.college = data['college']
    if 'major' in data:
        book.major = data['major']
    
    # 编辑后需要重新审核
    book.status = 'pending'
    
    try:
        db.session.commit()
        return jsonify({
            'code': 200,
            'msg': '更新成功，等待审核',
            'data': book.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'code': 500, 'msg': f'更新失败: {str(e)}', 'data': None}), 500


@bp.route('/<int:book_id>', methods=['DELETE'])
@jwt_required()
def delete_book(book_id):
    """
    下架书籍
    ---
    tags:
      - 书籍
    security:
      - Bearer: []
    """
    user_id = get_jwt_identity()
    book = Book.query.get_or_404(book_id)
    
    # 检查权限
    if book.user_id != user_id:
        return jsonify({'code': 403, 'msg': '无权限下架此书籍', 'data': None}), 403
    
    book.status = 'offline'
    
    try:
        db.session.commit()
        return jsonify({
            'code': 200,
            'msg': '下架成功',
            'data': None
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'code': 500, 'msg': f'下架失败: {str(e)}', 'data': None}), 500


@bp.route('/hot', methods=['GET'])
def get_hot_books():
    """
    获取热卖排行榜（前10）
    ---
    tags:
      - 书籍
    """
    books = Book.query.filter(Book.status == 'approved')\
        .order_by(Book.score.desc())\
        .limit(10)\
        .all()
    
    return jsonify({
        'code': 200,
        'msg': '获取成功',
        'data': [book.to_dict() for book in books]
    }), 200


@bp.route('/<int:book_id>/favorite', methods=['POST'])
@jwt_required()
def favorite_book(book_id):
    """
    收藏书籍
    ---
    tags:
      - 书籍
    security:
      - Bearer: []
    """
    user_id = get_jwt_identity()
    book = Book.query.get_or_404(book_id)
    
    # 检查是否已收藏
    favorite = Favorite.query.filter_by(user_id=user_id, book_id=book_id).first()
    if favorite:
        return jsonify({'code': 400, 'msg': '已收藏', 'data': None}), 400
    
    favorite = Favorite(user_id=user_id, book_id=book_id)
    book.favorite_cnt += 1
    book.update_score()
    
    try:
        db.session.add(favorite)
        db.session.commit()
        return jsonify({
            'code': 200,
            'msg': '收藏成功',
            'data': favorite.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'code': 500, 'msg': f'收藏失败: {str(e)}', 'data': None}), 500


@bp.route('/<int:book_id>/favorite', methods=['DELETE'])
@jwt_required()
def unfavorite_book(book_id):
    """
    取消收藏
    ---
    tags:
      - 书籍
    security:
      - Bearer: []
    """
    user_id = get_jwt_identity()
    favorite = Favorite.query.filter_by(user_id=user_id, book_id=book_id).first()
    
    if not favorite:
        return jsonify({'code': 400, 'msg': '未收藏', 'data': None}), 400
    
    book = favorite.book
    book.favorite_cnt = max(0, book.favorite_cnt - 1)
    book.update_score()
    
    try:
        db.session.delete(favorite)
        db.session.commit()
        return jsonify({
            'code': 200,
            'msg': '取消收藏成功',
            'data': None
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'code': 500, 'msg': f'取消收藏失败: {str(e)}', 'data': None}), 500

