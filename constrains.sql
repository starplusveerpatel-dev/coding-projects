-- ============================================
-- SQL CONSTRAINTS PROJECT
-- Library Management System
-- ============================================

-- ============================================
-- 1. NOT NULL - Field must have a value
-- ============================================
CREATE TABLE authors (
    author_id   INT          PRIMARY KEY,
    author_name VARCHAR(100) NOT NULL,          -- Cannot be empty
    country     VARCHAR(50)  NOT NULL,          -- Cannot be empty
    birth_year  INT                             -- Optional field
);

-- ============================================
-- 2. PRIMARY KEY - Unique identifier for rows
-- ============================================
CREATE TABLE categories (
    category_id   INT         PRIMARY KEY,      -- Unique + Not Null auto
    category_name VARCHAR(50) NOT NULL,
    description   VARCHAR(200)
);

-- ============================================
-- 3. UNIQUE - No duplicate values allowed
-- ============================================
CREATE TABLE members (
    member_id    INT          PRIMARY KEY,
    member_name  VARCHAR(100) NOT NULL,
    email        VARCHAR(100) UNIQUE,           -- No two members same email
    phone        VARCHAR(15)  UNIQUE,           -- No two members same phone
    joined_date  DATE         NOT NULL
);

-- ============================================
-- 4. FOREIGN KEY - Links two tables together
-- ============================================
CREATE TABLE books (
    book_id     INT          PRIMARY KEY,
    title       VARCHAR(200) NOT NULL,
    isbn        VARCHAR(20)  UNIQUE,            -- Each book unique ISBN
    price       DECIMAL(8,2) NOT NULL,
    author_id   INT          NOT NULL,
    category_id INT,
    FOREIGN KEY (author_id)   REFERENCES authors(author_id),   -- Must exist in authors
    FOREIGN KEY (category_id) REFERENCES categories(category_id)
);

-- ============================================
-- 5. CHECK - Value must meet a condition
-- ============================================
CREATE TABLE inventory (
    inventory_id  INT  PRIMARY KEY,
    book_id       INT  NOT NULL,
    total_copies  INT  CHECK (total_copies >= 0),      -- No negative copies
    issued_copies INT  CHECK (issued_copies >= 0),     -- No negative issued
    rack_number   INT  CHECK (rack_number BETWEEN 1 AND 100),
    FOREIGN KEY (book_id) REFERENCES books(book_id)
);

-- ============================================
-- 6. DEFAULT - Auto fills value if none given
-- ============================================
CREATE TABLE issued_books (
    issue_id      INT      PRIMARY KEY,
    book_id       INT      NOT NULL,
    member_id     INT      NOT NULL,
    issue_date    DATE     DEFAULT (CURRENT_DATE),     -- Today by default
    return_date   DATE     DEFAULT (CURRENT_DATE + 14),-- 14 days from today
    status        VARCHAR(20) DEFAULT 'Issued',        -- Default status
    fine_amount   DECIMAL(6,2) DEFAULT 0.00,           -- Default fine = 0
    FOREIGN KEY (book_id)   REFERENCES books(book_id),
    FOREIGN KEY (member_id) REFERENCES members(member_id)
);

-- ============================================
-- 7. COMPOSITE PRIMARY KEY - Two columns as PK
-- ============================================
CREATE TABLE book_reviews (
    member_id   INT,
    book_id     INT,
    rating      INT     CHECK (rating BETWEEN 1 AND 5),
    review_text VARCHAR(500),
    review_date DATE    DEFAULT (CURRENT_DATE),
    PRIMARY KEY (member_id, book_id),                  -- Together they are unique
    FOREIGN KEY (member_id) REFERENCES members(member_id),
    FOREIGN KEY (book_id)   REFERENCES books(book_id)
);

-- ============================================
-- Insert Valid Data
-- ============================================
INSERT INTO authors VALUES (1, 'George Orwell',  'UK',  1903);
INSERT INTO authors VALUES (2, 'J.K. Rowling',   'UK',  1965);
INSERT INTO authors VALUES (3, 'Mark Twain',      'USA', 1835);

INSERT INTO categories VALUES (1, 'Fiction',     'Fictional stories');
INSERT INTO categories VALUES (2, 'Classic',     'Timeless classic books');
INSERT INTO categories VALUES (3, 'Fantasy',     'Magic and fantasy world');

INSERT INTO members VALUES (1, 'Alice',  'alice@mail.com', '9990001111', '2024-01-10');
INSERT INTO members VALUES (2, 'Bob',    'bob@mail.com',   '9990002222', '2024-02-15');
INSERT INTO members VALUES (3, 'Carol',  'carol@mail.com', '9990003333', '2024-03-20');

INSERT INTO books VALUES (1, '1984',            '978-0451524935', 299.99, 1, 1);
INSERT INTO books VALUES (2, 'Harry Potter',    '978-0439708180', 399.99, 2, 3);
INSERT INTO books VALUES (3, 'Tom Sawyer',      '978-0143039563', 199.99, 3, 2);

INSERT INTO inventory VALUES (1, 1, 5, 2, 10);
INSERT INTO inventory VALUES (2, 2, 8, 5, 20);
INSERT INTO inventory VALUES (3, 3, 3, 1, 15);

INSERT INTO issued_books VALUES (1, 1, 1, '2024-06-01', '2024-06-15', 'Issued',   0.00);
INSERT INTO issued_books VALUES (2, 2, 2, '2024-06-05', '2024-06-19', 'Returned', 0.00);
INSERT INTO issued_books VALUES (3, 3, 3, '2024-06-10', '2024-06-24', 'Issued',   50.00);

INSERT INTO book_reviews VALUES (1, 1, 5, 'Amazing book!',       '2024-06-16');
INSERT INTO book_reviews VALUES (2, 2, 4, 'Loved it!',           '2024-06-20');
INSERT INTO book_reviews VALUES (3, 3, 3, 'Decent read.',        '2024-06-25');

-- ============================================
-- Constraint Violation Examples (Will FAIL)
-- ============================================

-- FAIL: NOT NULL violated
-- INSERT INTO authors VALUES (4, NULL, 'USA', 1990);

-- FAIL: UNIQUE violated (duplicate email)
-- INSERT INTO members VALUES (4, 'Dave', 'alice@mail.com', '9990004444', '2024-04-01');

-- FAIL: FOREIGN KEY violated (author 99 doesn't exist)
-- INSERT INTO books VALUES (4, 'Unknown', '000-000', 100, 99, 1);

-- FAIL: CHECK violated (negative copies)
-- INSERT INTO inventory VALUES (4, 1, -5, 0, 10);

-- FAIL: CHECK violated (rating out of range)
-- INSERT INTO book_reviews VALUES (1, 2, 9, 'Out of range!', '2024-07-01');

-- FAIL: COMPOSITE PK violated (same member + book again)
-- INSERT INTO book_reviews VALUES (1, 1, 3, 'Duplicate review', '2024-07-01');

-- ============================================
-- Verify Data
-- ============================================
SELECT b.title, a.author_name, c.category_name, i.total_copies
FROM books b
JOIN authors    a ON b.author_id   = a.author_id
JOIN categories c ON b.category_id = c.category_id
JOIN inventory  i ON b.book_id     = i.book_id;

SELECT m.member_name, b.title, ib.issue_date, ib.return_date, ib.status, ib.fine_amount
FROM issued_books ib
JOIN members m ON ib.member_id = m.member_id
JOIN books   b ON ib.book_id   = b.book_id;