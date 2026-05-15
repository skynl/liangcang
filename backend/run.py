from flask import Flask
from flask_cors import CORS
from config import config

# 导入蓝图
from routes.auth import auth_bp
from routes.goods import goods_bp
from routes.cart import cart_bp
from routes.user import user_bp

def create_app(config_name='default'):
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # 启用CORS
    CORS(app)
    
    # 注册蓝图
    app.register_blueprint(auth_bp)
    app.register_blueprint(goods_bp)
    app.register_blueprint(cart_bp)
    app.register_blueprint(user_bp)
    
    @app.route('/')
    def index():
        return {
            'code': 0,
            'message': '良仓API服务运行中',
            'data': {
                'version': '1.0.0',
                'apis': [
                    '/api_cat - 商品分类',
                    '/api_banner - 轮播图',
                    '/api_goods - 商品列表',
                    '/api_goods_detail - 商品详情',
                    '/api_search - 商品搜索',
                    '/api_register - 用户注册',
                    '/api_login - 用户登录',
                    '/api_cart - 购物车',
                    '/api_user_info - 用户信息'
                ]
            }
        }
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=3000, debug=True)
