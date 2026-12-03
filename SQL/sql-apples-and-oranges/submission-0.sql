-- Write your query below
SELECT a.sale_date, (a.sold_num - o.sold_num) as diff
FROM sales a
LEFT JOIN sales o ON a.sale_date = o.sale_date
WHERE a.fruit = 'apples' AND o.fruit = 'oranges';
