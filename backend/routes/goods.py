from flask import Blueprint, request
from models.goods import Goods, Category, Banner
from utils.response import success, error

goods_bp = Blueprint('goods', __name__)

@goods_bp.route('/api_cat', methods=['GET'])
def get_categories():
    """获取商品分类列表"""
    try:
        categories = Category.find_all()
        return success(categories)
    except Exception as e:
        return error(str(e))

@goods_bp.route('/api_banner', methods=['GET'])
def get_banners():
    """获取轮播图数据"""
    try:
        banner_id = request.args.get('bannerId', 1)
        banners = Banner.find_by_banner_id(banner_id)
        return success(banners)
    except Exception as e:
        return error(str(e))

@goods_bp.route('/api_goods', methods=['GET'])
def get_goods():
    """获取商品列表"""
    try:
        cat_id = request.args.get('catId')
        page = int(request.args.get('page', 1))
        pagesize = int(request.args.get('pagesize', 20))

        if cat_id:
            goods = Goods.find_by_category(cat_id, page, pagesize)
        else:
            goods = Goods.find_all(page, pagesize)

        return success(goods)
    except Exception as e:
        return error(str(e))

@goods_bp.route('/api_goods_detail', methods=['GET'])
def get_goods_detail():
    """获取商品详情"""
    try:
        goods_id = request.args.get('goodsId')
        if not goods_id:
            return error('缺少商品ID')

        goods = Goods.find_by_id(goods_id)
        if not goods:
            return error('商品不存在')

        return success(goods)
    except Exception as e:
        return error(str(e))

@goods_bp.route('/api_search', methods=['GET'])
def search_goods():
    """搜索商品"""
    try:
        keyword = request.args.get('keyword', '')
        page = int(request.args.get('page', 1))
        pagesize = int(request.args.get('pagesize', 20))

        if not keyword:
            return error('请输入搜索关键词')

        goods = Goods.search(keyword, page, pagesize)
        return success(goods)
    except Exception as e:
        return error(str(e))

@goods_bp.route('/api_hot_goods', methods=['GET'])
def get_hot_goods():
    """获取热门商品"""
    try:
        limit = int(request.args.get('limit', 10))
        goods = Goods.get_hot_goods(limit)
        return success(goods)
    except Exception as e:
        return error(str(e))

@goods_bp.route('/api_sale_goods', methods=['GET'])
def get_sale_goods():
    """获取特惠商品"""
    try:
        limit = int(request.args.get('limit', 10))
        goods = Goods.get_sale_goods(limit)
        return success(goods)
    except Exception as e:
        return error(str(e))
