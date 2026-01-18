from flask import Flask, render_template, request, jsonify
from models import db, Product
from parsers import get_parser
import requests
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
# Use the DATABASE_URL environment variable if set, otherwise default to local SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///pricewatcher.db')
# Fix for some Postgres providers (like Render/Heroku) that use 'postgres://' instead of 'postgresql://'
if app.config['SQLALCHEMY_DATABASE_URI'].startswith("postgres://"):
    app.config['SQLALCHEMY_DATABASE_URI'] = app.config['SQLALCHEMY_DATABASE_URI'].replace("postgres://", "postgresql://", 1)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/products', methods=['GET'])
def get_products():
    products = Product.query.order_by(Product.created_at.desc()).all()
    return jsonify([p.to_dict() for p in products])

@app.route('/api/products', methods=['POST'])
def add_product():
    data = request.json
    try:
        # Validate URL and get initial title if possible (optional improvement could get title from page)
        url = data['url']
        name = data.get('name', 'Unknown Product')
        target_price = float(data['target_price'])
        
        new_product = Product(name=name, url=url, target_price=target_price)
        db.session.add(new_product)
        db.session.commit()
        return jsonify(new_product.to_dict()), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/products/<int:id>', methods=['DELETE'])
def delete_product(id):
    product = Product.query.get_or_404(id)
    db.session.delete(product)
    db.session.commit()
    return '', 204

@app.route('/api/check_prices', methods=['POST'])
def check_prices():
    products = Product.query.all()
    results = []
    
    for product in products:
        try:
            parser = get_parser(product.url)
            headers = parser.get_headers()
            response = requests.get(product.url, headers=headers)
            response.raise_for_status()
            
            price = parser.parse(response.content)
            
            if price is not None:
                product.current_price = price
                product.last_checked = datetime.utcnow()
                results.append({
                    'id': product.id,
                    'status': 'success',
                    'price': price
                })
            else:
                results.append({
                    'id': product.id,
                    'status': 'error',
                    'message': 'Price not found'
                })
                
        except Exception as e:
            results.append({
                'id': product.id,
                'status': 'error',
                'message': str(e)
            })
    
    db.session.commit()
    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True)
