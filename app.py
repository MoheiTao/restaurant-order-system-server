from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
CORS(app)

# 数据库配置
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://username:password@localhost/restaurant_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# 菜品模型
class Dish(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    description = db.Column(db.String(500))
    category = db.Column(db.String(50))
    available = db.Column(db.Boolean, default=True)

# 订单模型
class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    table_number = db.Column(db.Integer, nullable=False)
    status = db.Column(db.String(20), default='pending')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    total_price = db.Column(db.Float, default=0.0)

# 订单项模型
class OrderItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey('order.id'), nullable=False)
    dish_id = db.Column(db.Integer, db.ForeignKey('dish.id'), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Float, nullable=False)

# 菜品相关路由
@app.route('/dishes', methods=['GET'])
def get_dishes():
    dishes = Dish.query.all()
    return jsonify([{
        'id': dish.id,
        'name': dish.name,
        'price': dish.price,
        'description': dish.description,
        'category': dish.category,
        'available': dish.available
    } for dish in dishes])

@app.route('/dishes', methods=['POST'])
def add_dish():
    data = request.json
    new_dish = Dish(
        name=data['name'],
        price=data['price'],
        description=data.get('description', ''),
        category=data.get('category', ''),
        available=data.get('available', True)
    )
    db.session.add(new_dish)
    db.session.commit()
    return jsonify({'message': '菜品添加成功', 'id': new_dish.id})

# 订单相关路由
@app.route('/orders', methods=['POST'])
def create_order():
    data = request.json
    new_order = Order(table_number=data['table_number'])
    db.session.add(new_order)
    
    total_price = 0
    for item in data['items']:
        dish = Dish.query.get(item['dish_id'])
        if not dish:
            return jsonify({'error': f'菜品ID {item["dish_id"]} 不存在'}), 400
        
        order_item = OrderItem(
            order_id=new_order.id,
            dish_id=item['dish_id'],
            quantity=item['quantity'],
            price=dish.price
        )
        total_price += dish.price * item['quantity']
        db.session.add(order_item)
    
    new_order.total_price = total_price
    db.session.commit()
    return jsonify({'message': '订单创建成功', 'order_id': new_order.id})

@app.route('/orders/<int:order_id>', methods=['GET'])
def get_order(order_id):
    order = Order.query.get_or_404(order_id)
    items = OrderItem.query.filter_by(order_id=order_id).all()
    
    return jsonify({
        'id': order.id,
        'table_number': order.table_number,
        'status': order.status,
        'created_at': order.created_at.isoformat(),
        'total_price': order.total_price,
        'items': [{
            'dish_id': item.dish_id,
            'quantity': item.quantity,
            'price': item.price
        } for item in items]
    })

@app.route('/orders/<int:order_id>/status', methods=['PUT'])
def update_order_status(order_id):
    order = Order.query.get_or_404(order_id)
    data = request.json
    order.status = data['status']
    db.session.commit()
    return jsonify({'message': '订单状态更新成功'})

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
