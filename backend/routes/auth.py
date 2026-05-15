from flask import Blueprint, request
from models.user import User
from utils.auth import generate_token
from utils.response import success, error

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/api_register', methods=['POST'])
def register():
    """用户注册"""
    try:
        data = request.get_json()
        phone = data.get('phone')
        password = data.get('password')

        if not phone or not password:
            return error('手机号和密码不能为空')

        # 检查手机号是否已存在
        if User.find_by_phone(phone):
            return error('手机号已注册')

        # 创建用户
        user_id = User.create(phone, password)
        
        return success({'user_id': user_id}, '注册成功')
    except Exception as e:
        return error(str(e))

@auth_bp.route('/api_login', methods=['POST'])
def login():
    """用户登录"""
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')

        if not username or not password:
            return error('用户名和密码不能为空')

        # 查找用户
        user = User.find_by_login(username, password)
        if not user:
            return error('用户名或密码错误')

        # 生成token
        token = generate_token(user['user_id'], user['username'])

        return success({
            'token': token,
            'user_id': user['user_id'],
            'username': user['username'],
            'phone': user['phone']
        }, '登录成功')
    except Exception as e:
        return error(str(e))
