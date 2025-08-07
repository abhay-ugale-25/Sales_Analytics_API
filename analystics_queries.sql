-- TOTAL REVENUE
select sum(total_amount) as total_sales from sales;

-- REGION WISE SALE
select customer.region AS region, sum(sales.total_amount) AS revenue from customer
join sales on customer.customer_id = sales.customer_id
group by region
order by revenue desc;

-- CATEGORY WISE REVENUE 
select product.category AS category, sum(sales.total_amount) as Revenue from product
join sales on product.product_id = sales.product_id
group by category
order by revenue desc;

--  PRODUCT WISE REVENUE (TOP PRODUCTS)
select product.product_name AS product, sum(sales.total_amount) as Revenue from product
join sales on product.product_id = sales.product_id
group by product_name
order by revenue desc;

-- MONTHLY SALE
select date_format(sale_date, '%Y-%m') AS month, sum(total_amount) as total_sales from sales
group by month;