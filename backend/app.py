from flask import Flask, request, jsonify
from flask_cors import CORS
import psycopg2
from psycopg2.extras import RealDictCursor
import hashlib
import jwt
import datetime
from functools import wraps

app = Flask(__name__)
CORS(app)
app.config['SECRET_KEY'] = 'liangcang_secret_key_2024'

# 数据库配置
DB_CONFIG = {
    'host': 'localhost',
    'database': 'liangcang',
    'user': 'postgres',
    'password': 'postgres',
    'port': '5432'
}


def get_db_connection():
    """获取数据库连接"""
    return psycopg2.connect(**DB_CONFIG)


def token_required(f):
    """JWT token验证装饰器"""
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        if 'Authorization' in request.headers:
            auth_header = request.headers['Authorization']
            try:
                token = auth_header.split(" ")[1]
            except IndexError:
                return jsonify({'code': 1, 'message': 'Token格式错误'}), 401

        if not token:
            return jsonify({'code': 1, 'message': '缺少token'}), 401

        try:
            data = jwt.decode(token, app.config['SECRET_KEY'], algorithms=["HS256"])
            current_user_id = data['user_id']
        except jwt.ExpiredSignatureError:
            return jsonify({'code': 1, 'message': 'Token已过期'}), 401
        except jwt.InvalidTokenError:
            return jsonify({'code': 1, 'message': '无效的Token'}), 401

        return f(current_user_id, *args, **kwargs)

    return decorated


@app.route('/api_cat', methods=['GET'])
def get_categories():
    """获取商品分类列表"""
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute('SELECT * FROM categories ORDER BY sort_order ASC')
        categories = cur.fetchall()
        cur.close()
        conn.close()

        return jsonify({
            'code': 0,
            'message': 'success',
            'data': categories
        })
    except Exception as e:
        return jsonify({
            'code': 1,
            'message': str(e),
            'data': []
        })


@app.route('/api_banner', methods=['GET'])
def get_banners():
    """获取轮播图数据"""
    try:
        banner_id = request.args.get('bannerId', 1)

        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute(
            'SELECT * FROM banners WHERE banner_id = %s ORDER BY sort_order ASC',
            (banner_id,)
        )
        banners = cur.fetchall()
        cur.close()
        conn.close()

        return jsonify({
            'code': 0,
            'message': 'success',
            'data': banners
        })
    except Exception as e:
        return jsonify({
            'code': 1,
            'message': str(e),
            'data': []
        })


@app.route('/api_goods', methods=['GET'])
def get_goods():
    """获取商品列表"""
    try:
        cat_id = request.args.get('catId')
        page = int(request.args.get('page', 1))
        pagesize = int(request.args.get('pagesize', 20))
        offset = (page - 1) * pagesize

        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)

        if cat_id:
            cur.execute(
                '''SELECT * FROM goods WHERE cat_id = %s 
                   ORDER BY goods_id DESC LIMIT %s OFFSET %s''',
                (cat_id, pagesize, offset)
            )
        else:
            cur.execute(
                '''SELECT * FROM goods 
                   ORDER BY goods_id DESC LIMIT %s OFFSET %s''',
                (pagesize, offset)
            )

        goods = cur.fetchall()
        cur.close()
        conn.close()

        return jsonify({
            'code': 0,
            'message': 'success',
            'data': goods
        })
    except Exception as e:
        return jsonify({
            'code': 1,
            'message': str(e),
            'data': []
        })


@app.route('/api_goods_detail', methods=['GET'])
def get_goods_detail():
    """获取商品详情"""
    try:
        goods_id = request.args.get('goodsId')
        if not goods_id:
            return jsonify({'code': 1, 'message': '缺少商品ID'})

        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute('SELECT * FROM goods WHERE goods_id = %s', (goods_id,))
        goods = cur.fetchone()
        cur.close()
        conn.close()

        if not goods:
            return jsonify({'code': 1, 'message': '商品不存在'})

        return jsonify({
            'code': 0,
            'message': 'success',
            'data': goods
        })
    except Exception as e:
        return jsonify({
            'code': 1,
            'message': str(e)
        })


@app.route('/api_register', methods=['POST'])
def register():
    """用户注册"""
    try:
        data = request.get_json()
        phone = data.get('phone')
        password = data.get('password')

        if not phone or not password:
            return jsonify({'code': 1, 'message': '手机号和密码不能为空'})

        # 密码MD5加密
        md5_password = hashlib.md5(password.encode()).hexdigest()

        conn = get_db_connection()
        cur = conn.cursor()

        # 检查手机号是否已存在
        cur.execute('SELECT user_id FROM users WHERE phone = %s', (phone,))
        if cur.fetchone():
            cur.close()
            conn.close()
            return jsonify({'code': 1, 'message': '手机号已注册'})

        # 插入新用户
        cur.execute(
            'INSERT INTO users (phone, password, username, created_at) VALUES (%s, %s, %s, NOW()) RETURNING user_id',
            (phone, md5_password, phone)
        )
        user_id = cur.fetchone()[0]
        conn.commit()
        cur.close()
        conn.close()

        return jsonify({
            'code': 0,
            'message': '注册成功',
            'data': {'user_id': user_id}
        })
    except Exception as e:
        return jsonify({
            'code': 1,
            'message': str(e)
        })


@app.route('/api_login', methods=['POST'])
def login():
    """用户登录"""
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')

        if not username or not password:
            return jsonify({'code': 1, 'message': '用户名和密码不能为空'})

        # 密码MD5加密
        md5_password = hashlib.md5(password.encode()).hexdigest()

        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute(
            'SELECT * FROM users WHERE (phone = %s OR username = %s OR email = %s) AND password = %s',
            (username, username, username, md5_password)
        )
        user = cur.fetchone()
        cur.close()
        conn.close()

        if not user:
            return jsonify({'code': 1, 'message': '用户名或密码错误'})

        # 生成JWT token
        token = jwt.encode({
            'user_id': user['user_id'],
            'username': user['username'],
            'exp': datetime.datetime.utcnow() + datetime.timedelta(days=7)
        }, app.config['SECRET_KEY'], algorithm="HS256")

        return jsonify({
            'code': 0,
            'message': '登录成功',
            'data': {
                'token': token,
                'user_id': user['user_id'],
                'username': user['username'],
                'phone': user['phone']
            }
        })
    except Exception as e:
        return jsonify({
            'code': 1,
            'message': str(e)
        })


@app.route('/api_cart', methods=['GET'])
@token_required
def get_cart(current_user_id):
    """获取购物车列表"""
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute('''
            SELECT c.*, g.goods_name, g.goods_thumb, g.price 
            FROM cart c 
            JOIN goods g ON c.goods_id = g.goods_id 
            WHERE c.user_id = %s
        ''', (current_user_id,))
        cart_items = cur.fetchall()
        cur.close()
        conn.close()

        return jsonify({
            'code': 0,
            'message': 'success',
            'data': cart_items
        })
    except Exception as e:
        return jsonify({
            'code': 1,
            'message': str(e),
            'data': []
        })


@app.route('/api_cart_add', methods=['POST'])
@token_required
def add_to_cart(current_user_id):
    """添加商品到购物车"""
    try:
        data = request.get_json()
        goods_id = data.get('goodsId')
        quantity = data.get('quantity', 1)

        if not goods_id:
            return jsonify({'code': 1, 'message': '缺少商品ID'})

        conn = get_db_connection()
        cur = conn.cursor()

        # 检查购物车是否已有该商品
        cur.execute(
            'SELECT cart_id, quantity FROM cart WHERE user_id = %s AND goods_id = %s',
            (current_user_id, goods_id)
        )
        existing = cur.fetchone()

        if existing:
            # 更新数量
            new_quantity = existing[1] + quantity
            cur.execute(
                'UPDATE cart SET quantity = %s WHERE cart_id = %s',
                (new_quantity, existing[0])
            )
        else:
            # 新增记录
            cur.execute(
                'INSERT INTO cart (user_id, goods_id, quantity, created_at) VALUES (%s, %s, %s, NOW())',
                (current_user_id, goods_id, quantity)
            )

        conn.commit()
        cur.close()
        conn.close()

        return jsonify({
            'code': 0,
            'message': '添加成功'
        })
    except Exception as e:
        return jsonify({
            'code': 1,
            'message': str(e)
        })


@app.route('/api_cart_update', methods=['POST'])
@token_required
def update_cart(current_user_id):
    """更新购物车商品数量"""
    try:
        data = request.get_json()
        cart_id = data.get('cartId')
        quantity = data.get('quantity')

        if not cart_id or quantity is None:
            return jsonify({'code': 1, 'message': '参数不完整'})

        conn = get_db_connection()
        cur = conn.cursor()

        if quantity <= 0:
            cur.execute(
                'DELETE FROM cart WHERE cart_id = %s AND user_id = %s',
                (cart_id, current_user_id)
            )
        else:
            cur.execute(
                'UPDATE cart SET quantity = %s WHERE cart_id = %s AND user_id = %s',
                (quantity, cart_id, current_user_id)
            )

        conn.commit()
        cur.close()
        conn.close()

        return jsonify({
            'code': 0,
            'message': '更新成功'
        })
    except Exception as e:
        return jsonify({
            'code': 1,
            'message': str(e)
        })


@app.route('/api_cart_delete', methods=['POST'])
@token_required
def delete_cart_item(current_user_id):
    """删除购物车商品"""
    try:
        data = request.get_json()
        cart_id = data.get('cartId')

        if not cart_id:
            return jsonify({'code': 1, 'message': '缺少购物车ID'})

        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute(
            'DELETE FROM cart WHERE cart_id = %s AND user_id = %s',
            (cart_id, current_user_id)
        )
        conn.commit()
        cur.close()
        conn.close()

        return jsonify({
            'code': 0,
            'message': '删除成功'
        })
    except Exception as e:
        return jsonify({
            'code': 1,
            'message': str(e)
        })


@app.route('/api_user_info', methods=['GET'])
@token_required
def get_user_info(current_user_id):
    """获取用户信息"""
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute(
            'SELECT user_id, username, phone, email, avatar FROM users WHERE user_id = %s',
            (current_user_id,)
        )
        user = cur.fetchone()
        cur.close()
        conn.close()

        if not user:
            return jsonify({'code': 1, 'message': '用户不存在'})

        return jsonify({
            'code': 0,
            'message': 'success',
            'data': user
        })
    except Exception as e:
        return jsonify({
            'code': 1,
            'message': str(e)
        })


@app.route('/api_search', methods=['GET'])
def search_goods():
    """搜索商品"""
    try:
        keyword = request.args.get('keyword', '')
        page = int(request.args.get('page', 1))
        pagesize = int(request.args.get('pagesize', 20))
        offset = (page - 1) * pagesize

        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute(
            '''SELECT * FROM goods 
               WHERE goods_name LIKE %s OR goods_desc LIKE %s
               ORDER BY goods_id DESC LIMIT %s OFFSET %s''',
            (f'%{keyword}%', f'%{keyword}%', pagesize, offset)
        )
        goods = cur.fetchall()
        cur.close()
        conn.close()

        return jsonify({
            'code': 0,
            'message': 'success',
            'data': goods
        })
    except Exception as e:
        return jsonify({
            'code': 1,
            'message': str(e),
            'data': []
        })


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000, debug=True)
