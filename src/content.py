"""Content for the interview prep app. Add a question = add one dict to QUESTIONS."""

def T(cols, rows, note=""):
    return {"cols": [{"name": n, "type": t} for n, t in cols], "rows": rows, "note": note}

TABLES = {
    "customers": T([("id", "INTEGER"), ("name", "TEXT"), ("city", "TEXT"), ("referee_id", "INTEGER")], [
        [1, "Will", "Austin", None], [2, "Jane", "Boston", None], [3, "Alex", "Austin", 2], [4, "Bill", "Chicago", None],
        [5, "Zack", "Boston", 1], [6, "Mark", "Chicago", 2], [7, "Nina", "Denver", 3], [8, "Omar", "Denver", 2]]),
    "orders": T([("order_id", "INTEGER"), ("customer_id", "INTEGER"), ("product_id", "INTEGER"), ("qty", "INTEGER"),
                 ("order_date", "TEXT"), ("status", "TEXT")], [
        [1, 1, 101, 2, "2024-01-05", "done"], [2, 1, 102, 1, "2024-02-10", "done"], [3, 3, 101, 1, "2024-01-20", "cancelled"],
        [4, 3, 103, 5, "2024-03-02", "done"], [5, 4, 102, 2, "2024-03-15", "done"], [6, 5, 101, 1, "2024-02-01", "done"],
        [7, 5, 103, 3, "2024-03-20", "done"], [8, 6, 104, 1, "2024-03-22", "done"], [9, 6, 104, 2, "2024-03-25", "done"],
        [10, 2, 102, 1, "2024-02-14", "cancelled"]]),
    "products": T([("product_id", "INTEGER"), ("category", "TEXT"), ("price", "REAL")], [
        [101, "Books", 20.0], [102, "Toys", 15.0], [103, "Books", 30.0], [104, "Games", 50.0]]),
    "shipments": T([("order_id", "INTEGER"), ("ship_seq", "INTEGER")], [
        [1, 1], [1, 2], [4, 1], [4, 2], [4, 3], [8, 1]], "Orders can ship in several parts, so one order can have many rows here."),
    "employees": T([("id", "INTEGER"), ("name", "TEXT"), ("salary", "INTEGER"), ("dept_id", "INTEGER"), ("manager_id", "INTEGER")], [
        [1, "Joe", 70000, 1, 3], [2, "Henry", 80000, 2, 4], [3, "Sam", 60000, 2, None], [4, "Max", 90000, 1, None],
        [5, "Janet", 69000, 1, 4], [6, "Randy", 85000, 1, 4], [7, "Will", 90000, 1, 4], [8, "Ana", 65000, 2, 3]]),
    "departments": T([("id", "INTEGER"), ("name", "TEXT")], [[1, "IT"], [2, "Sales"], [3, "HR"]], "HR has no employees."),
    "person": T([("id", "INTEGER"), ("email", "TEXT")], [
        [1, "a@x.com"], [2, "b@x.com"], [3, "a@x.com"], [4, "c@x.com"], [5, "b@x.com"], [6, "a@x.com"]]),
    "weather": T([("id", "INTEGER"), ("record_date", "TEXT"), ("temp", "INTEGER")], [
        [1, "2024-01-01", 10], [2, "2024-01-02", 25], [3, "2024-01-03", 20], [4, "2024-01-04", 30],
        [5, "2024-01-05", 28], [6, "2024-01-06", 35], [7, "2024-01-08", 40], [8, "2024-01-09", 38]],
        "2024-01-07 is missing on purpose."),
    "logs": T([("id", "INTEGER"), ("num", "INTEGER")], [[1, 1], [2, 1], [3, 1], [4, 2], [5, 1], [6, 2], [7, 2], [8, 2], [9, 3]]),
    "events": T([("user_id", "INTEGER"), ("step", "TEXT")], [
        [1, "visit"], [1, "cart"], [1, "purchase"], [2, "visit"], [2, "cart"], [3, "visit"],
        [4, "visit"], [4, "cart"], [4, "purchase"], [5, "visit"], [6, "visit"], [6, "cart"]]),
    "daily_sales": T([("sale_date", "TEXT"), ("amount", "INTEGER")], [
        ["2024-03-01", 100], ["2024-03-02", 50], ["2024-03-05", 80], ["2024-03-06", 20]], "3 March and 4 March are missing."),
    "activity": T([("player_id", "INTEGER"), ("event_date", "TEXT"), ("games", "INTEGER")], [
        [1, "2024-03-01", 5], [1, "2024-03-02", 6], [2, "2024-03-01", 3], [2, "2024-03-03", 2],
        [3, "2024-03-01", 1], [3, "2024-03-02", 4], [4, "2024-03-02", 2], [4, "2024-03-04", 1]]),
    "signups": T([("id", "INTEGER"), ("email", "TEXT")], [[1, "amy@gmail.com"], [2, "raj@gmail.com"], [3, "li@outlook.com"], [4, "sam@yahoo.com"], [5, "tia@gmail.com"], [6, "joe@outlook.com"]]),
    "plan_changes": T([("user_id", "INTEGER"), ("changed_at", "TEXT"), ("plan", "TEXT")], [
        [1, "2024-01-05", "free"], [1, "2024-02-10", "pro"], [2, "2024-01-20", "free"], [3, "2024-01-02", "free"],
        [3, "2024-03-01", "team"], [3, "2024-02-15", "pro"], [2, "2024-03-05", "pro"]], "Rows are not in date order."),
    "logins": T([("user_id", "INTEGER"), ("login_date", "TEXT")], [
        [1, "2024-03-01"], [1, "2024-03-02"], [1, "2024-03-03"], [1, "2024-03-05"], [1, "2024-03-06"],
        [2, "2024-03-01"], [2, "2024-03-03"], [2, "2024-03-04"], [2, "2024-03-05"], [2, "2024-03-06"], [2, "2024-03-07"]]),
    "monthly_rev": T([("month", "TEXT"), ("revenue", "INTEGER")], [["2024-01", 1000], ["2024-02", 1200], ["2024-03", 900], ["2024-04", 900]]),
    "stamps": T([("id", "INTEGER"), ("ts", "TEXT")], [[1, "2024-03-30 09:00:00"], [2, "2024-03-31 00:00:00"], [3, "2024-03-31 10:30:00"], [4, "2024-04-01 08:00:00"]], "Timestamps include a time of day."),
    # Part O hand-sized tables
    "a": T([("k", "INTEGER"), ("x", "INTEGER")], [[1, 10], [2, 20], [2, 25], [3, 30], [None, 40]], "Table A. Note the duplicate key 2 and the NULL key."),
    "b": T([("k", "INTEGER"), ("y", "INTEGER")], [[2, 200], [3, 300], [3, 350], [4, 400], [None, 500]], "Table B. Note the duplicate key 3 and the NULL key."),
    "s": T([("user_id", "INTEGER"), ("score", "INTEGER")], [[1, 100], [2, 100], [3, 90], [4, 80]], "Two users tie at the top."),
    "r": T([("id", "INTEGER"), ("grp", "TEXT"), ("amt", "INTEGER")], [[1, "A", 10], [2, "A", 10], [3, "A", 20]], "Two rows have the same amt."),
}

# Topics: id -> (part, title, syllabus question count, concepts, gotchas)
TOPICS = {
 "A1": ("A", "Selecting and cleaning", 3,
        ["Boolean masks: df[(cond1) & (cond2)] needs brackets and & | ~, not and/or/not.",
         "isna()/fillna()/dropna(subset=) in pandas match IS NULL/COALESCE in SQL.",
         "drop_duplicates(subset, keep) is the pandas twin of GROUP BY + MIN(id) or ROW_NUMBER()."],
        ["col != 2 is False for NaN and NULL. NULL-safe filters need an explicit isna() / IS NULL.",
         "NaN != NaN. Never test equality to NaN; use isna().",
         "Chained assignment (df[mask]['c'] = 1) may not change df. Use df.loc[mask, 'c'] = 1."]),
 "A2": ("A", "Strings, regex and binning", 4,
        ["The .str accessor mirrors SQL LIKE, SUBSTR, LENGTH, INSTR.", "pd.cut(bins, labels) is a CASE WHEN on ranges.", "value_counts() is GROUP BY + COUNT(*) sorted descending."],
        ["str.contains uses regex by default; pass regex=False for literal text.", "pd.cut bins are right-inclusive by default: (a, b].", "LIKE is case-insensitive for ASCII in SQLite but case-sensitive in many other databases."]),
 "A3": ("A", "Dates", 4,
        ["pd.to_datetime then use .dt.year, .dt.month, .dt.dayofweek.", "In SQLite use date(), julianday(), strftime(). Day difference = julianday(a) - julianday(b).", "Compare with the previous calendar day, not the previous row (rows can skip days)."],
        ["Comparing the previous row with shift(1) is wrong when dates are missing.", "Time zones and NULL timestamps change day boundaries. Normalise first.", "Date strings in ISO format (YYYY-MM-DD) sort correctly as text."]),
 "A4": ("A", "Group by and aggregation", 6,
        ["groupby().agg(name=('col','fn')) is named aggregation; as_index=False keeps keys as columns.", "size() counts rows, count() counts non-null values, nunique() counts distinct non-null values.", "transform() returns one value per original row (like a window function); agg() returns one per group."],
        ["groupby drops NaN keys by default. Use dropna=False to keep them.", "WHERE filters rows before grouping, HAVING filters groups after.", "A category with zero rows will not appear in a GROUP BY. Use a reference list and LEFT JOIN, or reindex."]),
 "A5": ("A", "Joins and multi-table", 7,
        ["merge(how='inner'|'left'|'right'|'outer', on=, left_on=, right_on=, suffixes=).", "Anti-join: LEFT JOIN ... WHERE right.key IS NULL, or merge(indicator=True).", "Self join: merge a table with itself using suffixes."],
        ["Duplicate keys multiply rows: 2 matches x 3 matches = 6 rows. Check row counts after every join.", "Aggregate the many-side before joining, or totals get inflated (fan-out).", "Key dtype mismatch (int vs str) silently produces zero matches."]),
 "A6": ("A", "Ranking and windows", 6,
        ["ROW_NUMBER gives unique ranks, RANK leaves gaps after ties, DENSE_RANK has no gaps.", "pandas: groupby().rank(method='dense'|'min'|'first'), cumsum, shift, diff, rolling.", "Top-N per group: rank inside a window, then filter rank <= N."],
        ["ROW_NUMBER with ties is non-deterministic unless you add a tie-break column.", "Window functions run after WHERE; filter on them in an outer query or CTE.", "Default frame with ORDER BY is RANGE, which treats ties as one group."]),
 "A7": ("A", "Reshaping", 3,
        ["pivot_table(index, columns, values, aggfunc) = SUM(CASE WHEN ...) per column.", "melt turns columns into rows (UNION ALL in SQL).", "explode, stack, unstack, crosstab."],
        ["pivot fails on duplicate index/column pairs; pivot_table aggregates them.", "Missing combinations become NaN; use fill_value=0.", "SQLite has no PIVOT; use conditional aggregation."]),
 "A8": ("A", "Business metrics", 9,
        ["Define the metric first: numerator, denominator, grain.", "Retention: users active on day N after their first day / users in the cohort.", "Cohort month = first purchase month; pivot cohort x months since."],
        ["Divide-by-zero: guard with NULLIF or a filter.", "Percent vs ratio: state which you return.", "Be explicit about the first day: day 0 or day 1."]),
 "A9": ("A", "NumPy and speed", 1,
        ["Vectorised column maths beats apply(axis=1) by 10-100x.", "np.where(cond, a, b) = CASE WHEN.", "Broadcasting aligns shapes without loops."],
        ["apply(axis=1) runs Python once per row.", "Boolean arrays can be summed: True counts as 1.", "Beware int overflow in small dtypes."]),
 "A10": ("A", "Product and analytics patterns", 9,
        ["Median: pandas median(); SQL ROW_NUMBER trick picks the middle row(s).", "Funnel: count distinct users per step, divide by the first step.", "Fill missing dates: build a date spine (WITH RECURSIVE or date_range) and LEFT JOIN."],
        ["Count distinct users, not rows, in funnels.", "A date spine must cover the whole range or zero days vanish.", "Integer division in SQL: use 100.0 * a / b."]),
 "O1": ("O", "Join outputs", 8,
        ["INNER keeps matches only; LEFT keeps all left rows; FULL keeps all rows from both.", "Row count per key = left matches x right matches.", "A WHERE condition on the right table after a LEFT JOIN turns it into an INNER JOIN."],
        ["NULL never equals NULL in SQL joins. pandas merge DOES match NaN with NaN by default.", "NOT IN with a NULL in the list returns no rows. Use NOT EXISTS.", "Filter in ON to keep unmatched left rows; filter in WHERE to remove them."]),
 "O2": ("O", "COUNT and aggregates", 6,
        ["COUNT(*) counts rows. COUNT(col) counts non-NULL values. COUNT(DISTINCT col) counts unique non-NULL values.", "SUM, AVG, MIN, MAX skip NULLs.", "AVG(col) differs from AVG(COALESCE(col,0))."],
        ["SUM of zero rows is NULL in SQL, 0 in pandas.", "After a LEFT JOIN, COUNT(*) counts unmatched rows too; COUNT(right_col) does not.", "GROUP BY puts all NULLs in one group."]),
 "O3": ("O", "Ranking on ties", 2,
        ["ROW_NUMBER: 1,2,3,4. RANK: 1,1,3,4. DENSE_RANK: 1,1,2,3.", "Running SUM with ORDER BY uses RANGE: tied rows get the same total.", "ROWS frame accumulates row by row."],
        ["Add a unique tie-break to ORDER BY for stable results.", "RANGE vs ROWS only differs when the ORDER BY has ties.", "Name the frame explicitly in interviews."]),
 "O4": ("O", "Expression and operator gotchas", 4,
        ["NULL in arithmetic or comparison gives NULL (unknown), not false.", "Integer / integer is integer division in SQLite; use 100.0 * a / b.", "CASE without a matching branch and no ELSE returns NULL."],
        ["NULL = NULL is NULL, so use IS NULL.", "BETWEEN is inclusive, but a date string like '2024-03-31' sorts BEFORE '2024-03-31 10:30:00'.", "SQL ROUND rounds half away from zero; Python round() rounds half to even."]),
 "B1": ("B", "Hashing", 5,
        ["dict/set give O(1) average lookup. Counter and defaultdict save boilerplate.", "Store 'what I have seen' to avoid a second loop (Two Sum).", "Use a sorted tuple or character-count tuple as a dict key to group items."],
        ["Lists are unhashable; convert to tuple.", "Dict order is insertion order; do not rely on sorted order.", "Worst-case hash collisions are O(n) but rare."]),
 "B2": ("B", "Arrays, strings, windows", 7,
        ["Two pointers for sorted data or in-place edits.", "Sliding window: grow right, shrink left while invalid.", "Prefix sums turn range sums into subtractions."],
        ["Off-by-one at window edges.", "Slicing copies: s[i:j] is O(j-i).", "Track the best answer when you update, not at the end."]),
 "B3": ("B", "Sorting, searching, heaps", 4,
        ["Timsort is O(n log n), stable; sorted(key=...) is idiomatic.", "heapq is a min-heap; push negatives for a max-heap.", "bisect gives binary search on sorted lists."],
        ["Kth largest with a heap of size k is O(n log k).", "sort() sorts in place and returns None.", "Binary search: decide the loop invariant first."]),
 "B4": ("B", "Stacks and queues", 3,
        ["list.append/pop is a stack; collections.deque is a queue.", "Monotonic stack finds next greater element in O(n).", "Matching brackets = stack."],
        ["list.pop(0) is O(n); use deque.popleft().", "Empty-stack checks before pop.", "Store indices, not values, when you need distances."]),
 "B5": ("B", "Linked lists, trees, graphs", 5,
        ["BFS with deque handles level order and shortest path in unweighted graphs.", "DFS via recursion or an explicit stack.", "Fast/slow pointers detect cycles."],
        ["Mark visited before enqueueing, not after.", "Python recursion limit is ~1000.", "Handle the empty tree/list."]),
 "B6": ("B", "Recursion and DP", 4,
        ["Define the state, the transition and the base case.", "functools.lru_cache memoises recursion.", "Bottom-up table avoids deep recursion."],
        ["Mutable default arguments.", "Copy the path before appending in backtracking.", "Check base cases for empty input."]),
 "C1": ("C", "Statistics and experiments", 6,
        ["Bootstrap: resample with replacement, compute the statistic, take percentiles.", "Two-proportion z-test uses the pooled proportion for the standard error.", "p-value = probability of a result at least this extreme if H0 is true."],
        ["A p-value is not the probability that H0 is true.", "Fix the sample size before the test; peeking inflates false positives.", "Statistical vs practical significance."]),
 "C2": ("C", "Model metrics", 3,
        ["Precision = TP/(TP+FP). Recall = TP/(TP+FN). F1 = harmonic mean.", "Choose the threshold from the cost of FP vs FN.", "RMSE punishes big errors more than MAE."],
        ["Accuracy misleads on imbalanced data.", "Guard zero division when there are no positive predictions.", "ROC-AUC can look good on imbalanced data; check PR-AUC."]),
 "C3": ("C", "Models from scratch (stretch)", 3,
        ["Linear regression: normal equation (X^T X)^-1 X^T y or gradient descent.", "Logistic regression: sigmoid + log loss gradient.", "k-means: assign to nearest centre, recompute centres, repeat."],
        ["Scale features before gradient descent.", "k-means depends on initial centres.", "Do not invert singular matrices; use lstsq."]),
 "C4": ("C", "Feature engineering", 2,
        ["Fit scalers/encoders/imputers on train only, then transform test.", "Use time-based splits for time series.", "Group-wise imputation: fit group medians on train."],
        ["Fitting on all data leaks test information.", "Unseen categories at test time.", "Target encoding needs out-of-fold fitting."]),
 "C5": ("C", "EDA case", 3,
        ["Start with shape, dtypes, missing values, duplicates.", "Segment before concluding: by time, geography, channel.", "State insights as 'so what' with a number."],
        ["Simpson's paradox: totals can hide segment trends.", "Correlation is not causation.", "Outliers: investigate before removing."]),
 "C7": ("C", "Probability and simulation", 4,
        ["Simulate with a seeded generator, then compare with the exact answer.", "Bayes: P(D|+) = P(+|D)P(D) / [P(+|D)P(D) + P(+|not D)P(not D)].", "Conditional probability = count(A and B) / count(A)."],
        ["Low prevalence makes false positives dominate.", "Simulation error shrinks like 1/sqrt(n).", "State the sample space before counting."]),
 "C6": ("C", "Must-know DS concepts in code", 8,
        ["Always compare against a dummy baseline.", "Cross-validation gives a score and a spread.", "Regularisation trades variance for bias."],
        ["Leakage: features that use the future or the label.", "Class imbalance: use class weights or resampling, and report precision/recall.", "Feature importance is not causal."]),
}

def Q(**k):
    return k

QUESTIONS = [
# ---------------- Part A ----------------
Q(id="A1-1", part="A", topic="A1", title="Customers not referred by customer 2", level="M", prio="P1", src="LC 584 (adapted)",
  prompt="Return the names of customers who were NOT referred by the customer with id 2. A customer with no referee must be included.",
  context="Typical first-screen NULL trap. Interviewers want to see that you know `<> 2` drops NULL rows.",
  hints=["What does `referee_id <> 2` return when referee_id is NULL?", "pandas: NaN != 2 is True, but SQL NULL <> 2 is unknown."],
  tables=["customers"], ordered=False,
  sql="SELECT name FROM customers WHERE referee_id IS NULL OR referee_id <> 2",
  pandas="result = customers[customers.referee_id.isna() | (customers.referee_id != 2)][['name']]",
  explain="In SQL, `referee_id <> 2` is unknown for NULL, so those rows disappear. Add `OR referee_id IS NULL`. pandas treats NaN != 2 as True, so the same filter happens to work, but be explicit with isna() for readability.",
  starter_sql="SELECT ...\nFROM customers\nWHERE ...", starter_pandas="# tables are DataFrames: customers\nresult = ..."),
Q(id="A1-2", part="A", topic="A1", title="Duplicate emails with counts", level="M", prio="P1", src="SS (adapted)",
  prompt="List every email that appears more than once in `person`, with the number of times it appears (`email`, `cnt`).",
  context="Frequency tables are the base of every data-quality check.", hints=["GROUP BY then HAVING.", "size() vs count()."],
  tables=["person"], ordered=False,
  sql="SELECT email, COUNT(*) AS cnt FROM person GROUP BY email HAVING COUNT(*) > 1",
  pandas="g = person.groupby('email').size().reset_index(name='cnt')\nresult = g[g.cnt > 1]",
  explain="Filter groups with HAVING (SQL) or a boolean mask after groupby (pandas). Use size() to count rows including NaN values in other columns.",
  starter_sql="SELECT email, ...\nFROM person\n...", starter_pandas="result = ..."),
Q(id="A1-3", part="A", topic="A1", title="Remove duplicate emails, keep the smallest id", level="M", prio="P1", src="LC 196 (adapted)",
  prompt="Return the rows of `person` that remain after deleting duplicate emails and keeping the row with the smallest id (`id`, `email`).",
  context="In an interview you often 'select what remains' instead of running a DELETE.", hints=["Which id do you keep per email?", "sort_values + drop_duplicates(keep='first')"],
  tables=["person"], ordered=False,
  sql="SELECT id, email FROM person WHERE id IN (SELECT MIN(id) FROM person GROUP BY email)",
  pandas="result = person.sort_values('id').drop_duplicates('email', keep='first')[['id', 'email']]",
  explain="SQL: keep MIN(id) per email. The matching DELETE is `DELETE FROM person WHERE id NOT IN (SELECT MIN(id) FROM person GROUP BY email)`. pandas: sort first, because drop_duplicates keeps the first row it sees.",
  starter_sql="SELECT id, email\nFROM person\nWHERE ...", starter_pandas="result = ..."),
Q(id="A3-1", part="A", topic="A3", title="Warmer than the previous calendar day", level="M", prio="P1", src="LC 197 (adapted)",
  prompt="Return the `id` of every weather record whose temperature is higher than the previous CALENDAR day. Note that 2024-01-07 is missing.",
  context="Tests whether you compare the previous row (wrong) or the previous date (right).", hints=["Self join on date difference = 1.", "pandas: shift the dates by one day, then merge."],
  tables=["weather"], ordered=False,
  sql="SELECT w.id FROM weather w JOIN weather p ON julianday(w.record_date) - julianday(p.record_date) = 1 WHERE w.temp > p.temp",
  pandas="w = weather.copy()\nw['record_date'] = pd.to_datetime(w['record_date'])\np = w.assign(record_date=w['record_date'] + pd.Timedelta(days=1))\nm = w.merge(p, on='record_date', suffixes=('', '_prev'))\nresult = m[m.temp > m.temp_prev][['id']]",
  explain="Join each day to the day before it. Id 7 (2024-01-08) has no 2024-01-07 row, so it is not compared. Using LAG/shift would wrongly compare 01-08 with 01-06.",
  starter_sql="SELECT w.id\nFROM weather w\nJOIN weather p ON ...", starter_pandas="result = ..."),
Q(id="A4-1", part="A", topic="A4", title="Highest salary per department (keep ties)", level="M", prio="P1", src="LC 184 (adapted)",
  prompt="For each department return the employees who earn the department's highest salary. Return `department`, `employee`, `salary`. Keep all tied employees.",
  context="Classic group-wise max with ties. Interviewers check for a correlated subquery or transform('max').", hints=["Compare salary with the max of its department.", "groupby().transform('max') keeps row alignment."],
  tables=["employees", "departments"], ordered=False,
  sql="SELECT d.name AS department, e.name AS employee, e.salary FROM employees e JOIN departments d ON e.dept_id = d.id WHERE e.salary = (SELECT MAX(salary) FROM employees WHERE dept_id = e.dept_id)",
  pandas="m = employees.merge(departments, left_on='dept_id', right_on='id', suffixes=('', '_d'))\nm['mx'] = m.groupby('dept_id')['salary'].transform('max')\nresult = m[m.salary == m.mx][['name_d', 'name', 'salary']].rename(columns={'name_d': 'department', 'name': 'employee'})",
  explain="Using idxmax or LIMIT 1 would drop the tie (Max and Will both earn 90000). transform('max') broadcasts the group max to every row so you can filter by equality.",
  starter_sql="SELECT d.name AS department, e.name AS employee, e.salary\nFROM employees e\nJOIN departments d ON ...\nWHERE ...", starter_pandas="result = ..."),
Q(id="A4-2", part="A", topic="A4", title="Salary categories including empty ones", level="M", prio="P1", src="LC 1907 (adapted)",
  prompt="Count employees per category: Low (< 65000), Average (65000 to 89999), High (90000 to 99999), Elite (100000 or more). Return `category`, `cnt`. Categories with zero employees must still appear.",
  context="The trap is the zero-count group, which GROUP BY alone will not return.", hints=["Build each category as its own SELECT and UNION ALL.", "pd.cut + value_counts keeps empty categories."],
  tables=["employees"], ordered=False,
  sql="SELECT 'Low' AS category, COUNT(*) AS cnt FROM employees WHERE salary < 65000 UNION ALL SELECT 'Average', COUNT(*) FROM employees WHERE salary BETWEEN 65000 AND 89999 UNION ALL SELECT 'High', COUNT(*) FROM employees WHERE salary BETWEEN 90000 AND 99999 UNION ALL SELECT 'Elite', COUNT(*) FROM employees WHERE salary >= 100000",
  pandas="labels = ['Low', 'Average', 'High', 'Elite']\nc = pd.cut(employees.salary, bins=[-1, 64999, 89999, 99999, float('inf')], labels=labels)\nresult = c.value_counts().reindex(labels).rename_axis('category').reset_index(name='cnt')",
  explain="Each SELECT returns exactly one row even when the count is 0. In pandas, a categorical from pd.cut keeps empty bins, and reindex(labels) fixes the order.",
  starter_sql="SELECT 'Low' AS category, COUNT(*) AS cnt FROM employees WHERE ...\nUNION ALL\n...", starter_pandas="labels = ['Low', 'Average', 'High', 'Elite']\nresult = ..."),
Q(id="A5-1", part="A", topic="A5", title="Customers who never ordered", level="M", prio="P1", src="LC 183 (adapted)",
  prompt="Return the names of customers who have no orders at all (any status).",
  context="Anti-join: the most common join question. Know three ways to write it.", hints=["LEFT JOIN and keep rows where the right key is NULL.", "merge(indicator=True) or ~isin()."],
  tables=["customers", "orders"], ordered=False,
  sql="SELECT c.name FROM customers c LEFT JOIN orders o ON o.customer_id = c.id WHERE o.order_id IS NULL",
  pandas="m = customers.merge(orders, left_on='id', right_on='customer_id', how='left', indicator=True)\nresult = m[m['_merge'] == 'left_only'][['name']]",
  explain="Jane has only a cancelled order, so she HAS an order and is not returned. NOT IN is risky if orders.customer_id contains NULL; NOT EXISTS and the LEFT JOIN form are safe.",
  starter_sql="SELECT c.name\nFROM customers c\nLEFT JOIN orders o ON ...\nWHERE ...", starter_pandas="result = ..."),
Q(id="A5-2", part="A", topic="A5", title="Employees earning more than their manager", level="M", prio="P1", src="LC 181 (adapted)",
  prompt="Return the names of employees who earn more than their manager.", context="Self join: the table plays two roles.",
  hints=["Join employees to employees on manager_id = id.", "Use suffixes in pandas."],
  tables=["employees"], ordered=False,
  sql="SELECT e.name FROM employees e JOIN employees m ON e.manager_id = m.id WHERE e.salary > m.salary",
  pandas="m = employees.merge(employees, left_on='manager_id', right_on='id', suffixes=('', '_mgr'))\nresult = m[m.salary > m.salary_mgr][['name']]",
  explain="Employees without a manager (NULL manager_id) drop out in the inner join, which is what we want.",
  starter_sql="SELECT e.name\nFROM employees e\nJOIN employees m ON ...\nWHERE ...", starter_pandas="result = ..."),
Q(id="A5-3", part="A", topic="A5", title="Revenue by city and category (3 tables)", level="M", prio="P1", src="ORIG",
  prompt="For orders with status 'done', return revenue (qty x price) by customer city and product category. Return `city`, `category`, `revenue`.",
  context="Typical multi-table question. State the join keys and expected grain before you write code.", hints=["orders -> customers on customer_id = id; orders -> products on product_id.", "Filter status before grouping."],
  tables=["orders", "customers", "products"], ordered=False,
  sql="SELECT c.city, p.category, SUM(o.qty * p.price) AS revenue FROM orders o JOIN customers c ON o.customer_id = c.id JOIN products p ON o.product_id = p.product_id WHERE o.status = 'done' GROUP BY c.city, p.category",
  pandas="d = orders[orders.status == 'done']\nm = d.merge(customers, left_on='customer_id', right_on='id').merge(products, on='product_id')\nm['revenue'] = m.qty * m.price\nresult = m.groupby(['city', 'category'], as_index=False)['revenue'].sum()",
  explain="Check the row count after each join: all joins here are many-to-one, so rows stay at 8. A many-to-many join here would inflate revenue.",
  starter_sql="SELECT c.city, p.category, ... AS revenue\nFROM orders o\nJOIN customers c ON ...\nJOIN products p ON ...\nWHERE ...\nGROUP BY ...", starter_pandas="result = ..."),
Q(id="A5-4", part="A", topic="A5", title="Units and shipments per customer (fan-out)", level="A", prio="P1", src="ORIG",
  prompt="For 'done' orders, return per customer name the total units ordered and the total number of shipments (`name`, `units`, `shipments`). Customers with no shipments show 0. Do not inflate the unit totals.",
  context="Joining orders to shipments multiplies order rows. The fix is to aggregate shipments first.", hints=["Count shipments per order in a subquery.", "Then join that to orders."],
  tables=["orders", "customers", "shipments"], ordered=False,
  sql="SELECT c.name, SUM(o.qty) AS units, COALESCE(SUM(s.n), 0) AS shipments FROM orders o JOIN customers c ON o.customer_id = c.id LEFT JOIN (SELECT order_id, COUNT(*) AS n FROM shipments GROUP BY order_id) s ON s.order_id = o.order_id WHERE o.status = 'done' GROUP BY c.name",
  pandas="ship = shipments.groupby('order_id').size().reset_index(name='n')\nm = orders[orders.status == 'done'].merge(ship, on='order_id', how='left').merge(customers, left_on='customer_id', right_on='id')\nresult = m.groupby('name', as_index=False).agg(units=('qty', 'sum'), shipments=('n', 'sum'))",
  explain="If you join orders to raw shipments first, order 4 (qty 5) appears 3 times and units become 15 instead of 5. Aggregate the many side first, then join.",
  starter_sql="SELECT c.name, SUM(o.qty) AS units, ... AS shipments\nFROM orders o\n...", starter_pandas="result = ..."),
Q(id="A6-1", part="A", topic="A6", title="Second highest distinct salary", level="M", prio="P1", src="LC 177 (adapted)",
  prompt="Return the second highest DISTINCT salary as `second_highest` (one row). Return NULL if there is none.", context="Nth-highest is the most repeated window question.",
  hints=["DISTINCT, ORDER BY DESC, LIMIT 1 OFFSET 1.", "A scalar subquery returns NULL when there is no row."],
  tables=["employees"], ordered=False,
  sql="SELECT (SELECT DISTINCT salary FROM employees ORDER BY salary DESC LIMIT 1 OFFSET 1) AS second_highest",
  pandas="s = employees.salary.drop_duplicates().nlargest(2)\nresult = pd.DataFrame({'second_highest': [s.iloc[1] if len(s) > 1 else None]})",
  explain="Max and Will tie at 90000, so distinct matters: the answer is 85000, not 90000. Wrapping the subquery in SELECT (...) makes it return NULL instead of zero rows.",
  starter_sql="SELECT (...) AS second_highest", starter_pandas="result = ..."),
Q(id="A6-2", part="A", topic="A6", title="Top 3 salaries per department", level="A", prio="P1", src="LC 185 (adapted)",
  prompt="Return employees whose salary is among the top 3 DISTINCT salaries in their department. Return `department`, `employee`, `salary`.",
  context="Top-N per group with ties. DENSE_RANK is the right ranking function.", hints=["DENSE_RANK() OVER (PARTITION BY dept ORDER BY salary DESC).", "Filter rank <= 3 in an outer query."],
  tables=["employees", "departments"], ordered=False,
  sql="WITH r AS (SELECT d.name AS department, e.name AS employee, e.salary, DENSE_RANK() OVER (PARTITION BY e.dept_id ORDER BY e.salary DESC) AS rk FROM employees e JOIN departments d ON e.dept_id = d.id) SELECT department, employee, salary FROM r WHERE rk <= 3",
  pandas="m = employees.merge(departments, left_on='dept_id', right_on='id', suffixes=('', '_d'))\nm['rk'] = m.groupby('dept_id')['salary'].rank(method='dense', ascending=False)\nresult = m[m.rk <= 3][['name_d', 'name', 'salary']].rename(columns={'name_d': 'department', 'name': 'employee'})",
  explain="IT has five employees but only four distinct salaries; the top 3 distinct salaries include 4 people because 90000 is shared. ROW_NUMBER would wrongly cut ties.",
  starter_sql="WITH r AS (\n  SELECT ..., DENSE_RANK() OVER (...) AS rk\n  FROM employees e JOIN departments d ON ...\n)\nSELECT ... FROM r WHERE ...", starter_pandas="result = ..."),
Q(id="A6-3", part="A", topic="A6", title="Numbers that appear 3 times in a row", level="A", prio="P1", src="LC 180 (adapted)",
  prompt="Return the distinct `num` values that appear at least 3 times consecutively in `logs` (ordered by id).", context="Gaps-and-islands basics via LAG/shift.",
  hints=["LAG(num,1) and LAG(num,2) over (ORDER BY id).", "pandas: shift(1) and shift(2)."],
  tables=["logs"], ordered=False,
  sql="WITH l AS (SELECT num, LAG(num, 1) OVER (ORDER BY id) AS p1, LAG(num, 2) OVER (ORDER BY id) AS p2 FROM logs) SELECT DISTINCT num FROM l WHERE num = p1 AND num = p2",
  pandas="l = logs.sort_values('id')\nm = (l.num == l.num.shift(1)) & (l.num == l.num.shift(2))\nresult = l[m][['num']].drop_duplicates()",
  explain="The run 2,2,2 (ids 6-8) and 1,1,1 (ids 1-3) qualify; 3 appears once. The first two rows can never qualify because their lags are NULL.",
  starter_sql="WITH l AS (...)\nSELECT DISTINCT num FROM l WHERE ...", starter_pandas="result = ..."),
Q(id="A10-1", part="A", topic="A10", title="Median salary per department", level="M", prio="P1", src="ORIG",
  prompt="Return the median salary per department as `dept_id`, `median_salary`. SQLite has no MEDIAN function.", context="Median without a built-in function is a favourite SQL screen.",
  hints=["Number the rows with ROW_NUMBER and count them per group.", "Average the middle one or two rows."],
  tables=["employees"], ordered=False,
  sql="WITH r AS (SELECT dept_id, salary, ROW_NUMBER() OVER (PARTITION BY dept_id ORDER BY salary) AS rn, COUNT(*) OVER (PARTITION BY dept_id) AS c FROM employees) SELECT dept_id, AVG(salary) AS median_salary FROM r WHERE rn IN ((c + 1) / 2, (c + 2) / 2) GROUP BY dept_id",
  pandas="result = employees.groupby('dept_id', as_index=False)['salary'].median().rename(columns={'salary': 'median_salary'})",
  explain="For an odd count c, (c+1)/2 and (c+2)/2 are the same row. For an even count they are the two middle rows. Integer division is intended here.",
  starter_sql="WITH r AS (\n  SELECT dept_id, salary, ROW_NUMBER() OVER (...) AS rn, COUNT(*) OVER (...) AS c\n  FROM employees\n)\nSELECT dept_id, AVG(salary) AS median_salary FROM r WHERE ... GROUP BY dept_id", starter_pandas="result = ..."),
Q(id="A10-2", part="A", topic="A10", title="Funnel conversion", level="M", prio="P1", src="ORIG",
  prompt="Return per step (`step`) the number of distinct users (`users`) and the percentage of users who started at 'visit' (`pct_of_visit`, rounded to 2 decimals).", context="Count users, not rows. Pick the denominator on purpose.",
  hints=["COUNT(DISTINCT user_id) per step.", "Denominator = distinct users at 'visit'."],
  tables=["events"], ordered=False,
  sql="SELECT step, COUNT(DISTINCT user_id) AS users, ROUND(100.0 * COUNT(DISTINCT user_id) / (SELECT COUNT(DISTINCT user_id) FROM events WHERE step = 'visit'), 2) AS pct_of_visit FROM events GROUP BY step",
  pandas="base = events[events.step == 'visit'].user_id.nunique()\ng = events.groupby('step')['user_id'].nunique().reset_index(name='users')\ng['pct_of_visit'] = (100.0 * g.users / base).round(2)\nresult = g",
  explain="100.0 forces decimal division. If a user could repeat a step, COUNT(*) would overstate it; distinct users is the safe grain. Note the steps are NOT order-enforced here: each step counts its own distinct users, so a user with a purchase but no visit row still appears at purchase. A strict funnel needs the timestamps (visit before cart before purchase) and a join or window per user.",
  starter_sql="SELECT step, COUNT(DISTINCT user_id) AS users, ... AS pct_of_visit\nFROM events\nGROUP BY step", starter_pandas="result = ..."),
Q(id="A10-3", part="A", topic="A10", title="Daily revenue with missing days as zero", level="M", prio="P1", src="ORIG",
  prompt="Return one row per day from 2024-03-01 to 2024-03-06 with `day` (YYYY-MM-DD text) and `amount`, using 0 for days without sales.", context="Date spine pattern used in every time-series report.",
  hints=["SQLite: WITH RECURSIVE builds the spine, then LEFT JOIN.", "pandas: reindex with pd.date_range(..., fill_value=0)."],
  tables=["daily_sales"], ordered=False,
  sql="WITH RECURSIVE d(day) AS (SELECT '2024-03-01' UNION ALL SELECT date(day, '+1 day') FROM d WHERE day < '2024-03-06') SELECT d.day, COALESCE(s.amount, 0) AS amount FROM d LEFT JOIN daily_sales s ON s.sale_date = d.day",
  pandas="s = daily_sales.assign(sale_date=pd.to_datetime(daily_sales.sale_date)).set_index('sale_date')['amount']\ns = s.reindex(pd.date_range('2024-03-01', '2024-03-06'), fill_value=0)\nresult = pd.DataFrame({'day': s.index.strftime('%Y-%m-%d'), 'amount': s.values})",
  explain="Without the spine, 3 and 4 March simply do not exist in the output. Always generate the full calendar first, then join facts onto it.",
  starter_sql="WITH RECURSIVE d(day) AS (\n  SELECT '2024-03-01'\n  UNION ALL\n  SELECT ...\n)\nSELECT d.day, ... AS amount FROM d LEFT JOIN ...", starter_pandas="result = ..."),
Q(id="A8-1", part="A", topic="A8", title="Day-1 retention", level="A", prio="P1", src="LC 550 (adapted)",
  prompt="Return `day1_retention`: the fraction (rounded to 2 decimals) of players who logged in again the day after their first login.", context="Retention definitions vary. State: cohort = first login, day 1 = the next calendar day.",
  hints=["First login per player, then look for a row exactly one day later.", "Divide by the total number of players, not the number of rows."],
  tables=["activity"], ordered=False,
  sql="WITH f AS (SELECT player_id, MIN(event_date) AS fd FROM activity GROUP BY player_id) SELECT ROUND(1.0 * COUNT(DISTINCT a.player_id) / (SELECT COUNT(*) FROM f), 2) AS day1_retention FROM f JOIN activity a ON a.player_id = f.player_id AND julianday(a.event_date) = julianday(f.fd) + 1",
  pandas="a = activity.assign(event_date=pd.to_datetime(activity.event_date))\nf = a.groupby('player_id', as_index=False)['event_date'].min().rename(columns={'event_date': 'fd'})\nm = a.merge(f, on='player_id')\nret = m[m.event_date == m.fd + pd.Timedelta(days=1)].player_id.nunique()\nresult = pd.DataFrame({'day1_retention': [round(ret / len(f), 2)]})",
  explain="Players 1 and 3 return the next day, players 2 and 4 do not: 2 / 4 = 0.5. Player 4's first login is 2024-03-02, not 03-01.",
  starter_sql="WITH f AS (SELECT player_id, MIN(event_date) AS fd FROM activity GROUP BY player_id)\nSELECT ... AS day1_retention\nFROM f JOIN activity a ON ...", starter_pandas="result = ..."),

# ---------------- Part O (predict) ----------------
Q(id="O1-1", part="O", topic="O1", title="LEFT JOIN with duplicate and NULL keys", level="M", prio="P1", src="ORIG", kind="predict",
  prompt="Predict the output (row count and rows) of the query below. Do this on paper before you run it.", context="Interviewers show two tiny tables and ask for the result of each join type.",
  hints=["Which keys of A have a match in B?", "NULL does not match NULL."], tables=["a", "b"], ordered=False,
  sql="SELECT a.k, a.x, b.y FROM a LEFT JOIN b ON a.k = b.k",
  pandas="m = a.merge(b.dropna(subset=['k']), on='k', how='left')\nresult = m[['k', 'x', 'y']]",
  explain="Key 2 matches once (two A rows x one B row = 2). Key 3 matches two B rows (1 x 2 = 2). Key 1 and NULL have no match, so y is NULL. Total 6 rows. Plain pandas merge would also match NaN with NaN; the reference drops NaN keys from B to mirror SQL.",
  starter_sql="SELECT a.k, a.x, b.y FROM a LEFT JOIN b ON a.k = b.k", starter_pandas="result = ..."),
Q(id="O1-4", part="O", topic="O1", title="Filter in ON vs WHERE", level="A", prio="P1", src="ORIG", kind="predict",
  prompt="Predict the output of this LEFT JOIN where the extra condition is in the ON clause.", context="The same condition gives a different row count in ON vs WHERE.",
  hints=["ON decides which right rows match; unmatched left rows survive.", "Compare with the WHERE version in your head."], tables=["a", "b"], ordered=False,
  sql="SELECT a.k, a.x, b.y FROM a LEFT JOIN b ON a.k = b.k AND b.y > 250",
  pandas="bb = b[b.y > 250].dropna(subset=['k'])\nresult = a.merge(bb, on='k', how='left')[['k', 'x', 'y']]",
  explain="Only B rows with y > 250 can match, so key 2 (y = 200) no longer matches and returns y = NULL, but its two A rows stay. 6 rows. With the same condition in WHERE you would get only 2 rows.",
  starter_sql="SELECT a.k, a.x, b.y FROM a LEFT JOIN b ON a.k = b.k AND b.y > 250", starter_pandas="result = ..."),
Q(id="O1-6", part="O", topic="O1", title="NOT IN with a NULL in the list", level="A", prio="P1", src="ORIG", kind="predict",
  prompt="Predict the output. B contains a NULL key.", context="Classic gotcha: NOT IN against a list that contains NULL.",
  hints=["x NOT IN (2,3,4,NULL) means x<>2 AND x<>3 AND x<>4 AND x<>NULL.", "What is x <> NULL?"], tables=["a", "b"], ordered=False,
  sql="SELECT k, x FROM a WHERE k NOT IN (SELECT k FROM b)",
  pandas="has_null = b.k.isna().any()\nok = a.k.notna() & ~a.k.isin(b.k)\nresult = a[ok & (not has_null)][['k', 'x']]",
  explain="Because the list contains NULL, every NOT IN test is false or unknown, so zero rows return. The safe forms are NOT EXISTS or a LEFT JOIN with IS NULL, which return (1,10) and (NULL,40).",
  starter_sql="SELECT k, x FROM a WHERE k NOT IN (SELECT k FROM b)", starter_pandas="result = ..."),
Q(id="O1-8", part="O", topic="O1", title="SUM after a fan-out join", level="A", prio="P1", src="ORIG", kind="predict",
  prompt="Predict the single value returned. Then say what the true sum of matched A rows is.", context="Join fan-out inflates totals.",
  hints=["Which A rows match B? How many times does each match?"], tables=["a", "b"], ordered=False,
  sql="SELECT SUM(a.x) AS total_x FROM a JOIN b ON a.k = b.k",
  pandas="m = a.merge(b.dropna(subset=['k']), on='k')\nresult = pd.DataFrame({'total_x': [m.x.sum()]})",
  explain="Matched A rows: 20 + 25 + 30 = 75, but key 3 matches two B rows, so 30 is counted twice: 20 + 25 + 30 + 30 = 105. Aggregate B to one row per key before joining.",
  starter_sql="SELECT SUM(a.x) AS total_x FROM a JOIN b ON a.k = b.k", starter_pandas="result = ..."),
Q(id="O2-9", part="O", topic="O2", title="COUNT(*) vs COUNT(col) vs COUNT(DISTINCT col)", level="M", prio="P1", src="ORIG", kind="predict",
  prompt="Predict the three numbers returned for table A, column k.", context="Asked in almost every SQL screen.",
  hints=["Which counts ignore NULL?", "Which count removes duplicates?"], tables=["a"], ordered=False,
  sql="SELECT COUNT(*) AS c_star, COUNT(k) AS c_k, COUNT(DISTINCT k) AS c_distinct FROM a",
  pandas="result = pd.DataFrame({'c_star': [len(a)], 'c_k': [a.k.count()], 'c_distinct': [a.k.nunique()]})",
  explain="COUNT(*) = 5 rows. COUNT(k) = 4 (the NULL is skipped). COUNT(DISTINCT k) = 3 (1, 2, 3). In pandas: len(df), series.count(), series.nunique().",
  starter_sql="SELECT COUNT(*), COUNT(k), COUNT(DISTINCT k) FROM a", starter_pandas="result = ..."),
Q(id="O2-11", part="O", topic="O2", title="AVG with NULL vs COALESCE", level="M", prio="P1", src="ORIG", kind="predict",
  prompt="Predict the two averages of column k in table A.", context="NULL handling in aggregates changes denominators.",
  hints=["AVG ignores NULL: divide by how many?", "COALESCE(k,0) counts NULL as 0."], tables=["a"], ordered=False,
  sql="SELECT AVG(k) AS avg_k, AVG(COALESCE(k, 0)) AS avg_k0 FROM a",
  pandas="result = pd.DataFrame({'avg_k': [a.k.mean()], 'avg_k0': [a.k.fillna(0).mean()]})",
  explain="AVG(k) = (1+2+2+3)/4 = 2.0. AVG(COALESCE(k,0)) = 8/5 = 1.6. Same numerator, different denominator.",
  starter_sql="SELECT AVG(k), AVG(COALESCE(k, 0)) FROM a", starter_pandas="result = ..."),
Q(id="O3-15", part="O", topic="O3", title="ROW_NUMBER vs RANK vs DENSE_RANK", level="M", prio="P1", src="ORIG", kind="predict",
  prompt="Predict rn, rk and dr for each user. ROW_NUMBER breaks ties by user_id.", context="Ranking on ties is a staple.",
  hints=["Two users have score 100.", "RANK leaves a gap after a tie."], tables=["s"], ordered=False,
  sql="SELECT user_id, score, ROW_NUMBER() OVER (ORDER BY score DESC, user_id) AS rn, RANK() OVER (ORDER BY score DESC) AS rk, DENSE_RANK() OVER (ORDER BY score DESC) AS dr FROM s",
  pandas="x = s.copy()\nx['rn'] = pd.Series(range(1, len(x) + 1), index=x.sort_values(['score', 'user_id'], ascending=[False, True]).index)\nx['rk'] = x.score.rank(method='min', ascending=False).astype(int)\nx['dr'] = x.score.rank(method='dense', ascending=False).astype(int)\nresult = x[['user_id', 'score', 'rn', 'rk', 'dr']]",
  explain="Scores 100,100,90,80 give rn 1,2,3,4; rk 1,1,3,4; dr 1,1,2,3.",
  starter_sql="SELECT user_id, score,\n  ROW_NUMBER() OVER (...) AS rn,\n  RANK() OVER (...) AS rk,\n  DENSE_RANK() OVER (...) AS dr\nFROM s", starter_pandas="result = ..."),
Q(id="O3-16", part="O", topic="O3", title="Running SUM with tied order values", level="A", prio="P1", src="ORIG", kind="predict",
  prompt="Predict `rs` for each id. The window has an ORDER BY but no explicit frame.", context="The default RANGE frame groups ties.",
  hints=["Rows 1 and 2 have the same amt."], tables=["r"], ordered=False,
  sql="SELECT id, SUM(amt) OVER (PARTITION BY grp ORDER BY amt) AS rs FROM r",
  pandas="x = r.copy()\nx['rs'] = x.groupby('grp')['amt'].transform(lambda s: s.map(lambda v: s[s <= v].sum()))\nresult = x[['id', 'rs']]",
  explain="With RANGE, both amt=10 rows see their peers: 20 and 20, then 40. With ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW you would get 10, 20, 40.",
  starter_sql="SELECT id, SUM(amt) OVER (PARTITION BY grp ORDER BY amt) AS rs FROM r", starter_pandas="result = ..."),

# ---------------- Part B (pure python) ----------------
Q(id="B1-1", part="B", topic="B1", title="Two Sum", level="M", prio="P1", src="LC 1", kind="python",
  prompt="Given a list `nums` and an integer `target`, return the indices `[i, j]` (i != j) of the two numbers that add up to target. Exactly one solution exists.",
  context="Hash map in one pass. Say the complexity before you code.", hints=["For each number, what partner do you need?", "Store value -> index of numbers already seen."],
  func="two_sum", starter="def two_sum(nums, target):\n    # return [i, j]\n    pass\n",
  ref="def two_sum(nums, target):\n    seen = {}\n    for i, v in enumerate(nums):\n        need = target - v\n        if need in seen:\n            return [seen[need], i]\n        seen[v] = i\n",
  tests="assert sorted(two_sum([2,7,11,15], 9)) == [0,1]\nassert sorted(two_sum([3,2,4], 6)) == [1,2]\nassert sorted(two_sum([3,3], 6)) == [0,1]\nassert sorted(two_sum([-1,-2,-3,-4,-5], -8)) == [2,4]",
  time="O(n)", space="O(n)",
  explain="One pass with a dict of value -> index. Check for the partner before inserting the current number so an element is not paired with itself (the [3,3] case). Brute force is O(n^2) time and O(1) space."),
Q(id="B1-2", part="B", topic="B1", title="Group Anagrams", level="M", prio="P1", src="LC 49", kind="python",
  prompt="Group the words of `words` that are anagrams of each other. Return a list of groups (any order).", context="Choosing a hashable canonical key is the whole question.",
  hints=["What do anagrams have in common after sorting their letters?", "defaultdict(list)"],
  func="group_anagrams", starter="def group_anagrams(words):\n    pass\n",
  ref="from collections import defaultdict\ndef group_anagrams(words):\n    g = defaultdict(list)\n    for w in words:\n        g[''.join(sorted(w))].append(w)\n    return list(g.values())\n",
  tests="out = group_anagrams(['eat','tea','tan','ate','nat','bat'])\nassert sorted(sorted(g) for g in out) == [['ate','eat','tea'],['bat'],['nat','tan']]\nassert group_anagrams(['']) == [['']]\nassert group_anagrams([]) == []",
  time="O(n * k log k) with k = word length", space="O(n * k)",
  explain="The sorted word is the key. Counting letters into a 26-tuple makes the key O(k) instead of O(k log k). Lists cannot be dict keys; use a string or tuple."),
Q(id="B2-1", part="B", topic="B2", title="Best Time to Buy and Sell Stock", level="M", prio="P1", src="LC 121", kind="python",
  prompt="`prices[i]` is the price on day i. Return the maximum profit from one buy followed by one later sell (0 if no profit is possible).", context="Running minimum, one pass.",
  hints=["Track the lowest price so far.", "Profit today = price - lowest so far."],
  func="max_profit", starter="def max_profit(prices):\n    pass\n",
  ref="def max_profit(prices):\n    best, low = 0, float('inf')\n    for p in prices:\n        low = min(low, p)\n        best = max(best, p - low)\n    return best\n",
  tests="assert max_profit([7,1,5,3,6,4]) == 5\nassert max_profit([7,6,4,3,1]) == 0\nassert max_profit([]) == 0\nassert max_profit([2]) == 0",
  time="O(n)", space="O(1)",
  explain="You cannot sell before you buy, so update the minimum before computing today's profit. Handle empty and single-element input."),
Q(id="B2-2", part="B", topic="B2", title="Merge Intervals", level="M", prio="P1", src="LC 56", kind="python",
  prompt="Merge all overlapping intervals in `intervals` (a list of [start, end]) and return the merged list sorted by start. Touching intervals like [1,4] and [4,5] overlap.", context="Sort first, then sweep.",
  hints=["Sort by start.", "Compare the next start with the last merged end."],
  func="merge", starter="def merge(intervals):\n    pass\n",
  ref="def merge(intervals):\n    out = []\n    for s, e in sorted(intervals):\n        if out and s <= out[-1][1]:\n            out[-1][1] = max(out[-1][1], e)\n        else:\n            out.append([s, e])\n    return out\n",
  tests="assert merge([[1,3],[2,6],[8,10],[15,18]]) == [[1,6],[8,10],[15,18]]\nassert merge([[1,4],[4,5]]) == [[1,5]]\nassert merge([[1,10],[2,3]]) == [[1,10]]\nassert merge([]) == []",
  time="O(n log n)", space="O(n)",
  explain="After sorting, only the last merged interval can overlap the next one. Use max for the end, because a later interval can be fully inside the previous one ([1,10],[2,3])."),
Q(id="B3-1", part="B", topic="B3", title="Kth Largest Element", level="M", prio="P1", src="LC 215", kind="python",
  prompt="Return the kth largest element of `nums` (kth in sorted order, duplicates counted).", context="Know the sort answer, then improve it with a heap of size k.",
  hints=["A min-heap of size k keeps the k largest values.", "heapq.heappushpop"],
  func="kth_largest", starter="def kth_largest(nums, k):\n    pass\n",
  ref="import heapq\ndef kth_largest(nums, k):\n    h = []\n    for v in nums:\n        if len(h) < k:\n            heapq.heappush(h, v)\n        elif v > h[0]:\n            heapq.heapreplace(h, v)\n    return h[0]\n",
  tests="assert kth_largest([3,2,1,5,6,4], 2) == 5\nassert kth_largest([3,2,3,1,2,4,5,5,6], 4) == 4\nassert kth_largest([1], 1) == 1",
  time="O(n log k)", space="O(k)",
  explain="The heap root is the smallest of the k largest, so it is the kth largest overall. Sorting is O(n log n) and also acceptable if you say so. Follow-up the interviewer will ask (stretch): can you do better than sorting? Answer: a size-k heap is O(n log k), and quickselect is O(n) on average. In CPython sorted() runs in C and often beats a Python-level heap loop in wall-clock time even at a million items, so this app checks correctness and rules out O(n^2) at n=100,000 instead of timing heap vs sort. Be ready to write the heap or quickselect and state the complexity out loud."),
Q(id="B5-1", part="B", topic="B5", title="Binary Tree Level Order Traversal", level="M", prio="P2", src="LC 102", kind="python",
  prompt="Return the values of a binary tree level by level as a list of lists. `TreeNode` is predefined (val, left, right).", context="BFS with a queue, processing one level at a time.",
  hints=["Use collections.deque.", "Take len(queue) nodes per level."],
  func="level_order", starter="class TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val, self.left, self.right = val, left, right\n\ndef level_order(root):\n    pass\n",
  ref="from collections import deque\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val, self.left, self.right = val, left, right\n\ndef level_order(root):\n    if not root:\n        return []\n    out, q = [], deque([root])\n    while q:\n        level = []\n        for _ in range(len(q)):\n            n = q.popleft()\n            level.append(n.val)\n            if n.left: q.append(n.left)\n            if n.right: q.append(n.right)\n        out.append(level)\n    return out\n",
  tests="t = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))\nassert level_order(t) == [[3],[9,20],[15,7]]\nassert level_order(None) == []\nassert level_order(TreeNode(1)) == [[1]]",
  time="O(n)", space="O(w), w = widest level",
  explain="Freeze the queue length at the start of each level so you know where the level ends. Use deque.popleft(); list.pop(0) is O(n)."),

# ---------------- Part C (pure python) ----------------
Q(id="C1-3", part="C", topic="C1", title="Bootstrap confidence interval for a mean", level="M", prio="P1", src="ORIG", kind="python",
  prompt="Write `bootstrap_ci(data, n_boot=2000, alpha=0.05, seed=42)` returning `(lo, hi)`: the percentile bootstrap CI for the mean. Use numpy's default_rng(seed).", context="Resample with replacement, compute the mean each time, take percentiles.",
  hints=["rng.choice(data, size=len(data), replace=True)", "np.percentile(means, [100*alpha/2, 100*(1-alpha/2)])"],
  func="bootstrap_ci", starter="import numpy as np\n\ndef bootstrap_ci(data, n_boot=2000, alpha=0.05, seed=42):\n    pass\n",
  ref="import numpy as np\n\ndef bootstrap_ci(data, n_boot=2000, alpha=0.05, seed=42):\n    data = np.asarray(data, dtype=float)\n    rng = np.random.default_rng(seed)\n    means = np.array([rng.choice(data, size=len(data), replace=True).mean() for _ in range(n_boot)])\n    lo, hi = np.percentile(means, [100 * alpha / 2, 100 * (1 - alpha / 2)])\n    return float(lo), float(hi)\n",
  tests="d = [12, 15, 11, 18, 20, 14, 13, 16, 19, 17]\nlo, hi = bootstrap_ci(d)\nassert lo < sum(d)/len(d) < hi\nassert 0 < hi - lo < 6\nassert bootstrap_ci(d) == bootstrap_ci(d)\nlo99, hi99 = bootstrap_ci(d, alpha=0.01)\nassert (hi99 - lo99) >= (hi - lo)",
  time="O(n_boot * n)", space="O(n_boot)",
  explain="The bootstrap approximates the sampling distribution of the mean by resampling the data with replacement. The 95% interval is the 2.5th to 97.5th percentile. A smaller alpha gives a wider interval. Seeding makes the answer reproducible."),
Q(id="C1-4", part="C", topic="C1", title="A/B test: two-proportion z-test", level="A", prio="P1", src="ORIG", kind="python",
  prompt="Write `ab_ztest(c1, n1, c2, n2)` returning `(z, p_value)` for a two-sided pooled two-proportion z-test of conversion rates c1/n1 (control) and c2/n2 (variant). z = (p2 - p1) / se.", context="State H0 and the standard error formula before coding.",
  hints=["pooled p = (c1+c2)/(n1+n2)", "se = sqrt(p(1-p)(1/n1 + 1/n2))", "two-sided p = 2*(1 - Phi(|z|)); Phi(x) = 0.5*(1+erf(x/sqrt(2)))"],
  func="ab_ztest", starter="import math\n\ndef ab_ztest(c1, n1, c2, n2):\n    pass\n",
  ref="import math\n\ndef ab_ztest(c1, n1, c2, n2):\n    p1, p2 = c1 / n1, c2 / n2\n    p = (c1 + c2) / (n1 + n2)\n    se = math.sqrt(p * (1 - p) * (1 / n1 + 1 / n2))\n    z = (p2 - p1) / se\n    phi = 0.5 * (1 + math.erf(abs(z) / math.sqrt(2)))\n    return z, 2 * (1 - phi)\n",
  tests="z, p = ab_ztest(200, 2000, 240, 2000)\nassert abs(z - 2.0214) < 0.001\nassert abs(p - 0.0432) < 0.001\nz2, p2 = ab_ztest(200, 2000, 200, 2000)\nassert abs(z2) < 1e-9 and abs(p2 - 1) < 1e-9\nz3, _ = ab_ztest(240, 2000, 200, 2000)\nassert z3 < 0",
  time="O(1)", space="O(1)",
  explain="Under H0 both groups share one conversion rate, so the standard error uses the pooled proportion. 10% vs 12% on 2000 users each gives z of about 2.02 and p of about 0.043: significant at 5%, not at 1%. Also report the effect size and confidence interval, and fix the sample size in advance."),
Q(id="C2-6", part="C", topic="C2", title="Precision, recall and F1 from scratch", level="M", prio="P1", src="ORIG", kind="python",
  prompt="Write `prf1(y_true, y_pred)` for binary labels (0/1) returning `(precision, recall, f1)`. Return 0.0 for any metric whose denominator is zero.", context="Edge cases are the real test.",
  hints=["Count TP, FP, FN.", "F1 = 2PR / (P + R), guard P + R = 0."],
  func="prf1", starter="def prf1(y_true, y_pred):\n    pass\n",
  ref="def prf1(y_true, y_pred):\n    tp = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 1)\n    fp = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 1)\n    fn = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 0)\n    pr = tp / (tp + fp) if tp + fp else 0.0\n    rc = tp / (tp + fn) if tp + fn else 0.0\n    f1 = 2 * pr * rc / (pr + rc) if pr + rc else 0.0\n    return pr, rc, f1\n",
  tests="p, r, f = prf1([1,1,0,0,1,0], [1,0,0,1,1,0])\nassert abs(p - 2/3) < 1e-9 and abs(r - 2/3) < 1e-9 and abs(f - 2/3) < 1e-9\nassert prf1([0,0,0], [0,0,0]) == (0.0, 0.0, 0.0)\nassert prf1([1,1,1], [0,0,0]) == (0.0, 0.0, 0.0)\nassert prf1([1,0,1], [1,0,1]) == (1.0, 1.0, 1.0)",
  time="O(n)", space="O(1)",
  explain="Precision = TP / (TP + FP): of the predicted positives, how many are real. Recall = TP / (TP + FN): of the real positives, how many were found. If a model predicts no positives, precision is undefined, so report 0.0 and say so."),
Q(id="C4-11", part="C", topic="C4", title="Standardise without leakage", level="M", prio="P2", src="ORIG", kind="python",
  prompt="Write `scale_train_test(train, test)` that standardises both lists using the mean and population standard deviation of TRAIN only. Return `(train_scaled, test_scaled)` as lists of floats.", context="Fit on train, transform test.",
  hints=["mean and std come from train only.", "A constant train column has std 0: return zeros rather than dividing by zero."],
  func="scale_train_test", starter="import numpy as np\n\ndef scale_train_test(train, test):\n    pass\n",
  ref="import numpy as np\n\ndef scale_train_test(train, test):\n    tr = np.asarray(train, dtype=float)\n    te = np.asarray(test, dtype=float)\n    mu, sd = tr.mean(), tr.std()\n    if sd == 0:\n        return [0.0] * len(tr), [0.0] * len(te)\n    return list((tr - mu) / sd), list((te - mu) / sd)\n",
  tests="a, b = scale_train_test([1,2,3,4,5], [10, 0])\nassert abs(sum(a)/len(a)) < 1e-9\nassert abs(b[0] - (10-3)/(2**0.5)) < 1e-9\nassert abs(sum(b)/len(b)) > 0.1\nassert scale_train_test([2,2,2], [5]) == ([0.0,0.0,0.0],[0.0])",
  time="O(n)", space="O(n)",
  explain="Using test statistics to scale test data leaks information about the test set. The test mean is not 0 after scaling, and that is expected. Guard sd = 0."),

Q(id="A2-49", part="A", topic="A2", title="Users per email domain", level="M", prio="P1", src="ORIG",
  prompt="Return each email domain (the text after @) with the number of users: `domain`, `users`.",
  context="String parsing in both SQL and pandas is a frequent warm-up for a harder question.", hints=["SQLite: SUBSTR(email, INSTR(email, '@') + 1).", "pandas: str.split('@').str[1]."],
  tables=["signups"], ordered=False,
  sql="SELECT SUBSTR(email, INSTR(email, '@') + 1) AS domain, COUNT(*) AS users FROM signups GROUP BY domain",
  pandas="d = signups.email.str.split('@').str[1]\nresult = d.value_counts().rename_axis('domain').reset_index(name='users')",
  explain="INSTR gives the position of '@'; SUBSTR from the next character to the end gives the domain. In pandas, split and take the second part. Lower-case the domain first if the data is messy.",
  starter_sql="SELECT ... AS domain, COUNT(*) AS users\nFROM signups\nGROUP BY ...", starter_pandas="result = ..."),
Q(id="A10-50", part="A", topic="A10", title="Latest plan per user", level="M", prio="P1", src="ORIG",
  prompt="Return each user's most recent plan: `user_id`, `plan`. The rows are not stored in date order.",
  context="Latest-record-per-key is the most common dedupe pattern in analytics work.", hints=["ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY changed_at DESC) = 1.", "pandas: sort by date, then keep the last row per user."],
  tables=["plan_changes"], ordered=False,
  sql="WITH r AS (SELECT user_id, plan, ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY changed_at DESC) AS rn FROM plan_changes) SELECT user_id, plan FROM r WHERE rn = 1",
  pandas="result = plan_changes.sort_values('changed_at').drop_duplicates('user_id', keep='last')[['user_id', 'plan']]",
  explain="User 3 changed plan three times and the rows are out of order, so you must sort by date, not rely on row order. If two changes can share a timestamp, add a tie-break column.",
  starter_sql="WITH r AS (\n  SELECT user_id, plan, ROW_NUMBER() OVER (...) AS rn\n  FROM plan_changes\n)\nSELECT user_id, plan FROM r WHERE ...", starter_pandas="result = ..."),
Q(id="A10-51", part="A", topic="A10", title="Longest login streak per user", level="A", prio="P1", src="ORIG",
  prompt="Return the longest run of consecutive login days per user: `user_id`, `longest_streak`.",
  context="Gaps and islands: subtract a row number from the date and equal results form one streak.", hints=["date minus row number is constant inside a streak.", "Group by that value, count, then take the max per user."],
  tables=["logins"], ordered=False,
  sql="WITH d AS (SELECT user_id, julianday(login_date) - ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY login_date) AS grp FROM logins), s AS (SELECT user_id, grp, COUNT(*) AS n FROM d GROUP BY user_id, grp) SELECT user_id, MAX(n) AS longest_streak FROM s GROUP BY user_id",
  pandas="l = logins.assign(d=pd.to_datetime(logins.login_date)).sort_values(['user_id', 'd'])\nl['grp'] = l.d - pd.to_timedelta(l.groupby('user_id').cumcount(), unit='D')\ng = l.groupby(['user_id', 'grp']).size().reset_index(name='n')\nresult = g.groupby('user_id', as_index=False)['n'].max().rename(columns={'n': 'longest_streak'})",
  explain="User 1: 1-3 March is a 3-day streak, then 5-6 March is 2. User 2: 3-7 March is 5. Inside one streak, date minus row number does not change; a gap changes it. Remove duplicate dates first if a user can log in twice a day.",
  starter_sql="WITH d AS (SELECT user_id, julianday(login_date) - ROW_NUMBER() OVER (...) AS grp FROM logins)\n...", starter_pandas="result = ..."),
Q(id="A10-52", part="A", topic="A10", title="Month-over-month change", level="M", prio="P1", src="ORIG",
  prompt="Return `month`, `revenue` and `mom_pct`: the percentage change versus the previous month, rounded to 2 decimals. The first month has NULL.",
  context="LAG / shift and a NULL first row, with a percentage that is not integer division.", hints=["LAG(revenue) OVER (ORDER BY month).", "Use 100.0 so the division is not integer."],
  tables=["monthly_rev"], ordered=False,
  sql="SELECT month, revenue, ROUND(100.0 * (revenue - LAG(revenue) OVER (ORDER BY month)) / LAG(revenue) OVER (ORDER BY month), 2) AS mom_pct FROM monthly_rev",
  pandas="r = monthly_rev.sort_values('month').copy()\nr['mom_pct'] = ((r.revenue / r.revenue.shift(1) - 1) * 100).round(2)\nresult = r",
  explain="January has no previous month, so the value is NULL (not 0). 1000 to 1200 is +20.0, 1200 to 900 is -25.0, and 900 to 900 is 0.0.",
  starter_sql="SELECT month, revenue, ... AS mom_pct\nFROM monthly_rev", starter_pandas="result = ..."),
Q(id="O4-17", part="O", topic="O4", title="NULL in expressions", level="M", prio="P1", src="ORIG", kind="predict",
  prompt="Predict the five values returned (NULL for unknown).", context="Asked as a quick fire round.", hints=["Anything compared with or added to NULL is unknown.", "CASE treats unknown as not true."], tables=[], ordered=False,
  sql="SELECT NULL + 1 AS a, (NULL = NULL) AS b, (NULL IS NULL) AS c, COALESCE(NULL, 0) + 1 AS d, CASE WHEN NULL THEN 'yes' ELSE 'no' END AS e",
  pandas="result = pd.DataFrame({'a': [None], 'b': [None], 'c': [1], 'd': [1], 'e': ['no']})",
  explain="NULL + 1 is NULL. NULL = NULL is NULL (unknown), only IS NULL returns true (1 in SQLite). COALESCE(NULL, 0) + 1 is 1. The CASE condition is unknown, so it falls to ELSE and returns 'no'.",
  starter_sql="SELECT NULL + 1, (NULL = NULL), (NULL IS NULL), COALESCE(NULL, 0) + 1, CASE WHEN NULL THEN 'yes' ELSE 'no' END", starter_pandas="result = ..."),
Q(id="O4-18", part="O", topic="O4", title="Integer division and rounding", level="M", prio="P1", src="ORIG", kind="predict",
  prompt="Predict the four values: 7/2, 7/2.0, 1*100/3 and ROUND(2.5).", context="Silent percentage bugs come from integer division.", hints=["Integer / integer stays integer in SQLite.", "ROUND(2.5) in SQL vs round(2.5) in Python."], tables=[], ordered=False,
  sql="SELECT 7 / 2 AS int_div, 7 / 2.0 AS dec_div, 1 * 100 / 3 AS pct_int, ROUND(2.5) AS r25",
  pandas="result = pd.DataFrame({'int_div': [7 // 2], 'dec_div': [7 / 2.0], 'pct_int': [100 // 3], 'r25': [3.0]})",
  explain="7/2 is 3, 7/2.0 is 3.5, 1*100/3 is 33 (not 33.33). SQL ROUND(2.5) is 3.0 (half away from zero), but Python round(2.5) is 2 (half to even), so pandas results can differ from SQL at .5 values.",
  starter_sql="SELECT 7 / 2, 7 / 2.0, 1 * 100 / 3, ROUND(2.5)", starter_pandas="result = ..."),
Q(id="O4-19", part="O", topic="O4", title="BETWEEN on timestamps", level="A", prio="P1", src="ORIG", kind="predict",
  prompt="Predict which ids this March filter returns. The ts column includes a time of day.", context="A classic reporting bug at the end of a month.", hints=["Compare '2024-03-31 10:30:00' with '2024-03-31' as text."], tables=["stamps"], ordered=False,
  sql="SELECT id FROM stamps WHERE ts BETWEEN '2024-03-01' AND '2024-03-31'",
  pandas="result = stamps[(stamps.ts >= '2024-03-01') & (stamps.ts <= '2024-03-31')][['id']]",
  explain="Only id 1 returns. '2024-03-31 00:00:00' and '2024-03-31 10:30:00' are greater than '2024-03-31' as text, so the last day is lost. Fix: ts >= '2024-03-01' AND ts < '2024-04-01'.",
  starter_sql="SELECT id FROM stamps WHERE ts BETWEEN '2024-03-01' AND '2024-03-31'", starter_pandas="result = ..."),
Q(id="O4-20", part="O", topic="O4", title="DISTINCT vs GROUP BY vs COUNT(DISTINCT) with NULL", level="M", prio="P1", src="ORIG", kind="predict",
  prompt="Predict the four numbers for column k of table A.", context="Different ways to count unique values treat NULL differently.", hints=["DISTINCT and GROUP BY keep one NULL row.", "COUNT(DISTINCT k) skips NULL."], tables=["a"], ordered=False,
  sql="SELECT COUNT(*) AS c_rows, (SELECT COUNT(*) FROM (SELECT DISTINCT k FROM a)) AS distinct_rows, (SELECT COUNT(*) FROM (SELECT k FROM a GROUP BY k)) AS group_rows, COUNT(DISTINCT k) AS cd FROM a",
  pandas="result = pd.DataFrame({'c_rows': [len(a)], 'distinct_rows': [len(a.k.drop_duplicates())], 'group_rows': [a.groupby('k', dropna=False).ngroups], 'cd': [a.k.nunique()]})",
  explain="5 rows. SELECT DISTINCT k returns 4 rows (1, 2, 3, NULL) and GROUP BY k also gives 4 groups, but COUNT(DISTINCT k) is 3 because it ignores NULL.",
  starter_sql="SELECT COUNT(*), ... FROM a", starter_pandas="result = ..."),
Q(id="C1-22", part="C", topic="C1", title="Confidence interval for a conversion rate", level="M", prio="P1", src="ORIG", kind="python",
  prompt="Write `ci_proportion(successes, n, z=1.96)` returning `(lo, hi)`: the normal-approximation CI for a proportion, clipped to [0, 1].", context="Report the interval, not only the rate.",
  hints=["se = sqrt(p(1-p)/n)", "Clip to 0 and 1."], func="ci_proportion", starter="import math\n\ndef ci_proportion(successes, n, z=1.96):\n    pass\n",
  ref="import math\n\ndef ci_proportion(successes, n, z=1.96):\n    p = successes / n\n    se = math.sqrt(p * (1 - p) / n)\n    return max(0.0, p - z * se), min(1.0, p + z * se)\n",
  tests="lo, hi = ci_proportion(200, 2000)\nassert abs(lo - 0.0869) < 0.001 and abs(hi - 0.1131) < 0.001\nassert ci_proportion(1, 10)[0] == 0.0\nassert ci_proportion(10, 10) == (1.0, 1.0)",
  time="O(1)", space="O(1)",
  explain="The normal approximation works when n*p and n*(1-p) are both large (rule of thumb above 10). With 1 success in 10, the lower bound goes below 0 and is clipped; use a Wilson interval there. With p = 0 or 1, the width collapses to 0, which is misleading."),
Q(id="C1-23", part="C", topic="C1", title="A/B sample size per group", level="M", prio="P1", src="ORIG", kind="python",
  prompt="Write `sample_size(p_base, mde, alpha=0.05, power=0.8)` returning the users needed PER GROUP (rounded up) to detect an absolute lift `mde` over baseline conversion `p_base` with a two-sided test.", context="Interviewers ask this before they ask about p-values.",
  hints=["n = (z_alpha/2 + z_power)^2 * (p1(1-p1) + p2(1-p2)) / (p2 - p1)^2", "statistics.NormalDist().inv_cdf gives z values."],
  func="sample_size", starter="import math\nfrom statistics import NormalDist\n\ndef sample_size(p_base, mde, alpha=0.05, power=0.8):\n    pass\n",
  ref="import math\nfrom statistics import NormalDist\n\ndef sample_size(p_base, mde, alpha=0.05, power=0.8):\n    p1, p2 = p_base, p_base + mde\n    za = NormalDist().inv_cdf(1 - alpha / 2)\n    zb = NormalDist().inv_cdf(power)\n    return math.ceil((za + zb) ** 2 * (p1 * (1 - p1) + p2 * (1 - p2)) / (p2 - p1) ** 2)\n",
  tests="n = sample_size(0.10, 0.02)\nassert 3800 <= n <= 3900\nassert sample_size(0.10, 0.01) > 3 * sample_size(0.10, 0.02)\nassert sample_size(0.10, 0.02, power=0.9) > n\nassert isinstance(n, int)",
  time="O(1)", space="O(1)",
  explain="This is the exact two-variance formula. The interview shortcut 16 x p(1-p) / mde^2 (or 2p(1-p)(za+zb)^2 / mde^2) uses the baseline variance for both groups and understates this answer by about 3 to 5% for a 10 to 15% relative lift. Halving the detectable lift roughly quadruples the sample size, because n scales with 1/mde^2. Higher power or a smaller alpha also raises n. Fix the sample size before the test starts so you do not peek."),
Q(id="C5-24", part="C", topic="C5", title="Flag outliers with the IQR rule", level="M", prio="P2", src="ORIG", kind="python",
  prompt="Write `iqr_outliers(values, k=1.5)` returning the sorted list of values below Q1 - k*IQR or above Q3 + k*IQR. Use numpy percentile (linear).", context="Outliers: detect first, decide later.",
  hints=["np.percentile(values, [25, 75])"], func="iqr_outliers", starter="import numpy as np\n\ndef iqr_outliers(values, k=1.5):\n    pass\n",
  ref="import numpy as np\n\ndef iqr_outliers(values, k=1.5):\n    q1, q3 = np.percentile(values, [25, 75])\n    iqr = q3 - q1\n    lo, hi = q1 - k * iqr, q3 + k * iqr\n    return sorted(v for v in values if v < lo or v > hi)\n",
  tests="assert iqr_outliers([1,2,3,4,5,6,7,8,9,100]) == [100]\nassert iqr_outliers([5,5,5,5]) == []\nassert iqr_outliers([-50,1,2,3,4,5,6,7,8,9]) == [-50]",
  time="O(n log n)", space="O(n)",
  explain="The rule is robust because quartiles ignore extreme values. Flagging is not removing: check whether the value is an error, a rare real event, or a different segment before you drop it. With skewed data, use a log scale first."),
Q(id="C5-25", part="C", topic="C5", title="Missing-value report", level="M", prio="P2", src="ORIG", kind="python",
  prompt="Write `missing_report(rows)` where `rows` is a list of dicts. Return a dict of column to the fraction of rows where the value is missing (None or NaN), rounded to 2 decimals.", context="The first step of every EDA.",
  hints=["NaN != NaN, so use v != v to detect it.", "Columns come from the keys of the rows."], func="missing_report", starter="def missing_report(rows):\n    pass\n",
  ref="def missing_report(rows):\n    cols = {c for r in rows for c in r}\n    n = len(rows)\n    out = {}\n    for c in cols:\n        miss = sum(1 for r in rows if r.get(c) is None or r.get(c) != r.get(c))\n        out[c] = round(miss / n, 2) if n else 0.0\n    return out\n",
  tests="nan = float('nan')\nrows = [{'a': 1, 'b': None}, {'a': nan, 'b': 2}, {'a': 3, 'b': None}, {'a': 4}]\nr = missing_report(rows)\nassert r == {'a': 0.25, 'b': 0.75}\nassert missing_report([]) == {}",
  time="O(n * c)", space="O(c)",
  explain="A missing key counts as missing. After the report, choose per column: drop, impute (median, group median, a flag column) or leave as is, and say why. High missing rates that depend on another column are a data-collection signal."),
Q(id="C7-26", part="C", topic="C7", title="Expected rolls to see a six", level="M", prio="P1", src="ORIG", kind="python",
  prompt="Write `avg_rolls_to_six(n_sim=20000, seed=7)` that simulates a fair die with `random.Random(seed)` and returns the average number of rolls until the first six.", context="Simulate, then compare with the exact answer (6).",
  hints=["random.Random(seed).randint(1, 6)", "Loop until you roll 6, count rolls, average."], func="avg_rolls_to_six", starter="import random\n\ndef avg_rolls_to_six(n_sim=20000, seed=7):\n    pass\n",
  ref="import random\n\ndef avg_rolls_to_six(n_sim=20000, seed=7):\n    rng = random.Random(seed)\n    total = 0\n    for _ in range(n_sim):\n        n = 1\n        while rng.randint(1, 6) != 6:\n            n += 1\n        total += n\n    return total / n_sim\n",
  tests="v = avg_rolls_to_six()\nassert 5.6 < v < 6.4\nassert avg_rolls_to_six() == avg_rolls_to_six()",
  time="O(n_sim * 6) expected", space="O(1)",
  explain="The number of rolls until the first success of probability 1/6 has mean 6. Simulation error shrinks like 1/sqrt(n_sim). Seed the generator so the result is reproducible."),
Q(id="C7-27", part="C", topic="C7", title="Birthday problem", level="M", prio="P1", src="ORIG", kind="python",
  prompt="Write `birthday_exact(n)` returning the probability that at least two of n people share a birthday (365 equally likely days, no leap day).", context="A famous counter-intuitive probability.",
  hints=["P(no shared) = 365/365 * 364/365 * ...", "Return 1 - that product. n > 365 gives 1.0."], func="birthday_exact", starter="def birthday_exact(n):\n    pass\n",
  ref="def birthday_exact(n):\n    if n > 365:\n        return 1.0\n    p = 1.0\n    for i in range(n):\n        p *= (365 - i) / 365\n    return 1 - p\n",
  tests="assert abs(birthday_exact(23) - 0.5073) < 0.001\nassert birthday_exact(1) == 0\nassert birthday_exact(366) == 1.0\nassert birthday_exact(70) > 0.99",
  time="O(n)", space="O(1)",
  explain="Count the complement: nobody shares. With 23 people the probability of a match is already about 50.7%, because there are 253 pairs, not 23 comparisons."),
Q(id="C7-28", part="C", topic="C7", title="Bayes: probability of disease given a positive test", level="M", prio="P1", src="ORIG", kind="python",
  prompt="Write `bayes_posterior(prevalence, sensitivity, specificity)` returning P(disease | positive test).", context="The base-rate trap.",
  hints=["P(+) = sens * prev + (1 - spec) * (1 - prev)"], func="bayes_posterior", starter="def bayes_posterior(prevalence, sensitivity, specificity):\n    pass\n",
  ref="def bayes_posterior(prevalence, sensitivity, specificity):\n    tp = sensitivity * prevalence\n    fp = (1 - specificity) * (1 - prevalence)\n    return tp / (tp + fp)\n",
  tests="assert abs(bayes_posterior(0.01, 0.95, 0.95) - 0.1610) < 0.001\nassert abs(bayes_posterior(0.5, 0.9, 0.9) - 0.9) < 1e-9\nassert bayes_posterior(0.2, 1.0, 1.0) == 1.0",
  time="O(1)", space="O(1)",
  explain="With 1% prevalence and a 95%/95% test, only about 16% of positives are real, because the 5% false positives among 99% healthy people outnumber the true positives."),
Q(id="C7-29", part="C", topic="C7", title="Conditional probability from paired data", level="M", prio="P1", src="ORIG", kind="python",
  prompt="Write `cond_prob(pairs, x, y)` where `pairs` is a list of (a, b) tuples. Return P(b == y | a == x) as a float, or None if no pair has a == x.", context="The same idea as a crosstab row percentage.",
  hints=["Count pairs with a == x, then those that also have b == y."], func="cond_prob", starter="def cond_prob(pairs, x, y):\n    pass\n",
  ref="def cond_prob(pairs, x, y):\n    given = [b for a, b in pairs if a == x]\n    if not given:\n        return None\n    return sum(1 for b in given if b == y) / len(given)\n",
  tests="pairs = [('mobile','buy'),('mobile','leave'),('mobile','leave'),('web','buy'),('web','buy')]\nassert abs(cond_prob(pairs,'mobile','buy') - 1/3) < 1e-9\nassert cond_prob(pairs,'web','buy') == 1.0\nassert cond_prob(pairs,'tv','buy') is None",
  time="O(n)", space="O(n)",
  explain="P(B|A) = count(A and B) / count(A). Do not divide by the total rows, and decide what to return when the condition never occurs."),
]

# ---- merged batch 2 (remaining syllabus questions) ----
from content2 import TABLES2, QS
TABLES.update(TABLES2)
QUESTIONS.extend(QS)

from content3 import TABLES3, QS3
TABLES.update(TABLES3)
QUESTIONS.extend(QS3)

from content4 import TABLES4, QS4
TABLES.update(TABLES4); QUESTIONS.extend(QS4)

from content5 import TABLES5, QS5, SCALE
TABLES.update(TABLES5); QUESTIONS.extend(QS5)
for _q in QUESTIONS:
    if _q['id'] in SCALE: _q['tests'] += '\n' + SCALE[_q['id']]

TOPICS["A11"] = ("A", "Large tables and indexes", 7, ["Read EXPLAIN QUERY PLAN before and after a change: SCAN vs SEARCH.", "Index equality columns first, then the range or sort column.", "Covering indexes answer a query from the index alone.", "Use bare columns in WHERE so the index is usable (sargable)."], ["A function on an indexed column disables the index.", "Every index slows writes and takes space.", "NOT IN misbehaves with NULLs; prefer NOT EXISTS."])
TOPICS["A12"] = ("A", "pandas at 100k rows", 4, ["Vectorise: np.where / np.select, merge, groupby().diff(), drop_duplicates.", "Time your code: a row-wise apply is 10 to 100 times slower.", "Filter and aggregate early, then join."], ["apply(axis=1) and iterrows are the usual interview red flags.", "Sort before diff or keep='last'.", "merge on the small side's key; check row counts after the join."])
TOPICS["D1"] = ("D", "Metric diagnosis", 4, ["Clarify definition, baseline, period first.", "Validate data, then size, segment, funnel, hypotheses.", "Decompose metrics into drivers (orders = sessions x conversion x orders per buyer)."], ["Naming a cause before data.", "Ignoring seasonality and cohort age.", "Stopping at diagnosis without an action."])
TOPICS["D2"] = ("D", "Experiment design", 4, ["Hypothesis, unit, metrics, guardrails, sample size, duration, decision rule.", "Sample ratio mismatch, peeking and novelty effect.", "No randomisation: difference-in-differences or synthetic control."], ["Stopping at the first significant day.", "Significant headline metric with a worse guardrail.", "Relative vs absolute lift confusion."])
TOPICS["D3"] = ("D", "Metrics and incrementality", 2, ["Primary metric + diagnostics + guardrails.", "Incremental = treated minus holdout.", "Cost of discounts is paid on all redeemers."], ["CTR as success metric.", "Attributed revenue without control group.", "Ignoring cannibalisation."])
TOPICS["D4"] = ("D", "Sizing and targeting", 2, ["n per arm = 16 p(1-p) / delta^2 (80% power, 5% alpha).", "Halving the detectable lift quadruples the sample.", "Target by expected incremental profit, not propensity."], ["Mixing relative and absolute lift.", "Ranking by churn probability only.", "No holdout."])
from content6 import TABLES6, QS6
TABLES.update(TABLES6); QUESTIONS.extend(QS6)
from content7 import QS7
QUESTIONS.extend(QS7)

_W=[("W1","Lists and sets",6),("W2","Strings",3),("W3","Searching",2),("W4","Dictionaries and counting",3),("W5","Pythonic code: comprehensions, lambda, map, filter",4),("W6","NumPy arrays",4),("W7","pandas: inspect and filter",5),("W8","pandas: clean and transform",5),("W9","Descriptive statistics and sampling",5),("W10","A/B testing basics",3)]
_WC={"W1":["Set = O(1) membership; Counter = counts; seen-set keeps order.","Test empty, single, duplicate and negative inputs."],"W2":["split() / join() / lower() / strip() cover most string tasks.","Counter(s) compares letter counts."],"W3":["Linear search is O(n) and needs no order.","Binary search needs sorted data and halves the window each step."],"W4":["Counter for counts, defaultdict(list) for grouping.","sorted(items, key=lambda p: (-p[1], p[0])) ranks with ties."],"W5":["Comprehension: [expr for x in xs if cond].","map/filter are lazy; wrap in list()."],"W6":["axis=0 down rows, axis=1 across columns.","Broadcasting aligns shapes from the right."],"W7":["Run info(), describe(), nunique() on any new table.","Combine filters with brackets and &."],"W8":["fillna(dict), replace(dict), to_numeric(errors='coerce'), map(dict).","apply(axis=1) only for small data."],"W9":["Population variance divides by n; sample by n - 1.","Percentiles interpolate linearly by default."],"W10":["Report rate, denominator and both absolute and relative lift.","Paired data needs a paired test."]}
for _k,_t,_n in _W:
    TOPICS[_k]=("W",_t,_n,_WC[_k],["Check the empty and one-element case first.","State your assumption when data is missing or tied."])
from content8 import TABLES8, QS8
TABLES.update(TABLES8); QUESTIONS.extend(QS8)

from content10 import TABLES10, QS10
TABLES.update(TABLES10); QUESTIONS.extend(QS10)
from content9 import QS9
QUESTIONS.extend(QS9)
TOPICS["W11"]=("W","Python concepts: classes, generators, decorators, exceptions, regex, files",11,["Class: __init__, @property, __repr__; subclass with super().","Generator: yield, lazy, one chunk in memory.","Decorator: wrapper(*args, **kwargs) + functools.wraps.","try/except/else/finally: finally always runs.","Shallow copy shares inner objects; deepcopy does not."],["Bare except hides bugs.","Mutable default arguments are shared between calls.","Regex without \\b or anchors matches inside longer text."])
TOPICS["A13"]=("A","SQL dialects: translate to SQLite",6,["Date: DATE_TRUNC, DATEDIFF, EXTRACT differ per engine; SQLite uses strftime and julianday.","Paging: LIMIT/OFFSET, TOP, OFFSET FETCH, MySQL LIMIT n, m.","STRING_AGG / GROUP_CONCAT; QUALIFY needs a subquery elsewhere.","|| vs CONCAT; ILIKE vs LIKE; SUBSTR vs SUBSTRING."],["Argument order of DATEDIFF differs.","Integer division: 5/2 is 2 in SQLite and Postgres, 2.5 in MySQL.","GROUP_CONCAT order is not guaranteed."])
TOPICS["D5"]=("D","ML theory cases",10,["Diagnose with train vs validation error: gap = variance, both low = bias.","L2 shrinks, L1 selects; scale features first.","Bagging cuts variance; boosting cuts bias.","Pick metrics from the cost of errors; fit preprocessing inside CV folds."],["Accuracy on imbalanced data.","Target encoding or scaling before the split.","Shuffled CV on time series."])
TOPICS["D6"]=("D","Analysis cases: compute, then interpret",6,["Compute the numbers first (checked), then write the so-what.","Compare like with like: rates over counts, same-week baselines.","Always end with an action and a monitor."],["Concluding from tiny samples.","Mix effects read as price effects.","Stopping at the table."])

from content11 import QS11
QUESTIONS.extend(QS11)
TOPICS["A13"]=("A",TOPICS["A13"][1],12,TOPICS["A13"][3],TOPICS["A13"][4])

from content12 import QS12
QUESTIONS.extend(QS12)
TOPICS["C8"]=("C","scikit-learn workflow (GitHub Pages version)",5,["Pipeline: scaler and model fit together, so no leakage.","train_test_split(stratify=y) keeps class ratios.","cross_val_score with an explicit KFold or StratifiedKFold.","OneHotEncoder(handle_unknown='ignore') for unseen categories."],["Fit preprocessing on training data only.","Unshuffled KFold on sorted data can hide a class.","scikit-learn runs only on the GitHub Pages site; the Claude artifact cannot host it."])

from content13 import PGREF
for _q in QUESTIONS:
    if _q['id'] in PGREF:
        _q['modes']=['sql','postgres']; _q['pg']=PGREF[_q['id']]
        _q['starter_pg']='-- Write the PostgreSQL version\nSELECT ...'

from content14 import QS14
QUESTIONS.extend(QS14)
TOPICS["D7"]=("D","Growth, pricing and launch decisions",8,["Define goal, primary metric and guardrails.","Do the arithmetic: break-even, margin, incremental volume.","Test before rolling out; judge on profit."],["Judging by orders or conversion alone.","Ignoring margin and basket effects.","No decision rule."])
TOPICS["D8"]=("D","Causal inference and advanced experiments",7,["Difference-in-differences needs parallel trends.","CUPED uses pre-experiment data to cut variance.","Network effects need cluster or switchback tests; always check SRM."],["Before-after without a control.","Peeking at results.","Treating correlation as causation."])
TOPICS["D9"]=("D","Time series and forecasting",5,["Backtest with time-based splits.","Beat a seasonal baseline first.","WAPE and bias beat MAPE for mixed volumes."],["Random train-test split.","Comparing adjacent months for seasonal data.","Point forecast with no range."])
TOPICS["D10"]=("D","Dashboards, KPIs and stakeholders",6,["Start from decisions, not metrics.","One definition per metric.","Lead with the recommendation, then impact, then uncertainty."],["Cramming every metric.","Defensive tone.","Different definitions across reports."])
TOPICS["D11"]=("D","Marketing analytics: LTV, attribution, promos",5,["LTV on contribution margin with cohort curves.","Attribution is not incrementality.","Promo profit = incremental margin minus discount on baseline orders."],["Using revenue instead of margin.","Last click as truth.","No holdout."])

from content15 import TABLES15, QS15
TABLES.update(TABLES15); QUESTIONS.extend(QS15)
TOPICS["D8"]=("D",TOPICS["D8"][1],8,TOPICS["D8"][3],TOPICS["D8"][4])
TOPICS["D9"]=("D",TOPICS["D9"][1],6,TOPICS["D9"][3],TOPICS["D9"][4])
TOPICS["D11"]=("D",TOPICS["D11"][1],6,TOPICS["D11"][3],TOPICS["D11"][4])

from content16 import QS16
QUESTIONS.extend(QS16)
TOPICS["D13"]=("D","India e-commerce and fintech cases",29,["Decompose the metric before guessing causes.","Judge by incremental profit, not revenue or orders.","Use real arithmetic: cost, benefit, break-even, payback."],["Quoting orders instead of margin.","Ignoring selection and cannibalisation.","No decision rule or test."])

from content17 import QS17
QUESTIONS.extend(QS17)
TOPICS["D12"]=("D","Behavioural (STAR) questions",15,["Use I, not we.","Quantify the result.","Pick stories with real tension."],["Vague stories.","No result.","Blaming others."])
TOPICS["D14"]=("D","LLM and RAG evaluation",10,["Separate retrieval from generation.","Calibrate any LLM judge on human labels.","Test sets must be representative."],["Judging by demos.","One aggregate score.","Tiny test sets."])
TOPICS["D15"]=("D","BI and data modelling",8,["Start from the decision.","Define the grain and metrics.","Add data checks."],["Chart-first design.","No definitions.","Ignoring refresh and quality."])

from content18 import QS18
QUESTIONS.extend(QS18)
TOPICS["C9"]=("C","ML and forecasting from scratch",10,["Split on impurity; K-means alternates assign and update.","Gradient of log-loss is mean((p-y)x).","Out-of-fold encoding avoids leakage.","Beat naive and seasonal naive first; MASE is scale-free."],["Leaky target encoding.","Contiguous folds on sorted data.","MAPE with zeros."])
TOPICS["C10"]=("C","Experiment statistics",6,["Bayesian probability of being better; non-parametric tests.","Delta method for ratio metrics.","BH for many metrics.","MDE scales with 1/sqrt(n); CUPED cuts variance."],["Peeking.","Sample ratio mismatch ignored.","Session-level ratio errors."])

from content19 import TABLES19, QS19
TABLES.update(TABLES19); QUESTIONS.extend(QS19)
TOPICS["A14"]=("A","Dirty data at 60k rows",24,["List distinct values before grouping text columns.","Normalise dates, case and whitespace first; count what parsing drops.","De-duplicate before joining.","State how NULLs are treated."],["Raw DD/MM/YYYY text sorts wrongly.","Re-loaded rows inflate counts and joins.","NOT LIKE on NULL drops rows."])

REMOVED_DUP={"C10-4","C10-7","C10-8","C10-9","C9-4","C9-5","D13-2"}
QUESTIONS[:]=[q for q in QUESTIONS if q["id"] not in REMOVED_DUP]
