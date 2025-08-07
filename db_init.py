from model import db, Customer, Product, Sales
from app import app
from datetime import date

with app.app_context():
    db.create_all()
    
    customer1 = Customer(customer_id=1, customer_name="Arjun Mehta", region="North", signup_date=date(2022, 5, 15))
    customer2 = Customer(customer_id=2, customer_name="Sneha Patil", region="South", signup_date=date(2022, 7, 22))
    customer3 = Customer(customer_id=3, customer_name="Rakesh Rao", region="West", signup_date=date(2025, 1, 10))
    customer4 = Customer(customer_id=4, customer_name="Neha Sharma", region="East", signup_date=date(2025, 2, 20))
    customer5 = Customer(customer_id=5, customer_name="Vikram Desai", region="North", signup_date=date(2025, 3, 5))
    customer6 = Customer(customer_id=6, customer_name="Priya Kulkarni", region="South", signup_date=date(2025, 4, 11))


    product1 = Product(product_id=1, product_name="Wireless Mouse", category="Electronics", price=499.00)
    product2 = Product(product_id=2, product_name="Office Chair", category="Furniture", price=2799.00)
    product3 = Product(product_id=3, product_name="Notebook Pack (5)", category="Stationery", price=149.00)
    product4 = Product(product_id=4, product_name="Bluetooth Keyboard", category="Electronics", price=899.00)
    product5 = Product(product_id=5, product_name="Study Table", category="Furniture", price=3599.00)
    product6 = Product(product_id=6, product_name="Whiteboard Marker Set", category="Stationery", price=99.00)


    sale1 = Sales(sale_id=1, customer_id=1, product_id=1, sale_date=date(2025, 6, 18), quantity=2, total_amount=998.00)
    sale2 = Sales(sale_id=2, customer_id=2, product_id=2, sale_date=date(2025, 7, 1), quantity=1, total_amount=2799.00)
    sale3 = Sales(sale_id=3, customer_id=3, product_id=3, sale_date=date(2025, 7, 15), quantity=3, total_amount=447.00)
    sale4 = Sales(sale_id=4, customer_id=4, product_id=4, sale_date=date(2025, 8, 2), quantity=1, total_amount=899.00)
    sale5 = Sales(sale_id=5, customer_id=5, product_id=5, sale_date=date(2025, 8, 3), quantity=1, total_amount=3599.00)
    sale6 = Sales(sale_id=6, customer_id=6, product_id=6, sale_date=date(2025, 8, 4), quantity=5, total_amount=495.00)
    sale7 = Sales(sale_id=7, customer_id=2, product_id=1, sale_date=date(2025, 8, 5), quantity=1, total_amount=499.00)
    sale8 = Sales(sale_id=8, customer_id=1, product_id=2, sale_date=date(2025, 8, 6), quantity=2, total_amount=5598.00)
    sale9 = Sales(sale_id=9, customer_id=3, product_id=4, sale_date=date(2025, 8, 7), quantity=1, total_amount=899.00)
    sale10 = Sales(sale_id=10, customer_id=4, product_id=6, sale_date=date(2025, 8, 8), quantity=2, total_amount=198.00)

        
    db.session.add_all([
        customer1, customer2, customer3, customer4, customer5, customer6,
        product1, product2, product3, product4, product5, product6,
        sale1, sale2, sale3, sale4, sale5, sale6, sale7, sale8, sale9, sale10
    ])
    
    db.session.commit()