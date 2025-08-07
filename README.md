# 📊 Sales Analytics API (Flask + MySQL)

A real-world, freelance-ready API for analyzing sales performance using Flask, MySQL, and SQLAlchemy.  
Built for business analysts, data-driven dashboards, and portfolio-quality demonstration.

---

## 🚀 Project Overview

This project exposes business-critical sales insights through RESTful API endpoints.  
Data is served from a structured MySQL backend with 3 relational tables:

- `Customer`
- `Product`
- `Sales`

The API provides aggregated analytics such as total revenue, region-wise sales, top-selling products, monthly trends, and category-level analysis.

---

## 📁 Folder Structure

Sales_Analytics_API/
├── app.py # Main Flask app with routes
├── model.py # SQLAlchemy database models
├── db_init.py # Database and sample data initialization
├── analytics_queries.sql # Saved SQL business queries
├── sample_responses/ # JSON responses from live API testing
│ ├── total_sales.json
│ ├── sales_by_region.json
│ ├── monthly_trend.json
│ ├── top_products.json
│ └── category_sales.json
├── README.md # Project documentation
├── LICENSE # Project license (MIT)


---

## 📌 API Endpoints

| Endpoint           | Method | Description                              |
|--------------------|--------|------------------------------------------|
| `/total_sales`     | GET    | Returns overall revenue                  |
| `/sales_by_region` | GET    | Returns total revenue by region          |
| `/monthly_trend`   | GET    | Month-wise sales trend                   |
| `/top_products`    | GET    | Top 5 products by revenue                |
| `/category_sales`  | GET    | Sales totals grouped by product category |

---

## 🧪 Sample Responses

| Endpoint           | JSON Example                                  |
|--------------------|-----------------------------------------------|
| `/total_sales`     | [View](sample_responses/total_sales.json)     |
| `/sales_by_region` | [View](sample_responses/sales_by_region.json) |
| `/monthly_trend`   | [View](sample_responses/monthly_trend.json)   |
| `/top_products`    | [View](sample_responses/top_products.json)    |
| `/category_sales`  | [View](sample_responses/category_sales.json)  |

---

## 🛠 Tech Stack

- **Backend**: Flask, Python 3
- **Database**: MySQL + SQLAlchemy ORM
- **Testing**: Postman, JSON
- **Others**: Raw SQL queries for analytics, RESTful routing

---

## 📦 How to Run Locally

1. Install dependencies (e.g. Flask, mysql-connector, SQLAlchemy)
2. Start MySQL and create a database: `sales_analytics_db`
3. Run `db_init.py` to populate tables and insert sample data
4. Run `app.py` and visit endpoints on `http://localhost:5000`

---

## 🎯 Purpose

This project was built to:

- Demonstrate real-world API development
- Practice business-focused SQL analytics
- Add freelance- and job-ready projects to portfolio
- Build toward roles like **Business Analyst**, **Data Engineer**, or **Freelance API Developer**

---

## 📬 Contact

Built by **Abhay Ugale**  
Available for freelance projects focused on data & web

---

## 📄 License

This project is licensed under the **MIT License**.  
You are free to use, modify, and distribute this project with attribution.

See [LICENSE](LICENSE) file for details.
