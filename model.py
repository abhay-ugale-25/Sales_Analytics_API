from flask_sqlalchemy import SQLAlchemy
db =SQLAlchemy()
class Customer(db.Model):
    customer_id = db.Column(db.Integer, primary_key = True)
    customer_name = db.Column(db.String(50))
    region = db.Column(db.String(20))
    signup_date = db.Column(db.Date)

class Product(db.Model):
    product_id = db.Column(db.Integer, primary_key = True)
    product_name = db.Column(db.String(50))
    category = db.Column(db.String(30))
    price = db.Column(db.Float)
    
class Sales(db.Model):
    sale_id = db.Column(db.Integer, primary_key = True)
    customer_id = db.Column(db.Integer, db.ForeignKey('customer.customer_id'))
    product_id = db.Column(db.Integer,db.ForeignKey('product.product_id'))
    sale_date = db.Column(db.Date)
    quantity = db.Column(db.Integer)
    total_amount =db.Column(db.Float)
    
