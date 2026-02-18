📌 Project Overview

The Inventory Management System is a web-based application built using Python, Streamlit, and Pandas.
It allows users to efficiently manage product inventory through interactive CRUD operations and real-time stock updates.

This project simulates a small business inventory tracking system and demonstrates practical implementation of data handling and business logic.

🚀 Features

➕ Add New Product

❌ Remove Existing Product

🔍 Search Product by Name

🔄 Update Product Stock

📋 View Complete Inventory

💰 Calculate Total Inventory Value

📁 CSV-based Data Storage

🛠️ Technologies Used

Python

Streamlit

Pandas

CSV File Handling

📂 Project Structure
inventory-management-system/
│
├── app.py
├── inventory.csv
├── requirements.txt
└── README.md

📊 Business Logic Implementation

Each product record contains:

Product ID

Product Name

Category

Price

Quantity

The system dynamically calculates:

Total Inventory Value = Price × Quantity

Inventory updates reflect immediately after stock modification.

▶️ How to Run the Project Locally

1️⃣ Clone the Repository
git clone https://github.com/thejashwini1234/inventory-management-system.git

cd inventory-management-system

2️⃣ Install Required Libraries
pip install -r requirements.txt

3️⃣ Run the Application
streamlit run app.py


The application will open at:

http://localhost:8501
