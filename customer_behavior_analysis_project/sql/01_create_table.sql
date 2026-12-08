-- PostgreSQL setup
-- Create the database in pgAdmin/psql, then connect to it before running this file.
DROP TABLE IF EXISTS customer_transactions;

CREATE TABLE customer_transactions (
    customer_id BIGINT PRIMARY KEY,
    age INTEGER,
    gender VARCHAR(20),
    country VARCHAR(100),
    annual_income NUMERIC(12,2),
    spending_score INTEGER,
    num_purchases INTEGER,
    avg_purchase_value NUMERIC(12,2),
    membership_years INTEGER,
    website_visits_per_month INTEGER,
    cart_abandon_rate NUMERIC(5,4),
    churned INTEGER CHECK (churned IN (0,1)),
    feedback_text TEXT,
    last_purchase_date DATE
);

-- Import data/customer_transactions.csv using pgAdmin Import/Export
-- or psql \copy customer_transactions FROM '.../Customer_Transactions.csv'
-- WITH (FORMAT csv, HEADER true);
