from model import db
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text
from flask import Flask, request, jsonify

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+mysqlconnector://root:abhay@localhost/sales_analytics_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

@app.route('/total_sales', methods=['GET'])
def total_sales():
    result = db.session.execute(text("select sum(total_amount) as total_sales from sales;"))
    total = result.scalar() 
    return jsonify({"TOTAL SALES:": total})

@app.route('/sales_by_region', methods=['GET'])
def sales_by_region():
    result = db.session.execute(text(
        """select customer.region AS region, sum(sales.total_amount) AS revenue from customer
        join sales on customer.customer_id = sales.customer_id
        group by region
        order by revenue desc;"""
    ))
    rows = result.fetchall()
    region_sales = {region: sales for region, sales in rows}
    return jsonify(region_sales)

@app.route('/monthly_trend', methods=['GET'])
def monthly_trend():
    result = db.session.execute(text(
        """select date_format(sale_date, '%Y-%m') AS month, 
        sum(total_amount) as total_sales 
        from sales
        group by month;"""
    ))
    rows = result.fetchall()
    trend = [
        {"month": month, "total_sales":float(sales)}
        for month, sales in rows
    ]
    return jsonify(trend)

@app.route('/top_products', methods=['GET'])
def top_products():
    result = db.session.execute(text(
        """select product.product_name AS product, sum(sales.total_amount) as Revenue from product
        join sales on product.product_id = sales.product_id
        group by product_name
        order by revenue desc;"""
    ))
    rows = result.fetchall()
    products = [
        {"product":product, "revenue":float(revenue)}
        for product, revenue in rows
    ]
    return jsonify(products)

@app.route('/category_sales', methods=['GET'])
def category_sales():
    result = db.session.execute(text(
        """select product.category AS category, sum(sales.total_amount) as Revenue from product
        join sales on product.product_id = sales.product_id
        group by category
        order by revenue desc;"""
    ))
    rows = result.fetchall()
    category_sale = [
        {'category':category, 'revenue':float(revenue)}
        for category, revenue in rows
    ]
    return jsonify(category_sale)

if __name__ == '__main__':
    app.run(debug=True)