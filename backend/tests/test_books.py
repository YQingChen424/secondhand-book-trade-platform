"""
书籍相关测试
"""
import pytest
from app import create_app, db
from app.models import User, Book


@pytest.fixture
def app():
    app = create_app('testing')
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    
    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def user_and_token(app, client):
    with app.app_context():
        # 注册用户
        client.post('/api/auth/register', json={
            'username': 'testuser',
            'email': 'test@example.com',
            'password': 'password123'
        })
        
        # 登录获取token
        response = client.post('/api/auth/login', json={
            'username': 'testuser',
            'password': 'password123'
        })
        token = response.json['data']['token']
        
        user = User.query.filter_by(username='testuser').first()
        return user, token


def test_get_books(client):
    """测试获取书籍列表"""
    response = client.get('/api/books')
    assert response.status_code == 200
    assert response.json['code'] == 200


def test_create_book(client, user_and_token):
    """测试创建书籍"""
    user, token = user_and_token
    
    response = client.post('/api/books', 
        json={
            'isbn': '9781234567890',
            'title': '测试书籍',
            'author': '测试作者',
            'price': 50.00,
            'stock': 1
        },
        headers={'Authorization': f'Bearer {token}'}
    )
    assert response.status_code == 200
    assert response.json['code'] == 200


def test_get_book_detail(client, user_and_token):
    """测试获取书籍详情"""
    user, token = user_and_token
    
    # 先创建一本书
    create_response = client.post('/api/books',
        json={
            'isbn': '9781234567890',
            'title': '测试书籍',
            'author': '测试作者',
            'price': 50.00,
            'stock': 1
        },
        headers={'Authorization': f'Bearer {token}'}
    )
    book_id = create_response.json['data']['id']
    
    # 获取详情
    response = client.get(f'/api/books/{book_id}')
    assert response.status_code == 200
    assert response.json['data']['title'] == '测试书籍'

