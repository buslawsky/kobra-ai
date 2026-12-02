SELECT category,AVG(price) AS average_price FROM product WHERE available=TRUE GROUP BY category ORDER BY average_price DESC;
