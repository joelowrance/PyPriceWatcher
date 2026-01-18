from flask import Flask, render_template, request, jsonify
from models import db, Product, PriceHistory
from parsers import get_parser
from flask_apscheduler import APScheduler
import requests
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
# Use the DATABASE_URL environment variable if set, otherwise default to local SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///pricewatcher.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SCHEDULER_API_ENABLED'] = True

# Check interval in minutes, default to 120
CHECK_INTERVAL_MINUTES = int(os.environ.get('CHECK_INTERVAL_MINUTES', 120))

scheduler = APScheduler()
scheduler.init_app(app)
scheduler.start()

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
    results = run_price_checks()
    return jsonify(results)

def run_price_checks():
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
                
                # Add price history
                history = PriceHistory(product_id=product.id, price=price)
                db.session.add(history)
                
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
    return results

@scheduler.task('interval', id='check_prices_job', minutes=CHECK_INTERVAL_MINUTES)
def check_prices_job():
    with app.app_context():
        print(f"Running scheduled price check at {datetime.utcnow()}")
        run_price_checks()

if __name__ == '__main__':
    app.run(debug=True)
