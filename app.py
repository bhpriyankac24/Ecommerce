"""
Shopping Mart - E-commerce Web Application
A simple e-commerce web application built with Flask
"""

from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
import os
import json
from datetime import datetime

# Initialize Flask app
app = Flask(__name__)
app.secret_key = 'shopping_mart_secret_key_2025'

# Data storage (in a real application, this would be a database)
DATA_DIR = 'data'
os.makedirs(DATA_DIR, exist_ok=True)

# Initialize data files if they don't exist
def init_data():
    # Products data
    products_file = os.path.join(DATA_DIR, 'products.json')
    if not os.path.exists(products_file):
        products = [
            {
                "id": 1,
                "name": "Smartphone XYZ",
                "description": "Latest smartphone with advanced features",
                "price": 699.99,
                "category": "Electronics",
                "image": "smartphone.jpg",
                "stock": 50
            },
            {
                "id": 2,
                "name": "Laptop Pro",
                "description": "High-performance laptop for professionals",
                "price": 1299.99,
                "category": "Electronics",
                "image": "laptop.jpg",
                "stock": 30
            },
            {
                "id": 3,
                "name": "Designer T-Shirt",
                "description": "Comfortable cotton t-shirt with modern design",
                "price": 29.99,
                "category": "Clothing",
                "image": "tshirt.jpg",
                "stock": 100
            },
            {
                "id": 4,
                "name": "Coffee Maker",
                "description": "Automatic coffee maker with timer",
                "price": 89.99,
                "category": "Home & Kitchen",
                "image": "coffee_maker.jpg",
                "stock": 25
            },
            {
                "id": 5,
                "name": "Fitness Tracker",
                "description": "Waterproof fitness tracker with heart rate monitor",
                "price": 79.99,
                "category": "Sports",
                "image": "fitness_tracker.jpg",
                "stock": 40
            },
            {
                "id": 6,
                "name": "Bluetooth Headphones",
                "description": "Noise-cancelling wireless headphones",
                "price": 149.99,
                "category": "Electronics",
                "image": "headphones.jpg",
                "stock": 35
            }
        ]
        with open(products_file, 'w') as f:
            json.dump(products, f)
    
    # Users data
    users_file = os.path.join(DATA_DIR, 'users.json')
    if not os.path.exists(users_file):
        users = [
            {
                "id": 1,
                "username": "admin",
                "password": "admin123",  # In a real app, this would be hashed
                "email": "admin@shoppingmart.com",
                "role": "admin"
            },
            {
                "id": 2,
                "username": "user1",
                "password": "user123",  # In a real app, this would be hashed
                "email": "user1@example.com",
                "role": "customer"
            }
        ]
        with open(users_file, 'w') as f:
            json.dump(users, f)
    
    # Orders data
    orders_file = os.path.join(DATA_DIR, 'orders.json')
    if not os.path.exists(orders_file):
        orders = []
        with open(orders_file, 'w') as f:
            json.dump(orders, f)

# Load data functions
def load_products():
    products_file = os.path.join(DATA_DIR, 'products.json')
    if os.path.exists(products_file):
        with open(products_file, 'r') as f:
            return json.load(f)
    return []

def load_users():
    users_file = os.path.join(DATA_DIR, 'users.json')
    if os.path.exists(users_file):
        with open(users_file, 'r') as f:
            return json.load(f)
    return []

def load_orders():
    orders_file = os.path.join(DATA_DIR, 'orders.json')
    if os.path.exists(orders_file):
        with open(orders_file, 'r') as f:
            return json.load(f)
    return []

def save_products(products):
    products_file = os.path.join(DATA_DIR, 'products.json')
    with open(products_file, 'w') as f:
        json.dump(products, f)

def save_users(users):
    users_file = os.path.join(DATA_DIR, 'users.json')
    with open(users_file, 'w') as f:
        json.dump(users, f)

def save_orders(orders):
    orders_file = os.path.join(DATA_DIR, 'orders.json')
    with open(orders_file, 'w') as f:
        json.dump(orders, f)

# Routes
@app.route('/')
def index():
    products = load_products()
    categories = list(set([p['category'] for p in products]))
    return render_template('index.html', products=products, categories=categories)

@app.route('/products')
def products():
    category = request.args.get('category')
    products = load_products()
    
    if category:
        products = [p for p in products if p['category'] == category]
    
    categories = list(set([p['category'] for p in load_products()]))
    return render_template('products.html', products=products, categories=categories, selected_category=category)

@app.route('/product/<int:product_id>')
def product_detail(product_id):
    products = load_products()
    product = next((p for p in products if p['id'] == product_id), None)
    
    if not product:
        flash('Product not found')
        return redirect(url_for('products'))
    
    return render_template('product_detail.html', product=product)

@app.route('/cart')
def cart():
    cart_items = session.get('cart', {})
    products = load_products()
    
    cart_products = []
    total = 0
    
    for product_id, quantity in cart_items.items():
        product = next((p for p in products if p['id'] == int(product_id)), None)
        if product:
            item_total = product['price'] * quantity
            cart_products.append({
                'product': product,
                'quantity': quantity,
                'item_total': item_total
            })
            total += item_total
    
    return render_template('cart.html', cart_products=cart_products, total=total)

@app.route('/add_to_cart/<int:product_id>')
def add_to_cart(product_id):
    # Initialize cart in session if it doesn't exist
    if 'cart' not in session:
        session['cart'] = {}
    
    # Add product to cart
    product_id_str = str(product_id)
    if product_id_str in session['cart']:
        session['cart'][product_id_str] += 1
    else:
        session['cart'][product_id_str] = 1
    
    session.modified = True
    flash('Product added to cart!')
    return redirect(url_for('product_detail', product_id=product_id))

@app.route('/update_cart', methods=['POST'])
def update_cart():
    cart_items = request.form.get('cart_items')
    if cart_items:
        session['cart'] = json.loads(cart_items)
        session.modified = True
        flash('Cart updated successfully!')
    
    return redirect(url_for('cart'))

@app.route('/remove_from_cart/<int:product_id>')
def remove_from_cart(product_id):
    if 'cart' in session and str(product_id) in session['cart']:
        del session['cart'][str(product_id)]
        session.modified = True
        flash('Product removed from cart!')
    
    return redirect(url_for('cart'))

@app.route('/checkout')
def checkout():
    if 'user_id' not in session:
        flash('Please log in to checkout')
        return redirect(url_for('login'))
    
    cart_items = session.get('cart', {})
    if not cart_items:
        flash('Your cart is empty')
        return redirect(url_for('cart'))
    
    products = load_products()
    cart_products = []
    total = 0
    
    for product_id, quantity in cart_items.items():
        product = next((p for p in products if p['id'] == int(product_id)), None)
        if product:
            item_total = product['price'] * quantity
            cart_products.append({
                'product': product,
                'quantity': quantity,
                'item_total': item_total
            })
            total += item_total
    
    return render_template('checkout.html', cart_products=cart_products, total=total)

@app.route('/process_checkout', methods=['POST'])
def process_checkout():
    if 'user_id' not in session:
        flash('Please log in to checkout')
        return redirect(url_for('login'))
    
    cart_items = session.get('cart', {})
    if not cart_items:
        flash('Your cart is empty')
        return redirect(url_for('cart'))
    
    # Get form data
    shipping_address = request.form.get('shipping_address')
    payment_method = request.form.get('payment_method')
    
    # Create order
    orders = load_orders()
    products = load_products()
    
    order_items = []
    total = 0
    
    for product_id, quantity in cart_items.items():
        product = next((p for p in products if p['id'] == int(product_id)), None)
        if product:
            item_total = product['price'] * quantity
            order_items.append({
                'product_id': product['id'],
                'product_name': product['name'],
                'quantity': quantity,
                'price': product['price'],
                'item_total': item_total
            })
            total += item_total
    
    order = {
        'id': len(orders) + 1,
        'user_id': session['user_id'],
        'items': order_items,
        'total': total,
        'shipping_address': shipping_address,
        'payment_method': payment_method,
        'status': 'Processing',
        'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }
    
    orders.append(order)
    save_orders(orders)
    
    # Clear cart
    session['cart'] = {}
    session.modified = True
    
    flash('Order placed successfully! Thank you for your purchase.')
    return redirect(url_for('order_confirmation', order_id=order['id']))

@app.route('/order_confirmation/<int:order_id>')
def order_confirmation(order_id):
    orders = load_orders()
    order = next((o for o in orders if o['id'] == order_id), None)
    
    if not order:
        flash('Order not found')
        return redirect(url_for('index'))
    
    return render_template('order_confirmation.html', order=order)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        users = load_users()
        user = next((u for u in users if u['username'] == username and u['password'] == password), None)
        
        if user:
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['role'] = user['role']
            flash('Logged in successfully!')
            return redirect(url_for('index'))
        else:
            flash('Invalid username or password')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out')
    return redirect(url_for('index'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        
        users = load_users()
        
        # Check if username already exists
        if any(u['username'] == username for u in users):
            flash('Username already exists')
            return render_template('register.html')
        
        # Add new user
        new_user = {
            'id': len(users) + 1,
            'username': username,
            'email': email,
            'password': password,  # In a real app, this would be hashed
            'role': 'customer'
        }
        
        users.append(new_user)
        save_users(users)
        
        flash('Registration successful! Please log in.')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/admin')
def admin_dashboard():
    if 'user_id' not in session or session.get('role') != 'admin':
        flash('Access denied')
        return redirect(url_for('index'))
    
    products = load_products()
    orders = load_orders()
    users = load_users()
    
    # Calculate statistics
    total_products = len(products)
    total_orders = len(orders)
    total_revenue = sum(order['total'] for order in orders)
    total_users = len(users)
    
    return render_template('admin/dashboard.html', 
                         total_products=total_products,
                         total_orders=total_orders,
                         total_revenue=total_revenue,
                         total_users=total_users)

@app.route('/admin/products')
def admin_products():
    if 'user_id' not in session or session.get('role') != 'admin':
        flash('Access denied')
        return redirect(url_for('index'))
    
    products = load_products()
    return render_template('admin/products.html', products=products)

@app.route('/admin/add_product', methods=['GET', 'POST'])
def admin_add_product():
    if 'user_id' not in session or session.get('role') != 'admin':
        flash('Access denied')
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        name = request.form.get('name')
        description = request.form.get('description')
        price = float(request.form.get('price'))
        category = request.form.get('category')
        stock = int(request.form.get('stock'))
        
        products = load_products()
        
        new_product = {
            'id': len(products) + 1,
            'name': name,
            'description': description,
            'price': price,
            'category': category,
            'image': 'default.jpg',  # In a real app, handle image uploads
            'stock': stock
        }
        
        products.append(new_product)
        save_products(products)
        
        flash('Product added successfully!')
        return redirect(url_for('admin_products'))
    
    return render_template('admin/add_product.html')

@app.route('/admin/orders')
def admin_orders():
    if 'user_id' not in session or session.get('role') != 'admin':
        flash('Access denied')
        return redirect(url_for('index'))
    
    orders = load_orders()
    users = load_users()
    
    # Add user information to orders
    for order in orders:
        user = next((u for u in users if u['id'] == order['user_id']), None)
        order['user'] = user
    
    return render_template('admin/orders.html', orders=orders)

# API endpoints
@app.route('/api/products')
def api_products():
    products = load_products()
    return jsonify(products)

@app.route('/api/cart', methods=['GET', 'POST'])
def api_cart():
    if request.method == 'GET':
        return jsonify(session.get('cart', {}))
    elif request.method == 'POST':
        data = request.get_json()
        session['cart'] = data.get('cart', {})
        session.modified = True
        return jsonify({'success': True})

# Initialize data
init_data()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)