-- ============================================
-- ONLINE BOOKSTORE MANAGEMENT SYSTEM
-- Capstone: Filtering & Sorting Real Data
-- ============================================

CREATE TABLE authors (
  author_id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(100) NOT NULL,
  country VARCHAR(50),
  birth_year INT
);

CREATE TABLE books (
  book_id INT PRIMARY KEY AUTO_INCREMENT,
  title VARCHAR(150) NOT NULL,
  author_id INT NOT NULL,
  price DECIMAL(8, 2),
  rating DECIMAL(3, 2),
  stock INT,
  genre VARCHAR(50),
  published_year INT,
  FOREIGN KEY (author_id) REFERENCES authors(author_id)
);

CREATE TABLE customers (
  customer_id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(100),
  email VARCHAR(100),
  country VARCHAR(50),
  registration_date DATE,
  total_spent DECIMAL(10, 2) DEFAULT 0
);

CREATE TABLE orders (
  order_id INT PRIMARY KEY AUTO_INCREMENT,
  customer_id INT NOT NULL,
  book_id INT NOT NULL,
  quantity INT,
  order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  status ENUM('Pending', 'Shipped', 'Delivered'),
  FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
  FOREIGN KEY (book_id) REFERENCES books(book_id)
);

-- Sample Data
INSERT INTO authors VALUES 
(1, 'J.K. Rowling', 'UK', 1965),
(2, 'George Martin', 'USA', 1948),
(3, 'Tolkien', 'UK', 1892),
(4, 'Stephen King', 'USA', 1947);

INSERT INTO books VALUES
(1, 'Harry Potter', 1, 15.99, 4.8, 150, 'Fantasy', 1997),
(2, 'Game of Thrones', 2, 18.50, 4.6, 80, 'Fantasy', 1996),
(3, 'The Hobbit', 3, 12.99, 4.7, 200, 'Fantasy', 1937),
(4, 'The Shining', 4, 14.99, 4.5, 45, 'Horror', 1977),
(5, 'It', 4, 16.99, 4.4, 120, 'Horror', 1986);

INSERT INTO customers VALUES
(1, 'Alice Johnson', 'alice@email.com', 'USA', '2023-01-15', 450.50),
(2, 'Bob Smith', 'bob@email.com', 'UK', '2023-03-22', 280.75),
(3, 'Carol White', 'carol@email.com', 'Canada', '2023-06-10', 150.25),
(4, 'David Brown', 'david@email.com', 'USA', '2023-02-18', 890.00);

INSERT INTO orders VALUES
(1, 1, 1, 2, '2024-01-10 10:30:00', 'Delivered'),
(2, 2, 2, 1, '2024-01-12 14:20:00', 'Delivered'),
(3, 1, 3, 1, '2024-01-15 09:15:00', 'Shipped'),
(4, 3, 4, 2, '2024-01-20 16:45:00', 'Pending'),
(5, 4, 5, 3, '2024-01-22 11:30:00', 'Delivered'),
(6, 2, 1, 1, '2024-01-25 13:20:00', 'Shipped');

-- Create indexes for better performance
CREATE INDEX idx_books_rating ON books(rating DESC);
CREATE INDEX idx_orders_status ON orders(status);
CREATE INDEX idx_customers_country ON customers(country);

-- QUERY 1: Find bestselling books with high ratings, sorted by sales
SELECT 
  b.book_id,
  b.title,
  a.name AS author,
  b.price,
  b.rating,
  COUNT(o.order_id) AS times_sold,
  SUM(o.quantity) AS total_quantity,
  (b.price * SUM(o.quantity)) AS revenue
FROM books b
JOIN authors a ON b.author_id = a.author_id
LEFT JOIN orders o ON b.book_id = o.book_id
WHERE b.rating >= 4.5 AND b.stock > 50
GROUP BY b.book_id
ORDER BY total_quantity DESC, b.rating DESC;

-- QUERY 2: Filter customers by country and spending, show top spenders
SELECT 
  c.customer_id,
  c.name,
  c.country,
  c.registration_date,
  COUNT(o.order_id) AS total_orders,
  SUM(o.quantity) AS books_bought,
  c.total_spent,
  CASE 
    WHEN c.total_spent > 500 THEN 'Premium'
    WHEN c.total_spent > 200 THEN 'Gold'
    ELSE 'Silver'
  END AS membership_tier
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
WHERE c.country IN ('USA', 'UK', 'Canada')
GROUP BY c.customer_id
HAVING c.total_spent > 100
ORDER BY c.total_spent DESC, COUNT(o.order_id) DESC;

-- QUERY 3: Find books by genre with prices filtered and sorted
SELECT 
  b.book_id,
  b.title,
  a.name,
  b.genre,
  b.price,
  b.rating,
  b.stock,
  b.published_year,
  (SELECT COUNT(*) FROM orders WHERE book_id = b.book_id) AS purchase_count
FROM books b
JOIN authors a ON b.author_id = a.author_id
WHERE b.price BETWEEN 10 AND 20 
  AND b.genre IN ('Fantasy', 'Horror')
  AND b.stock > 0
ORDER BY b.rating DESC, b.price ASC;

-- QUERY 4: Orders analysis - filter by status and sort by recency
SELECT 
  o.order_id,
  c.name,
  c.country,
  b.title,
  o.quantity,
  (o.quantity * b.price) AS order_total,
  o.order_date,
  o.status,
  DATEDIFF(NOW(), o.order_date) AS days_ago
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
JOIN books b ON o.book_id = b.book_id
WHERE o.order_date >= DATE_SUB(NOW(), INTERVAL 30 DAY)
  AND o.status IN ('Delivered', 'Shipped')
ORDER BY o.order_date DESC, o.status ASC;

-- QUERY 5: Author performance - books and revenue by author
SELECT 
  a.author_id,
  a.name,
  a.country,
  COUNT(DISTINCT b.book_id) AS books_published,
  AVG(b.rating) AS avg_rating,
  SUM(o.quantity) AS total_copies_sold,
  ROUND(SUM(b.price * o.quantity), 2) AS total_revenue
FROM authors a
LEFT JOIN books b ON a.author_id = b.author_id
LEFT JOIN orders o ON b.book_id = o.book_id
GROUP BY a.author_id
HAVING COUNT(DISTINCT b.book_id) > 0
ORDER BY total_revenue DESC, avg_rating DESC;

-- Stored Procedure: Get books by price range and genre
DELIMITER //
CREATE PROCEDURE GetFilteredBooks(
  IN p_min_price DECIMAL(8,2),
  IN p_max_price DECIMAL(8,2),
  IN p_genre VARCHAR(50)
)
BEGIN
  SELECT 
    b.title,
    a.name AS author,
    b.price,
    b.rating,
    b.stock,
    b.published_year
  FROM books b
  JOIN authors a ON b.author_id = a.author_id
  WHERE b.price BETWEEN p_min_price AND p_max_price
    AND b.genre = p_genre
  ORDER BY b.rating DESC, b.price ASC;
END //
DELIMITER ;

-- ============================================
-- END OF CAPSTONE
-- ============================================