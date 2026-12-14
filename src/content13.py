PGREF = {
"A13-1":"SELECT DATE_TRUNC('month', order_date::date) AS month, COUNT(*) AS orders FROM orders GROUP BY 1 ORDER BY 1",
"A13-2":"SELECT id, (check_in::date - booked_on::date) AS days_ahead FROM bookings ORDER BY id",
"A13-3":"SELECT id, UPPER(LEFT(name, 1)) || LOWER(SUBSTRING(name FROM 2)) AS display_name FROM customers WHERE city ILIKE 'aus%' ORDER BY id",
"A13-4":"SELECT name, salary FROM employees ORDER BY salary DESC, name LIMIT 3 OFFSET 2",
"A13-5":"SELECT dept_id, name, salary FROM (SELECT dept_id, name, salary, ROW_NUMBER() OVER (PARTITION BY dept_id ORDER BY salary DESC, name) AS rn FROM employees) t WHERE rn = 1 ORDER BY dept_id",
"A13-6":"SELECT dept_id, STRING_AGG(name, ', ' ORDER BY name) AS names, COUNT(*) FILTER (WHERE salary >= 80000) AS high_paid FROM employees GROUP BY dept_id ORDER BY dept_id",
"A13-7":"SELECT id, name, COALESCE(referee_id, 0) AS ref, CASE WHEN city = 'Austin' THEN 'local' ELSE 'remote' END AS kind FROM customers ORDER BY id",
"A13-8":"SELECT name, LENGTH(name) AS name_len, COALESCE(manager_id, -1) AS mgr FROM employees ORDER BY salary DESC, name LIMIT 3",
"A13-9":"SELECT EXTRACT(MONTH FROM order_date::date)::int AS m, COUNT(*) AS orders FROM orders GROUP BY 1 ORDER BY 1",
"A13-10":"SELECT name, ROUND(salary::numeric / 12, 2) AS monthly FROM employees ORDER BY id",
"A13-11":"SELECT order_id, (order_date::date + 7) AS due FROM orders ORDER BY order_id",
"A13-12":"SELECT n, n * n AS square FROM generate_series(1, 5) AS n",
}

from content13b import PGREF2
PGREF.update(PGREF2)
