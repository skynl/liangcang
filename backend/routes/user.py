from flask import Blueprint
from models.user import User
from utils.auth import token_required
from utils.response import success, error

user_bp = Blueprint('user', __name__)

@user_bp.route('/api_user_info', methods=['GET'])
@token_required
def get_user_info(current_user_id):
    """获取用户信息"""
    try:
        user = User.find_by_id(current_user_id)
        if not user:
            return error('用户不存在')
        return success(user)
    except Exception as e:
        return error(str(e))
