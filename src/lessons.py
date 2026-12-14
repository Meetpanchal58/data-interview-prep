L = {}
def lesson(id, t, what, how, ex, bad):
    L[id] = dict(t=t, what=what, how=how, ex=ex, bad=bad)

lesson("order","How a SQL query actually runs",
 "You write SELECT first, but the database works in a different order. Knowing the real order tells you where each condition belongs.",
 ["FROM / JOIN: build the working table by combining tables.","WHERE: drop rows (before any grouping, so you cannot use aggregates here).","GROUP BY: collapse rows into one row per group.","HAVING: drop whole groups (after aggregation, so aggregates are allowed).","SELECT: compute output columns, including window functions.","ORDER BY, then LIMIT: sort and cut."],
 "orders(customer, qty): A 2, A 3, B 1\nWHERE qty >= 2        -> A 2, A 3\nGROUP BY customer     -> A: [2,3]\nSUM(qty)              -> A = 5\nHAVING SUM(qty) > 4   -> A stays\npandas: df[df.qty>=2].groupby('customer').qty.sum() then filter the result",
 ["Using an alias or aggregate in WHERE (it does not exist yet).","Filtering in HAVING something that could be filtered earlier in WHERE (slower, and sometimes changes meaning)."])
lesson("null","NULL (and NaN): the unknown value",
 "NULL means 'unknown', not zero and not empty text. Any comparison with an unknown is unknown, and WHERE keeps only rows where the test is TRUE.",
 ["NULL = NULL is unknown, so use IS NULL / IS NOT NULL.","col <> 2 is unknown when col is NULL, so that row disappears. Add OR col IS NULL to keep it.","COALESCE(col, 0) replaces NULL with a default.","SUM, AVG, MIN, MAX and COUNT(col) ignore NULLs; COUNT(*) counts every row.","pandas: NaN plays the role of NULL. Use isna(), fillna(); NaN != NaN is True."],
 "col values: 1, 2, NULL\nWHERE col <> 2  -> 1 only (NULL row is lost)\nAVG(col)        -> (1+2)/2 = 1.5   (NULL skipped)\nAVG(COALESCE(col,0)) -> 1.0",
 ["Writing = NULL.","Forgetting that NOT IN (list containing NULL) returns nothing."])
lesson("dedupe","Finding and removing duplicates",
 "A duplicate is a row (or key) that appears more than once. Three tools: count them, keep one, or rank them.",
 ["Find: GROUP BY key HAVING COUNT(*) > 1.","Keep the smallest id: keep rows where id = (SELECT MIN(id) ... GROUP BY key).","Keep the latest / any rule: ROW_NUMBER() OVER (PARTITION BY key ORDER BY rule) and keep rn = 1.","pandas: df.duplicated(subset), df.drop_duplicates(subset, keep='first'), or sort then groupby().head(1)."],
 "id email\n1  a@x\n2  b@x\n3  a@x\nGROUP BY email HAVING COUNT(*)>1 -> a@x (2)\nkeep MIN(id) per email -> ids 1, 2",
 ["Deleting without deciding which copy to keep.","Ties in the ordering: add a second sort column so the result is deterministic."])
lesson("joins","Joins: how rows are matched",
 "A join pairs each row of the left table with every row of the right table that satisfies the ON condition.",
 ["INNER JOIN: keep only pairs that match.","LEFT JOIN: keep all left rows; if no match, right columns are NULL.","RIGHT / FULL JOIN: same idea from the right / both sides (SQLite 3.39+).","Anti-join (rows with NO match): LEFT JOIN then WHERE right.key IS NULL, or NOT EXISTS.","pandas: left.merge(right, on='k', how='inner'|'left'|'right'|'outer'); for anti-joins use indicator=True or isin()."],
 "A: k=1,2,3   B: k=2,3,3\nINNER: 2, 3, 3          (3 rows)\nLEFT : 1(NULL), 2, 3, 3  (4 rows)\nA rows with no match: k=1",
 ["Putting a right-table filter in WHERE after a LEFT JOIN: it turns the join into an inner join. Put it in ON instead.","Joining on a column that is not unique and not noticing the row count grow."])
lesson("fanout","Fan-out: when a join multiplies rows",
 "If one row on the left matches many rows on the right, the left row is repeated. Then SUM or COUNT of left-side values is inflated.",
 ["Check the grain (what one row means) of every table before joining.","Aggregate the many-side to one row per key FIRST (in a subquery or CTE).","Then join the aggregated result.","Sanity check: compare totals before and after the join."],
 "orders: order 1 has qty 5\nshipments: order 1 has 3 rows\nJOIN then SUM(qty) -> 15 (wrong)\nSUM(shipments) per order first (3), then join -> qty 5, ships 3 (right)",
 ["COUNT(*) after a join counts joined rows, not orders.","Using DISTINCT to hide the problem: it hides it only for some aggregates."])
lesson("selfjoin","Self join: a table compared with itself",
 "To compare rows of the same table (employee vs manager, row vs next row, pair of rows) join the table to itself with two aliases.",
 ["Write FROM t a JOIN t b ON <relationship>.","Employee and manager: a.manager_id = b.id.","Pairs: a.id < b.id removes self-pairs and mirror copies.","pandas: t.merge(t, left_on=..., right_on=..., suffixes=('_a','_b'))."],
 "id name mgr\n1 Ann NULL\n2 Bob 1\nJOIN ON a.mgr = b.id -> (Bob, Ann)",
 ["Forgetting aliases (column names become ambiguous).","Getting each pair twice (A,B and B,A)."])
lesson("groupby","GROUP BY, aggregates, and WHERE vs HAVING",
 "GROUP BY turns many rows into one row per group, and aggregates (COUNT, SUM, AVG, MIN, MAX) summarise each group.",
 ["Every selected column must be in GROUP BY or inside an aggregate.","WHERE filters rows before grouping; HAVING filters groups after.","Highest value per group (with ties): join back to a per-group MAX, or use RANK() = 1.","Count distinct things with COUNT(DISTINCT col).","pandas: df.groupby('k').agg(n=('x','size'), s=('x','sum'))  (use as_index=False or reset_index())."],
 "dept sal\nIT 90\nIT 70\nHR 60\nMAX per dept: IT 90, HR 60\nrows equal to their dept max -> (IT,90), (HR,60)",
 ["Using HAVING when WHERE would do.","groupby() silently drops NULL group keys in pandas unless dropna=False."])
lesson("window","Window functions: ranking within groups",
 "A window function computes a value for each row using a set of related rows, without collapsing rows like GROUP BY does.",
 ["Syntax: FUNC() OVER (PARTITION BY group ORDER BY sort).","PARTITION BY restarts the calculation for every group.","ROW_NUMBER: 1,2,3 no ties. RANK: ties share a number, then a gap (1,1,3). DENSE_RANK: ties share, no gap (1,1,2).","Top-N per group: rank in a subquery/CTE, then WHERE rank <= N outside (you cannot filter on a window function in the same SELECT).","pandas: df.groupby('g')['x'].rank(method='dense', ascending=False)."],
 "salary: 90, 90, 80\nROW_NUMBER 1 2 3\nRANK       1 1 3\nDENSE_RANK 1 1 2\n2nd highest distinct salary -> DENSE_RANK = 2 -> 80",
 ["Using WHERE on the window result in the same query.","Forgetting a tie-break in ORDER BY."])
lesson("lagrun","LAG/LEAD, running totals and rolling windows",
 "Window functions can look at neighbouring rows (LAG/LEAD) or at a sliding frame of rows (running and rolling sums/averages).",
 ["LAG(x, 1) OVER (ORDER BY t) = the value in the previous row; LEAD = next row; first row gives NULL.","Running total: SUM(x) OVER (ORDER BY t) (add PARTITION BY to restart per group).","Rolling: ROWS BETWEEN 6 PRECEDING AND CURRENT ROW = the last 7 rows.","With ORDER BY and no frame the default is RANGE, so rows with equal ORDER BY values (ties) share the same running total.","pandas: shift(1), cumsum(), rolling(7).mean()."],
 "x: 10, 20, 30, 40\nLAG       NULL,10,20,30\nrunning   10,30,60,100\nrolling 2 NULL,15,25,35",
 ["Rolling over rows when days are missing (rows are not days).","Not dropping the warm-up rows that have a partial window."])
lesson("dates","Working with dates and times",
 "Dates are stored as text in SQLite and need functions. Most bugs come from boundaries and from times of day.",
 ["Use half-open ranges: ts >= '2024-03-01' AND ts < '2024-04-01'. BETWEEN '...-01' AND '...-31' misses '2024-03-31 10:30'.","Difference in days: julianday(b) - julianday(a). Month label: strftime('%Y-%m', d) or substr(d,1,7). Add days: date(d, '-30 day').","'Previous calendar day' needs a date comparison, not just the previous row.","pandas: pd.to_datetime(col); (b - a).dt.days; col.dt.to_period('M'); a Timedelta for offsets."],
 "'2024-03-31 10:30:00' BETWEEN '2024-03-01' AND '2024-03-31'\n-> False (the time is after midnight)",
 ["Comparing strings that are not ISO format.","Off-by-one on the first or last day of a window."])
lesson("strings","String tools: LIKE, regex, split",
 "Text columns need pattern matching or splitting before they can be grouped.",
 ["LIKE 'abc%' = starts with; '%abc' = ends with; '%abc%' = contains. Wildcards: % any text, _ one character.","Part before/after a character: substr(s, instr(s,'@')+1).","Whole words only: check the start of the string OR a space before the token.","pandas: s.str.contains(regex), s.str.split(sep).explode(), s.str.extract().","SQLite has no split function: use a recursive CTE that peels one word off per step."],
 "'a b c' -> repeatedly take text before the first space\nstep 1: a  rest 'b c'\nstep 2: b  rest 'c'\nstep 3: c  rest ''",
 ["LIKE is case-insensitive in SQLite but case-sensitive in many other databases.","Forgetting that a pattern also matches inside longer words."])
lesson("case_bin","CASE WHEN: conditions, bins and conditional counts",
 "CASE WHEN works like if / elif / else inside a query. It creates buckets or makes aggregates count only some rows.",
 ["Bins: CASE WHEN x <= 5 THEN 'low' WHEN x <= 15 THEN 'mid' ELSE 'high' END, evaluated top to bottom.","Conditional count: SUM(CASE WHEN type='click' THEN 1 ELSE 0 END).","Empty categories vanish from GROUP BY. To show them, start from a list of categories and LEFT JOIN.","pandas: pd.cut(x, bins, labels), np.where(cond, a, b), np.select([c1,c2],[v1,v2], default)."],
 "x = 7 with bins <=5, <=15, else\n7 > 5 so first WHEN fails, 7 <= 15 so 'mid'",
 ["Overlapping conditions: the first true WHEN wins.","pd.cut intervals are right-inclusive by default."])
lesson("pivot","Pivot and unpivot (reshaping)",
 "Pivot turns row values into columns; unpivot (melt) turns columns into rows.",
 ["Pivot in SQL: one SUM(CASE WHEN month='Jan' THEN rev END) per output column, GROUP BY the id.","Missing combinations come out as NULL (SUM of nothing is NULL).","Unpivot in SQL: SELECT id,'store1',store1 UNION ALL SELECT id,'store2',store2 ...","pandas: df.pivot_table(index, columns, values, aggfunc) and df.melt(id_vars, var_name, value_name)."],
 "long: (1,Jan,8) (1,Feb,7)\nwide: id=1, Jan=8, Feb=7\nmelt turns it back",
 ["Forgetting to drop NULL rows after unpivoting.","Column order after pivot is alphabetical; reindex if order matters."])
lesson("cte","CTEs and recursive CTEs",
 "A CTE (WITH name AS (...)) gives a sub-result a name so the main query reads top to bottom. A recursive CTE repeats a step until nothing new appears.",
 ["WITH a AS (...), b AS (...) SELECT ... FROM a JOIN b.","Recursive form: WITH RECURSIVE t AS (anchor query UNION ALL step query that reads t).","Anchor = the starting rows (e.g. the CEO). Step = rows connected to the previous round (e.g. their reports).","It stops when the step returns no new rows. Always make sure it can stop."],
 "staff: Ann(boss) <- Ben <- Eve\nanchor: Ann level 0\nstep 1: Ben level 1\nstep 2: Eve level 2\nstep 3: nobody -> stop",
 ["Missing the stopping condition (infinite loop).","Forgetting UNION ALL (plain UNION also works but is slower)."])
lesson("pct","Percent of total, share and growth",
 "Percentages need two numbers: a part and a whole. Most mistakes are in choosing the whole.",
 ["Share of total: 100.0 * group_value / total (use 100.0 so integer division does not give 0).","Total as a subquery: (SELECT SUM(x) FROM t), or SUM(x) OVER () for all rows, or SUM(x) OVER (PARTITION BY g) per group.","Growth: (new - old) / old, with old from LAG().","Guard against dividing by zero with NULLIF(denominator, 0).","pandas: x / x.sum(), or groupby().transform('sum')."],
 "values 40, 60 -> total 100\nshares 40.0 and 60.0\ngrowth 100 -> 120 = (120-100)/100 = 20%",
 ["Integer division: 40/100 = 0 in SQL.","Dividing by the group total when the question wants the grand total."])
lesson("cohort","Retention, cohorts, funnels and DAU/MAU",
 "Product-analytics metrics all reduce to 'count distinct users' with the right time window and the right starting group.",
 ["Cohort = the group of users who started in the same period (first event month).","Retention for period k = users active k periods after start / users in the cohort.","Funnel = distinct users reaching each step; conversion = step users / first-step users.","DAU = distinct users per day; MAU = distinct users per month; stickiness = average DAU / MAU.","Always count DISTINCT users, not rows."],
 "Jan cohort: 100 users\nactive in Feb: 40 -> month-1 retention 40%\nvisit 100 -> cart 40 -> buy 10 : conversions 100%, 40%, 10%",
 ["Counting events instead of users.","Mixing the denominators of different cohorts."])
lesson("streak","Streaks, gaps and sessions",
 "To find consecutive runs, give every row a group label that stays the same inside a run and changes when the run breaks.",
 ["Gaps-and-islands trick: for consecutive dates, date - ROW_NUMBER() is constant inside a run.","Sessions: compare each event with the previous one (LAG); flag a new session when the gap exceeds the limit; a running SUM of the flags gives the session id.","Then GROUP BY user and run id to get lengths, and take MAX per user.","Remove duplicate days first so that ROW_NUMBER lines up."],
 "days 1,2,3,5,6  row numbers 1..5\nday - rn = 0,0,0,1,1 -> two runs (length 3 and 2)",
 ["Duplicate dates breaking the trick.","Treating exactly the threshold gap as a new session when the rule says 'more than'."])
lesson("division","'Did X in every period' (relational division)",
 "To find who has ALL of something, count how many distinct items each person has and compare it with the total number of items.",
 ["total = (SELECT COUNT(DISTINCT month) FROM t).","GROUP BY person HAVING COUNT(DISTINCT month) = total.","Use DISTINCT or a repeated month inflates the count.","Variants: 'at least one in each of two months' uses = 2."],
 "months: Jan, Feb, Mar (total 3)\nA bought in Jan, Feb, Mar -> 3  OK\nB bought in Jan, Mar        -> 2  no",
 ["Forgetting DISTINCT.","Defining 'every month' from the data when the business means a fixed calendar."])
lesson("asof","Time-based matching: as-of joins and overlaps",
 "Sometimes you match a row to the latest earlier row, or test whether two time ranges overlap.",
 ["As-of join: for each event, take the latest record with time <= event time. SQL: correlated subquery with ORDER BY time DESC LIMIT 1. pandas: pd.merge_asof (both sides sorted, datetimes).","Two ranges A and B overlap when A.start <= B.end AND B.start <= A.end.","Decide whether touching ends (end = next start) count as overlap."],
 "quotes at 9:00=100, 9:05=101\ntrade at 9:03 -> last quote <= 9:03 is 100\ntrade at 8:59 -> no quote -> NULL",
 ["Unsorted inputs in merge_asof.","Using < instead of <= when exact matches should count."])
lesson("median","Median and percentiles without a built-in",
 "The median is the middle value after sorting. SQLite has no MEDIAN, so you number the rows yourself.",
 ["Per group: ROW_NUMBER() OVER (PARTITION BY g ORDER BY x) as rn and COUNT(*) OVER (PARTITION BY g) as n.","Middle rows are rn = (n+1)/2 rounded down and up. Average those one or two values.","Percent rank = (rank - 1) / (n - 1): useful for 'top quartile'.","pandas: groupby().median(), quantile(0.75)."],
 "values 10,20,30,40 (n=4)\nmiddle rows: 2 and 3 -> (20+30)/2 = 25\nn=5 -> row 3 only",
 ["Using AVG instead of the middle rows.","Forgetting the even-count case."])
lesson("spine","Date spine: showing days with no data",
 "Days with no rows simply do not appear in a GROUP BY. To show them as zero you must build the full list of days first.",
 ["Make the calendar: WITH RECURSIVE d(day) AS (SELECT '2024-03-01' UNION ALL SELECT date(day,'+1 day') FROM d WHERE day < '2024-03-06').","LEFT JOIN your data onto it.","COALESCE(SUM(x), 0) turns the missing days into 0.","pandas: pd.date_range then reindex(fill_value=0)."],
 "data: Mar 1 = 100, Mar 3 = 50\ncalendar Mar 1..3 LEFT JOIN data\nMar 2 has no match -> NULL -> COALESCE -> 0",
 ["Joining in the wrong direction (data LEFT JOIN calendar).","Off-by-one in the end date."])
lesson("vector","Vectorised pandas vs row-by-row apply",
 "Vectorised operations work on a whole column at once in fast compiled code. apply(axis=1) calls Python for every row and is 10 to 100 times slower.",
 ["Arithmetic on columns: df.a * 0.8.","Conditions: np.where(cond, a, b) for two outcomes, np.select([c1, c2], [v1, v2], default=x) for several.","Group-wise value for every row: groupby().transform('sum').","Time matching: pd.merge_asof, not a loop."],
 "tier gold -> price*0.8, silver -> price*0.9, else price\nnp.select([t=='gold', t=='silver'], [p*0.8, p*0.9], default=p)",
 ["Looping with iterrows().","Chained indexing that edits a copy."])
lesson("predict","How to predict a query result on paper",
 "Interviewers hand you two small tables and ask for the output. A fixed routine avoids mistakes.",
 ["Write both tables side by side with row numbers.","For a join: list every pair that satisfies ON, key by key. Count matches per key on each side and multiply.","Add the unmatched rows for LEFT / RIGHT / FULL with NULLs.","Apply WHERE to the joined rows, then GROUP BY, then HAVING.","Finally count rows and write them in the order asked."],
 "A.k = 1,2,2   B.k = 2,2,3\nkey 2: 2 left x 2 right = 4 rows\nkey 1: no match, key 3: no match\nINNER = 4 rows, LEFT = 5 rows",
 ["Forgetting that a NULL key matches nothing.","Mixing up which table is the 'left' one."])
lesson("operators","Operator gotchas: integer division, ROUND, BETWEEN, NOT IN",
 "Small rules about types and NULLs that interviewers love.",
 ["Integer / integer = integer in SQLite (7/2 = 3). Use 7/2.0 for 3.5.","ROUND(2.5) is 3 in SQLite, but Python's round(2.5) is 2 (banker's rounding).","BETWEEN includes both ends but a timestamp with a time of day can fall outside the date you typed.","x NOT IN (1, NULL) is never true, so it returns no rows. Use NOT EXISTS or filter NULLs out.","Any arithmetic with NULL gives NULL; NULL AND FALSE is FALSE, NULL OR TRUE is TRUE."],
 "1 + NULL -> NULL\nNULL = NULL -> NULL\n5 NOT IN (1,NULL) -> NULL (row dropped)",
 ["Assuming all databases behave like SQLite.","Not noticing integer columns."])
lesson("setops","UNION, INTERSECT and EXCEPT",
 "Set operations stack or compare the results of two queries with the same columns.",
 ["UNION: combine and remove duplicates. UNION ALL: combine and keep duplicates.","INTERSECT: rows in both. EXCEPT: rows in the first but not the second.","Set operations treat NULLs as equal (unlike joins and =).","Duplicates are removed by UNION, INTERSECT and EXCEPT but not by UNION ALL."],
 "A: 1,2,2   B: 2,3\nUNION ALL 5 rows | UNION 3 | INTERSECT {2} | EXCEPT {1}",
 ["Using UNION when UNION ALL is wanted (slower and removes real duplicates)."])
lesson("counts","COUNT(*), COUNT(col), COUNT(DISTINCT col)",
 "Three counts, three different questions.",
 ["COUNT(*): number of rows.","COUNT(col): rows where col is not NULL.","COUNT(DISTINCT col): number of different non-NULL values.","After a LEFT JOIN, unmatched rows are still rows: COUNT(*) counts them, COUNT(right.col) does not.","SUM/AVG of zero rows is NULL, COUNT of zero rows is 0.","GROUP BY puts all NULLs into one group."],
 "col: 1, 1, 2, NULL\nCOUNT(*)=4  COUNT(col)=3  COUNT(DISTINCT col)=2",
 ["Expecting COUNT(col) to include NULLs.","Using COUNT(*) to count matched rows after LEFT JOIN."])
lesson("ties","Ties in ranking and running totals",
 "When values tie, the function you pick decides the numbers you get.",
 ["ROW_NUMBER never ties (arbitrary order inside a tie unless you add a tie-break).","RANK leaves gaps after a tie (1,1,3). DENSE_RANK does not (1,1,2).","A running SUM with ORDER BY but no frame uses RANGE: tied rows get the SAME total (it includes all peers).","Add ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW for row-by-row totals."],
 "values (ordered): 10, 10, 20\nrunning SUM default: 20, 20, 40\nwith ROWS frame: 10, 20, 40",
 ["Assuming a running total adds one row at a time."])

# ---------------- Python / DSA ----------------
lesson("bigo","Big-O: how fast is my solution?",
 "Big-O describes how the work grows as the input size n grows. Interviewers always ask for time and space.",
 ["O(1) constant, O(log n) halving each step, O(n) one pass, O(n log n) sorting, O(n^2) a loop inside a loop, O(2^n) all subsets.","Dictionary and set lookups are O(1) on average; list 'in' is O(n).","Sorting first costs O(n log n) but can make the rest simple.","Say it out loud: brute force first, then the improvement and why it is faster."],
 "Two Sum brute force: two loops, O(n^2)\nwith a dict: one loop + O(1) lookups, O(n)",
 ["Forgetting that slicing and 'x in list' are O(n).","Ignoring extra memory (space)."])
lesson("hashmap","Hash maps (dict / Counter / set)",
 "A dict maps a key to a value and finds it in constant time. Use it whenever you ask 'have I seen this before?' or 'how many times?'.",
 ["Count: Counter(items) or d[x] = d.get(x, 0) + 1.","Seen-before: check the dict first, then add the current item.","Group: d.setdefault(key, []).append(item); the key must describe 'same group' (for anagrams: the sorted letters).","Keys must be hashable: strings, numbers, tuples (not lists)."],
 "nums [2,7,11], target 9\nx=2: need 7, not seen -> store 2:0\nx=7: need 2, seen at 0 -> answer (0, 1)",
 ["Storing before checking (matches an element with itself).","Using a list as a key."])
lesson("prefix","Prefix sums",
 "A prefix sum p[i] is the sum of the first i numbers. Any subarray sum is a difference of two prefix sums.",
 ["p[0] = 0, p[i] = p[i-1] + nums[i-1].","sum(nums[i..j-1]) = p[j] - p[i].","Count subarrays summing to k: while scanning keep a dict of how often each prefix appeared; add count[p - k].","Start the dict with {0: 1} so subarrays beginning at index 0 count.","Works with negative numbers."],
 "nums [1,2,3], k=3\nprefix after each: 1,3,6 (plus 0 at start)\n3-3=0 seen once -> [1,2];  6-3=3 seen once -> [3]  => 2",
 ["Using a sliding window when negatives are present.","Forgetting the initial {0: 1}."])
lesson("twoptr","Two pointers",
 "Two indexes move through an array, usually from both ends, to avoid an O(n^2) double loop.",
 ["Needs a reason to discard: sorted data, or a quantity that depends on the shorter side.","Sorted pair sum: if sum too small move left up, if too big move right down.","Container problems: always move the pointer at the shorter side.","For triplets (3Sum): sort, fix one number, then two pointers on the rest; skip equal neighbours to avoid duplicates."],
 "sorted [-4,-1,-1,0,1,2], fix -1:\nL at -1, R at 2: sum 0 -> record\nthen move both inward, skipping repeated values",
 ["Duplicates in the output.","Moving the wrong pointer."])
lesson("window","Sliding window",
 "A window [L, R] slides over a sequence. Grow R to include new items; move L forward when the window breaks a rule.",
 ["State what must hold inside the window (e.g. no repeated characters).","For each R: add item R; while the rule is broken, remove item L and L += 1.","Update the best answer after the window is valid.","Store last-seen indexes to jump L directly.","Total moves of L and R is at most 2n, so O(n)."],
 "'abba': R=0 a, R=1 b, R=2 b repeats -> L moves to 2\nR=3 a: last seen at 0 < L, so L stays",
 ["Moving L backwards when an old occurrence is outside the window.","Using a window when the data has negatives and the rule is a sum."])
lesson("binsearch","Binary search",
 "Repeatedly look at the middle of a sorted range and throw away the half that cannot contain the answer: O(log n).",
 ["lo, hi = 0, n-1; while lo <= hi: mid = (lo+hi)//2.","If nums[mid] is too small, lo = mid+1; too big, hi = mid-1.","Rotated array: one half is always sorted; check if the target is inside it.","Binary search on the answer: if 'speed k works' is monotonic (works for k implies works for k+1), search k itself.","bisect_left / bisect_right give the first / last positions in sorted data."],
 "[1,3,5,7,9] find 7\nmid=5 (<7) -> right half [7,9]\nmid=7 found",
 ["Infinite loops from lo = mid instead of mid+1.","Using it on unsorted data."])
lesson("stack","Stacks and monotonic stacks",
 "A stack is last-in, first-out (a Python list with append/pop). It remembers things that are still 'open'.",
 ["Brackets: push openers; a closer must match the top; stack must be empty at the end.","Keep extra info with each item (e.g. the minimum so far) to answer in O(1).","Monotonic stack: keep indexes whose answer is unknown, in order; a bigger value pops them and resolves them.","Each element is pushed and popped once, so O(n)."],
 "temps 73,74,75\ni0: push 0\ni1: 74>73 -> pop 0, answer[0]=1; push 1\ni2: 75>74 -> pop 1, answer[1]=1",
 ["Popping from an empty stack.","Storing values when you need indexes."])
lesson("heap","Heaps (priority queues)",
 "A heap gives the smallest item in O(log n). Python's heapq is a min-heap.",
 ["heappush(h, x), heappop(h), h[0] = smallest.","Kth largest: keep a min-heap of size k; the top is the answer.","Top-K frequent: count first, then take the k largest counts.","Meeting rooms: heap of end times; reuse a room if the earliest end <= new start.","For a max-heap push negative numbers."],
 "k=2, stream 3,2,1,5\nheap [3] -> [2,3] -> push 1 pop 1 -> [2,3] -> push 5 pop 2 -> [3,5]; top 3 = 2nd largest",
 ["Heap size grows beyond k.","Comparing equal end/start incorrectly."])
lesson("intervals","Intervals",
 "Interval problems become easy after sorting by start time.",
 ["Sort by start.","Merge: if next.start <= current.end, extend current.end = max(current.end, next.end); else start a new interval.","Overlap check for two intervals: a.start <= b.end and b.start <= a.end.","Counting simultaneous intervals: heap of end times."],
 "[1,3] [2,6] [8,10]\n[1,3],[2,6] overlap -> [1,6]\n[8,10] separate",
 ["Not sorting first.","Forgetting max() when one interval contains another."])
lesson("linked","Linked lists",
 "A list of nodes, each pointing to the next. You cannot index it; you walk it.",
 ["Node = (val, next). Walk with: while node: node = node.next.","Reverse: keep prev; for each node save next, set node.next = prev, move forward.","Cycle detection: slow moves 1, fast moves 2; if they meet there is a cycle.","Merge: a dummy head node avoids special cases for the first node.","Always save node.next before changing it."],
 "1->2->3\nprev=None, cur=1: next=2, 1.next=None, prev=1, cur=2\n...\nresult 3->2->1",
 ["Losing the rest of the list by overwriting next first.","Not handling an empty list."])
lesson("tree","Trees, recursion and BFS/DFS",
 "A tree node has left and right children. Most tree problems are recursive: solve for the children, then combine.",
 ["Recursion needs a base case (empty node) and a combine step.","Depth: 1 + max(depth(left), depth(right)).","Valid BST: pass allowed (low, high) bounds down; every node must lie strictly inside them.","BFS (level order / grids / graphs): use a queue; mark nodes visited when you enqueue them.","DFS: recursion or a stack.","Topological sort (course schedule): process nodes with in-degree 0, lower neighbours' in-degree; if not all are processed there is a cycle."],
 "depth(root=3 with 9 and 20(15,7)) = 1 + max(1, 2) = 3",
 ["Missing base case.","Counting a grid cell twice because visited is marked too late."])
lesson("dp","Dynamic programming",
 "DP solves a big problem by combining answers to smaller versions of it, storing each smaller answer once.",
 ["Define what dp[i] means in words.","Write how dp[i] depends on earlier values (the recurrence).","Set the starting values (base cases).","Fill from small to large, return dp[n].","Often only the last 1 or 2 values are needed, so space is O(1)."],
 "stairs: ways(1)=1, ways(2)=2\nways(3) = ways(2)+ways(1) = 3\nways(4) = 3+2 = 5",
 ["A wrong base case.","Greedy instead of DP (coin change with [1,3,4])."])
lesson("backtrack","Subsets and backtracking",
 "Enumerate every choice: for each item you either take it or skip it.",
 ["Start with the empty set.","For each element, copy every existing subset and add the element to the copy (doubling).","Total subsets = 2^n.","General backtracking: choose, recurse, undo the choice."],
 "[] -> after 1: [], [1] -> after 2: [], [1], [2], [1,2]",
 ["Mutating a list that is shared between branches (copy it).","Forgetting the empty subset."])
lesson("pygotcha","Python gotchas interviewers ask",
 "A few language rules cause surprising bugs.",
 ["Default arguments are created once, when the function is defined. A mutable default (list, dict) is shared between calls. Use None.","Lists are passed by reference: changing them inside a function changes the caller's list.","a = b does not copy; use b.copy() or list(b).","is checks identity, == checks equality.","Sorting: sorted() returns a new list, list.sort() sorts in place and returns None."],
 "def f(x, b=[]): b.append(x); return b\nf(1) -> [1]\nf(2) -> [1, 2]   (same list!)",
 ["Using is for numbers/strings."])

# ---------------- Data science ----------------
lesson("hyp","Hypothesis tests, p-values and confidence intervals",
 "A test asks: if nothing special were happening (the null hypothesis), how surprising is my data?",
 ["Null hypothesis H0: 'no effect' (e.g. the coin is fair).","p-value = probability of data at least this extreme if H0 were true. Small p (< 0.05) means 'unlikely by chance'. It is NOT the probability that H0 is true.","Simulation way: generate many fake datasets under H0 and count how often they are as extreme as yours.","Confidence interval: a range that, over many repeats, would contain the true value in 95% of cases.","Bootstrap CI: resample your data with replacement many times, compute the statistic each time, take the 2.5th and 97.5th percentiles."],
 "55 heads in 100 flips\nsimulate 5000 fair-coin runs, count runs with |heads - 50| >= 5\n~37% of runs -> p ~ 0.37 -> not surprising",
 ["Reading p as the chance that H0 is true.","Calling a result 'significant' without effect size."])
lesson("abtest","A/B testing: z-test, sample size, multiple tests",
 "An A/B test compares two groups to see if a metric really changed.",
 ["Two-proportion z-test: pooled p = (x1+x2)/(n1+n2); SE = sqrt(p(1-p)(1/n1+1/n2)); z = (p1-p2)/SE; two-sided p from the normal distribution.","Sample size per group grows when the effect you want to detect is small: n ~ 2 * (z_alpha/2 + z_beta)^2 * p(1-p) / delta^2.","Decide sample size and metric before the test, and do not stop early when you see significance.","Testing many metrics inflates false positives: Bonferroni uses alpha/m; Benjamini-Hochberg controls the false discovery rate and is less strict."],
 "A: 200/1000 = 20%   B: 230/1000 = 23%\npooled p=21.5%, SE=0.0130, z=2.31 -> p~0.02",
 ["Peeking at results.","Treating 20 metrics as 20 independent wins."])
lesson("metrics","Classification metrics: precision, recall, F1, AUC",
 "Accuracy hides problems when one class is rare. Use the confusion matrix.",
 ["TP = predicted yes and really yes; FP = predicted yes but no; FN = predicted no but yes; TN = predicted no and no.","Precision = TP / (TP + FP): of those I flagged, how many were right?","Recall = TP / (TP + FN): of the real positives, how many did I catch?","F1 = 2TP / (2TP + FP + FN): one number balancing both.","Raising the threshold usually raises precision and lowers recall.","ROC-AUC = chance that a random positive scores higher than a random negative (0.5 = random). It uses ranking only.","Balanced accuracy = mean of recall on each class."],
 "5% fraud. Always predicting 'no fraud': accuracy 95%, recall 0%, balanced accuracy 50%",
 ["Dividing by zero when nothing is predicted positive.","Tuning the threshold on the test set."])
lesson("leak","Splitting data, cross-validation, overfitting and leakage",
 "A model must be judged on data it has never seen, and nothing from the test data may influence training.",
 ["Train fits the model, validation chooses settings, test is used once at the end.","k-fold CV: split into k folds, train on k-1, validate on 1, rotate; the spread of scores shows stability.","Overfitting: training error keeps dropping while validation error rises. Fix with simpler models, more data or regularisation.","Leakage: any information unavailable at prediction time (a feature created after the outcome, scaling with statistics from the test set).","Rule: fit scalers, imputers and encoders on TRAIN only, then apply them to test.","For time series split by time, never at random."],
 "feature 'refund_issued' is 100% correlated with 'churned' because refunds happen after churn -> leakage",
 ["Imputing with the mean of the whole dataset.","Shuffling time series."])
lesson("regress","Regression models and their metrics",
 "Regression predicts a number. Linear regression finds weights that minimise squared error.",
 ["Normal equation: w = (X^T X)^-1 X^T y (use a solver or lstsq, not an explicit inverse).","Ridge adds alpha * I to X^T X to shrink weights and reduce variance.","Logistic regression: p = sigmoid(Xw); gradient of log loss = X^T (p - y) / n; repeat w -= lr * gradient.","MAE = mean |error|; RMSE = sqrt(mean error^2) (punishes big misses); R^2 = 1 - SSE/SST (can be negative).","Assumptions of linear regression: linear relationship, independent errors, constant variance, roughly normal errors, no extreme multicollinearity."],
 "y = 2x: with x=[1,2,3] the best slope is 2\nridge alpha=1 gives slope 28/15 = 1.87 (shrunk)",
 ["Not scaling features before ridge or gradient descent.","Penalising the intercept."])
lesson("unsup","k-means and PCA",
 "Unsupervised methods find structure without labels.",
 ["k-means: pick k centres; assign each point to its nearest centre; move each centre to the mean of its points; repeat.","Results depend on the starting centres; scale features first.","PCA: centre the data, find directions of largest variance (SVD). Explained variance ratio of component i = S_i^2 / sum(S^2).","Signs of components are arbitrary."],
 "points (1,1),(1,2),(10,10),(10,11)\nstart centres (1,1),(10,10) -> assignments stay -> centres (1,1.5),(10,10.5)",
 ["Not centring data for PCA.","Empty clusters."])
lesson("prob","Probability, Bayes and simulation",
 "Probability questions are counting questions: favourable outcomes divided by all outcomes. When counting is hard, simulate.",
 ["P(A and B) = P(A) * P(B | A). Independent events multiply.","Complement trick: P(at least one) = 1 - P(none).","Expected value = sum of value * probability. Geometric: expected tries until success = 1/p.","Bayes: P(D | +) = P(+ | D) P(D) / [P(+ | D) P(D) + P(+ | no D) P(no D)]. A rare disease keeps this low even for an accurate test.","Simulation: repeat the experiment many times with a seeded random generator and average."],
 "1% sick, test 90% sensitive, 9% false positive\nP(+) = 0.9*0.01 + 0.09*0.99 = 0.0981\nP(sick | +) = 0.009 / 0.0981 = 9.2%",
 ["Ignoring the base rate.","Not seeding the simulation."])
lesson("eda","EDA, outliers, missing values and baselines",
 "Before modelling, understand the data and set a simple baseline.",
 ["Missing values: count and percent per column; decide drop, fill with median/mode, or flag.","IQR rule: Q1 - 1.5*IQR and Q3 + 1.5*IQR are fences; points outside are outliers.","Group summaries: count, mean, min, max by segment.","Baseline: predict the mean, the last value, or a moving average. A complex model must beat it.","State every denominator (cancel rate over all orders, revenue over done orders)."],
 "values 1,2,3,100: Q1=1.75, Q3=27.25 -> upper fence 65.6 -> 100 is an outlier",
 ["Removing outliers without asking whether they are real.","Comparing against no baseline."])

lesson("index","Indexes, EXPLAIN QUERY PLAN and sargable filters",
 "An index is a sorted copy of one or more columns that lets the database jump to rows instead of reading every row.",
 ["EXPLAIN QUERY PLAN <query> shows the strategy: SCAN = read every row, SEARCH ... USING INDEX = jump using an index.",
  "Index the columns in WHERE, JOIN and ORDER BY. Equality columns first, then the range or sort column.",
  "Covering index: it holds every column the query needs, so the table is never touched (USING COVERING INDEX).",
  "Sargable filter: compare the bare column to a constant (order_date >= '2023-03-01'). A function on the column (strftime, UPPER, col + 1) hides it from the index.",
  "Trade-off: every index costs disk space and slows INSERT and UPDATE. Index the hot queries only."],
 "WHERE customer_id = 4242 AND order_date >= '2023-06-01' ORDER BY order_date\nINDEX (customer_id, order_date)  -> one seek, already sorted\nINDEX (order_date, customer_id)  -> reads all orders since June",
 ["Indexing every column.","Putting the range column before the equality column.","Wrapping the indexed column in a function."])
lesson("scale","Pandas at scale: avoiding row loops",
 "At 100,000 rows the difference between a vectorised and a row-by-row solution is 100x, so interviewers watch for it.",
 ["Whole-column maths and np.where / np.select replace apply(axis=1).",
  "merge or map replaces a per-row lookup into another table.",
  "groupby().diff() / shift() / cumsum() replace loops over groups.",
  "Sort once then drop_duplicates(keep='last') replaces groupby.apply(lambda g: g.iloc[-1]).",
  "Filter early and aggregate before joining big tables to cut the data you carry."],
 "slow: df.apply(lambda r: 0.9*r.amount if r.amount>4000 else r.amount, axis=1)\nfast: np.where(df.amount>4000, 0.9*df.amount, df.amount)",
 ["Using iterrows for calculations.","apply with a lambda that does a lookup.","Forgetting to sort before diff or drop_duplicates(keep='last')."])
lesson("diagnose","Metric diagnosis: how to answer 'the metric dropped'",
 "A structured way to find why a business metric moved, in the order interviewers expect.",
 ["Clarify: relative or absolute, baseline, period, definition.","Validate the data: tracking, pipeline, bots, definition changes.","Size and time it: step or drift, versus normal weekly noise and seasonality.","Segment: device, channel, city, new vs returning, category.","Funnel: find the step that lost users. Then internal vs external hypotheses.","Quantify the impact and give an action plus a monitor."],
 "Orders = sessions x conversion x orders per buyer\nDrop of 10% = find which factor and which segment explains it",
 ["Naming a cause before looking at data.","Comparing a sale week with a normal week.","Never segmenting."])
lesson("experiment","Experiment design checklist and decision rules",
 "Every test needs a hypothesis, a unit, a primary metric, guardrails, a sample size and a decision rule fixed before it starts.",
 ["Unit of randomisation = the thing you change (user, device, store, city).","Primary metric aligned to money (profit per visitor), plus guardrails.","Sample size: n per arm = 16 p(1-p) / delta^2 for 80% power and 5% alpha.","Run full weeks; do not peek or stop at the first significant day.","Check sample ratio mismatch (the split must match the plan).","No randomisation possible: difference-in-differences or synthetic control with parallel trends."],
 "5% -> 5.5%: n = 16 x 0.0475 / 0.005^2 = 30,400 per arm",
 ["Significant headline metric, ignoring guardrails.","Mixing relative and absolute lift.","Peeking."])
lesson("incrementality","Incrementality, holdouts and uplift",
 "Only the outcomes that would not have happened without the action count as its benefit.",
 ["Holdout group = same population, no treatment. Incremental = treated rate - holdout rate.","Discount cost is paid on every redemption, including customers who would have bought anyway (cannibalisation).","Net = incremental orders x margin - cost of all discounts + other costs.","Target persuadables (positive uplift), not sure things; avoid sleeping dogs.","Check for pull-forward and long-term retention."],
 "(8% - 6%) x 50,000 = 1,000 incremental orders\n1,000 x 400 = 4,00,000 vs 4,000 x 150 = 6,00,000 -> loss",
 ["Counting every coupon order as incremental.","No holdout."])

lesson("listops","Lists, strings and sets: the everyday toolkit",
 "Most warm-up questions are solved with a loop plus one of: a set (membership), a Counter (counts), a dict (grouping) or sorting.",
 ["Membership in a set or dict is O(1); in a list it is O(n).","Counter(items) counts; most_common and sorted(key=...) rank.","Keep order with a 'seen' set plus an output list.","str methods: split(), strip(), lower(), join(); slicing s[::-1] reverses.","Always test: empty input, one element, duplicates, negatives."],
 "dedupe keep order: seen=set(); [x for x in xs if not (x in seen or seen.add(x))]",
 ["Using list.count inside a loop (O(n^2)).","Forgetting the empty-input case.","Mutating a list while looping over it."])
lesson("pythonic","Comprehensions, lambda, map and filter",
 "Python has compact forms for building and transforming collections.",
 ["List comprehension: [expr for x in xs if cond].","Dict comprehension: {k: v for k, v in pairs}.","sorted(xs, key=lambda r: (-r[1], r[0])): negate a number to sort it descending.","map(f, xs) transforms, filter(pred, xs) keeps; both are lazy, wrap in list().","zip stops at the shorter input; zip_longest pads."],
 "[x*x for x in nums if x % 2 == 0]\nsorted(rows, key=lambda r: (-r[1], r[0]))",
 ["Writing a comprehension so long it cannot be read.","Expecting map/filter to return a list.","Using a list comprehension only for side effects."])
lesson("numpyb","NumPy arrays: shape, axis, masks, broadcasting",
 "A NumPy array is a typed block of numbers; operations work on the whole array at once.",
 ["np.array(list); .shape, .dtype; reshape(rows, -1) infers one dimension.","axis=0 works down the rows (one result per column); axis=1 works across (one result per row); keepdims=True keeps the dimension.","Boolean mask: a[a > 3]; mask.sum() counts True values.","Broadcasting: shapes are aligned from the right; (n, m) with (m,) works, (n, m) with (n,) needs [:, None].","flatten() copies; ravel() returns a view when possible."],
 "a.sum(axis=1, keepdims=True)  # shape (n, 1)\na / a.sum(axis=1, keepdims=True)",
 ["Mixing up axis 0 and 1.","Modifying a view and changing the original.","Dividing by zero without a guard."])
lesson("pdbasic","pandas basics: inspect, filter, clean",
 "The routine you run on any new DataFrame before analysis.",
 ["Inspect: head(), info(), describe(), dtypes, nunique(), isna().sum().","Filter: bracketed conditions with & | ~, isin, str.contains, between.","Clean: fillna(dict), dropna(subset=), replace(dict), astype, pd.to_numeric(errors='coerce').","Lookup: Series.map(dict); row logic: apply(axis=1) only for small data.","Counts: value_counts(normalize=True), pd.crosstab for two categories."],
 "df.fillna({'age': df.age.median(), 'gender': 'Unknown'})\npd.to_numeric(s.str.replace('[₹,]', '', regex=True), errors='coerce')",
 ["Comparing with NaN (always False).","astype on text that is not clean.","Chained indexing assignments."])
lesson("descstat","Descriptive statistics: what each number means",
 "Centre, spread and position of a dataset.",
 ["Mean (sensitive to outliers) vs median (robust).","Variance = average squared distance from the mean; population divides by n, sample by n - 1.","Standard deviation = square root of variance (same units as the data).","Percentile: position in sorted data, linear interpolation by default.","z-score = (x - mean) / std; |z| > 2 or 3 is unusual.","Correlation: -1 to 1, linear association only."],
 "data 2,4,4,4,5,5,7,9: mean 5, median 4.5, pop var 4, sample std 2.14",
 ["Using n instead of n - 1 for a sample.","Calling a correlation a cause.","Reporting only the mean for skewed data."])
lesson("abbasic","A/B basics: rates, uplift and paired data",
 "Before any significance test you need the group sizes, the rates and the size of the change.",
 ["Conversion rate = conversions / users per group.","Absolute uplift = rate_B - rate_A in percentage points; relative uplift = (rate_B - rate_A) / rate_A.","Small groups give wide uncertainty: see the z-test and sample-size questions in Part C.","Paired t-test: same users measured twice; test the mean of the differences against 0.","Two independent groups: Welch t-test (unequal variance) or two-proportion z-test."],
 "A: 3/12 = 25%  B: 3/8 = 37.5%  abs +12.5 pp, rel +50% (but n is tiny)",
 ["Quoting relative lift without the base rate.","Using an unpaired test for paired data.","Ignoring sample size."])
