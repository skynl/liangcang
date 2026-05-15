from flask import jsonify

def success(data=None, message='success'):
    """成功响应"""
    response = {
        'code': 0,
        'message': message
    }
    if data is not None:
        response['data'] = data
    return jsonify(response)

def error(message='error', code=1):
    """错误响应"""
    return jsonify({
        'code': code,
        'message': message
    })

def paginated(data, page, pagesize, total):
    """分页响应"""
    return jsonify({
        'code': 0,
        'message': 'success',
        'data': {
            'list': data,
            'page': page,
            'pagesize': pagesize,
            'total': total,
            'total_pages': (total + pagesize - 1) // pagesize
        }
    })
