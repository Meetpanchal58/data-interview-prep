from content6 import big
from content2 import SQ
N=60000; NC=7800
_b="CASE i%6 WHEN 0 THEN 'Mumbai' WHEN 1 THEN 'Delhi' WHEN 2 THEN 'Pune' WHEN 3 THEN 'Chennai' WHEN 4 THEN 'Kolkata' ELSE 'Jaipur' END"
TABLES19={
 "dirty_orders": big([("order_id","INTEGER"),("loaded_at","INTEGER"),("customer_id","INTEGER"),("city","TEXT"),("amount_raw","TEXT"),("order_date","TEXT"),("status","TEXT"),("qty","INTEGER")],N,
  f"INSERT INTO dirty_orders WITH RECURSIVE s(i) AS (SELECT 1 UNION ALL SELECT i+1 FROM s WHERE i<{N}), x AS (SELECT i, {_b} AS b, (i*37)%9000+500 AS a, DATE('2024-01-01','+'||(i%365)||' days') AS d FROM s) SELECT CASE WHEN i%50=0 THEN i-1 ELSE i END, i, CASE WHEN i%97=0 THEN NULL ELSE (i*7919)%8000+1 END, CASE WHEN i%13=0 THEN NULL WHEN i%11=0 THEN ' '||b||' ' WHEN i%7=0 THEN LOWER(b) WHEN i%5=0 THEN UPPER(b) ELSE b END, CASE WHEN i%101=0 THEN 'NA' ELSE CASE i%4 WHEN 0 THEN 'Rs '||a WHEN 1 THEN ''||a WHEN 2 THEN CASE WHEN a>=1000 THEN (a/1000)||','||printf('%03d',a%1000) ELSE ''||a END ELSE a||'.00' END END, CASE WHEN i%3=0 THEN d ELSE strftime('%d/%m/%Y',d) END, CASE (i/3)%3 WHEN 0 THEN CASE i%10 WHEN 0 THEN 'Cancelled' WHEN 1 THEN 'Returned' ELSE 'Delivered' END WHEN 1 THEN CASE i%10 WHEN 0 THEN 'cancelled' WHEN 1 THEN 'returned' ELSE 'delivered' END ELSE CASE i%10 WHEN 0 THEN 'CANCELLED ' WHEN 1 THEN 'RETURNED ' ELSE 'DELIVERED ' END END, CASE WHEN i%211=0 THEN -1 ELSE i%5+1 END FROM x",
  f"""i = np.arange(1, {N}+1)
b = pd.Series(np.array(['Mumbai','Delhi','Pune','Chennai','Kolkata','Jaipur'])[i%6])
c = b.copy()
c = c.where(i%5!=0, b.str.upper()); c = c.where(i%7!=0, b.str.lower()); c = c.where(i%11!=0, ' '+b+' '); c = c.where(i%13!=0, None)
a = (i*37)%9000+500
a_s = pd.Series(a).astype(str)
thou = (pd.Series(a//1000).astype(str) + ',' + pd.Series(a%1000).astype(str).str.zfill(3)).where(a>=1000, a_s)
raw = pd.Series(np.select([i%4==0, i%4==1, i%4==2], ['Rs '+a_s, a_s, thou], default=a_s+'.00'))
raw = raw.where(i%101!=0, 'NA')
dts = pd.Timestamp('2024-01-01') + pd.to_timedelta(i%365, unit='D')
iso = pd.Series(np.array(dts.strftime('%Y-%m-%d'))); dm = pd.Series(np.array(dts.strftime('%d/%m/%Y')))
od = iso.where(i%3==0, dm)
base = np.where(i%10==0, 0, np.where(i%10==1, 1, 2))
names = np.array([['Cancelled','Returned','Delivered'],['cancelled','returned','delivered'],['CANCELLED ','RETURNED ','DELIVERED ']])
stt = pd.Series(names[(i//3)%3, base])
cid = pd.Series(((i*7919)%8000+1).astype(float)).where(i%97!=0, np.nan)
dirty_orders = pd.DataFrame({{'order_id': np.where(i%50==0, i-1, i), 'loaded_at': i, 'customer_id': cid, 'city': c, 'amount_raw': raw, 'order_date': od, 'status': stt, 'qty': np.where(i%211==0, -1, i%5+1)}})""",
  "60,000 raw rows loaded from several systems. Columns: order_id (duplicated when a record was re-loaded: keep the row with the largest loaded_at), customer_id (NULL when unknown), city (mixed case, padded spaces, NULLs), amount_raw (text: 'Rs 1500', '1500', '1,500', '1500.00' or 'NA'), order_date (text: 'YYYY-MM-DD' or 'DD/MM/YYYY'), status (any case, trailing spaces; values cancelled / returned / delivered), qty (-1 = invalid). Dates cover 2024."),
 "dirty_customers": big([("customer_id","INTEGER"),("signup_date","TEXT"),("email","TEXT")],NC,
  f"INSERT INTO dirty_customers WITH RECURSIVE s(i) AS (SELECT 1 UNION ALL SELECT i+1 FROM s WHERE i<{NC}), x AS (SELECT i, 'user'||(CASE WHEN i%40=0 THEN i-1 ELSE i END)||'@mail.com' AS e, DATE('2023-06-01','+'||(i%400)||' days') AS d FROM s) SELECT i, CASE WHEN i%5=0 THEN strftime('%d-%m-%Y',d) ELSE d END, CASE WHEN i%23=0 THEN NULL WHEN i%17=0 THEN REPLACE(e,'@','') WHEN i%9=0 THEN UPPER(e) ELSE e END FROM x",
  f"""i = np.arange(1, {NC}+1)
n = np.where(i%40==0, i-1, i)
e = pd.Series('user'+pd.Series(n).astype(str)+'@mail.com')
e = e.where(i%9!=0, e.str.upper()); e = e.where(i%17!=0, e.str.replace('@','',regex=False)); e = e.where(i%23!=0, None)
dts = pd.Timestamp('2023-06-01') + pd.to_timedelta(i%400, unit='D')
iso = pd.Series(np.array(dts.strftime('%Y-%m-%d'))); dm = pd.Series(np.array(dts.strftime('%d-%m-%Y')))
dirty_customers = pd.DataFrame({{'customer_id': i, 'signup_date': iso.where(i%5!=0, dm), 'email': e}})""",
  "7,800 customers (ids 1 to 7800). signup_date is 'YYYY-MM-DD' or 'DD-MM-YYYY'. Emails: mixed case, some without '@', some NULL, and some customers share an email."),
 "dirty_payments": big([("payment_id","INTEGER"),("order_id","INTEGER"),("method","TEXT"),("ok","INTEGER")],N,
  f"INSERT INTO dirty_payments WITH RECURSIVE s(i) AS (SELECT 1 UNION ALL SELECT i+1 FROM s WHERE i<{N}) SELECT i, i, CASE i%4 WHEN 0 THEN 'UPI' WHEN 1 THEN 'upi' WHEN 2 THEN 'Card' ELSE 'COD' END, CASE WHEN i%17=0 THEN 0 ELSE 1 END FROM s",
  f"i = np.arange(1, {N}+1)\ndirty_payments = pd.DataFrame({{'payment_id': i, 'order_id': i, 'method': np.array(['UPI','upi','Card','COD'])[i%4], 'ok': np.where(i%17==0, 0, 1)}})",
  "One payment attempt per order_id 1..60000. method has mixed case; ok = 0 means failed. Note dirty_orders has duplicate order_ids and some order_ids with no payment."),
}
CL="WITH co AS (SELECT order_id, loaded_at, customer_id, UPPER(SUBSTR(TRIM(city),1,1))||LOWER(SUBSTR(TRIM(city),2)) AS city, CAST(NULLIF(REPLACE(REPLACE(REPLACE(REPLACE(amount_raw,'Rs ',''),',',''),'.00',''),'NA',''),'') AS INTEGER) AS amt, LOWER(TRIM(status)) AS status, CASE WHEN INSTR(order_date,'/')>0 THEN SUBSTR(order_date,7,4)||'-'||SUBSTR(order_date,4,2)||'-'||SUBSTR(order_date,1,2) ELSE order_date END AS dt, qty FROM dirty_orders), dd AS (SELECT order_id, customer_id, city, amt, status, dt, qty FROM (SELECT *, ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY loaded_at DESC) AS rn FROM co) WHERE rn=1)"
PRE="""co = dirty_orders.copy()
co['city'] = co.city.str.strip().str.title()
co['amt'] = pd.to_numeric(co.amount_raw.str.replace('Rs ', '', regex=False).str.replace(',', '', regex=False).str.replace('.00', '', regex=False).replace({'NA': None}), errors='coerce')
co['status'] = co.status.str.strip().str.lower()
co['dt'] = np.where(co.order_date.str.contains('/'), co.order_date.str[6:10] + '-' + co.order_date.str[3:5] + '-' + co.order_date.str[0:2], co.order_date)
dd = co.sort_values('loaded_at').drop_duplicates('order_id', keep='last')
"""
CLEAN="Clean the data first: city = TRIM then Title-case (NULL stays NULL); amount = strip 'Rs ', commas and '.00' then integer ('NA' becomes NULL); status = lower-case and trimmed; order date to YYYY-MM-DD (it arrives as 'YYYY-MM-DD' or 'DD/MM/YYYY'); de-duplicate by keeping the row with the largest loaded_at per order_id. "
DISC="The raw data is dirty (spellings, spaces, number and date formats, duplicate loads). You are NOT told the rules: inspect the columns you use (SELECT DISTINCT ..., sample rows), decide the cleaning yourself, keep one row per order_id (the latest load), and answer on the cleaned data. "
DISCOVER={1,4,5,17}
def A(i,title,lvl,prompt,hints,tables,sql,pd_,explain,ordered=True,prio="P1"):
    o="dirty_orders" in tables
    if i in DISCOVER: hints=["List DISTINCT values of each text column you use before trusting it.","Compare a few raw rows with what you expect: formats differ between rows.","Check row counts after each cleaning step."]
    return SQ(f"A14-{i}","A","A14",title,lvl,prio,"ORIG",(DISC if i in DISCOVER else (CLEAN if o else ""))+prompt,"Messy, realistic data: most of the work is cleaning, and each cleaning step changes the answer.",hints,tables,(CL+" " if o else "")+sql,(PRE if o else "")+pd_,explain,ordered=ordered)
QS19=[
A(1,"Orders per canonical city","E","Return `city` and `orders`: the number of raw rows per cleaned city (skip NULL cities and do NOT de-duplicate). Order by city.",["Clean city before grouping.","title() fixes case, strip() fixes spaces."],["dirty_orders"],
 "SELECT city, COUNT(*) AS orders FROM co WHERE city IS NOT NULL GROUP BY city ORDER BY city",
 "result = co.dropna(subset=['city']).groupby('city', as_index=False).size().rename(columns={'size': 'orders'}).sort_values('city').reset_index(drop=True)",
 "Without cleaning you get dozens of 'cities' (lowercase, uppercase, padded). Always list distinct values before grouping text."),
A(2,"Rows with an unparseable amount","E","Return one row with `bad_amounts`: rows (raw, no de-duplication) whose amount cannot be parsed.",["Parse first, then count NULLs."],["dirty_orders"],
 "SELECT COUNT(*) AS bad_amounts FROM co WHERE amt IS NULL",
 "result = pd.DataFrame({'bad_amounts': [int(co.amt.isna().sum())]})",
 "Count failures after cleaning so you know how much data the parsing drops. Silent NULLs make sums and averages quietly wrong."),
A(3,"Duplicate loads removed","M","Return one row with `raw_rows`, `kept_rows` and `removed` (raw minus kept) after de-duplicating by order_id.",["ROW_NUMBER() over order_id ordered by loaded_at DESC.","pandas: sort then drop_duplicates(keep='last')."],["dirty_orders"],
 "SELECT (SELECT COUNT(*) FROM co) AS raw_rows, (SELECT COUNT(*) FROM dd) AS kept_rows, (SELECT COUNT(*) FROM co) - (SELECT COUNT(*) FROM dd) AS removed",
 "result = pd.DataFrame({'raw_rows': [len(co)], 'kept_rows': [len(dd)], 'removed': [len(co) - len(dd)]})",
 "Every 50th row re-loads the previous order_id, so 1,200 rows are duplicates. Keep the latest load, not the first."),
A(4,"Monthly delivered revenue","M","Using de-duplicated rows with status 'delivered', a parsed amount and qty > 0, return `month` (YYYY-MM) and `revenue` (sum of amount). Order by month.",["Filter before aggregating.","Month = first 7 characters of the clean date."],["dirty_orders"],
 "SELECT SUBSTR(dt,1,7) AS month, SUM(amt) AS revenue FROM dd WHERE status='delivered' AND amt IS NOT NULL AND qty>0 GROUP BY SUBSTR(dt,1,7) ORDER BY month",
 "m = dd[(dd.status=='delivered') & dd.amt.notna() & (dd.qty>0)]\nresult = m.assign(month=m.dt.str[:7]).groupby('month', as_index=False).agg(revenue=('amt','sum')).sort_values('month').reset_index(drop=True)",
 "Two date formats means grouping the raw text gives wrong months ('03/2024' sorts before '2024'). Normalise, then group."),
A(5,"Status mix after cleaning","E","On de-duplicated rows return `status` and `orders`. Order by status.",["Lower-case and trim the status."],["dirty_orders"],
 "SELECT status, COUNT(*) AS orders FROM dd GROUP BY status ORDER BY status",
 "result = dd.groupby('status', as_index=False).size().rename(columns={'size': 'orders'}).sort_values('status').reset_index(drop=True)",
 "Three clean statuses emerge from nine raw spellings. Trailing spaces are invisible in a table print but split groups."),
A(6,"Customers sharing an email","M","In `dirty_customers`, treat an email as valid only if it contains '@'. Compare emails case-insensitively. Return one row with `shared_emails` (valid emails used by more than one customer) and `customers_involved` (customers using such an email).",["Group by LOWER(email).","HAVING COUNT(*) > 1, then sum the group sizes."],["dirty_customers"],
 "SELECT COUNT(*) AS shared_emails, COALESCE(SUM(n),0) AS customers_involved FROM (SELECT LOWER(email) AS e, COUNT(*) AS n FROM dirty_customers WHERE email LIKE '%@%' GROUP BY LOWER(email) HAVING COUNT(*) > 1)",
 "c = dirty_customers[dirty_customers.email.notna() & dirty_customers.email.str.contains('@', na=False)]\ng = c.assign(e=c.email.str.lower()).groupby('e').size()\ng = g[g > 1]\nresult = pd.DataFrame({'shared_emails': [len(g)], 'customers_involved': [int(g.sum())]})",
 "Duplicate customers hide behind case differences. Matching on lower(email) is the first step of identity resolution."),
A(7,"Missing and malformed emails","E","Return one row with `missing` (NULL email) and `malformed` (not NULL and no '@') from `dirty_customers`.",["NULL is not 'no @': NULL LIKE '%@%' is NULL."],["dirty_customers"],
 "SELECT SUM(email IS NULL) AS missing, SUM(email IS NOT NULL AND email NOT LIKE '%@%') AS malformed FROM dirty_customers",
 "e = dirty_customers.email\nresult = pd.DataFrame({'missing': [int(e.isna().sum())], 'malformed': [int((e.notna() & ~e.fillna('').str.contains('@')).sum())]})",
 "Report missing and malformed separately: they have different fixes. A NOT LIKE on a NULL silently drops the row."),
A(8,"Revenue by payment method (join fan-out trap)","A","Join de-duplicated orders to `dirty_payments` on order_id. For delivered orders with a parsed amount, qty > 0 and a SUCCESSFUL payment (`ok` = 1) return `method` (upper-cased) and `revenue` (sum of the order's cleaned amount; failed payments are not revenue). Order by method.",["De-duplicate BEFORE joining or revenue is double counted.","Upper-case the method."],["dirty_orders","dirty_payments"],
 "SELECT UPPER(p.method) AS method, SUM(d.amt) AS revenue FROM dd d JOIN dirty_payments p ON p.order_id = d.order_id WHERE d.status='delivered' AND d.amt IS NOT NULL AND d.qty>0 AND p.ok=1 GROUP BY UPPER(p.method) ORDER BY method",
 "m = dd[(dd.status=='delivered') & dd.amt.notna() & (dd.qty>0)].merge(dirty_payments, on='order_id')\nm = m[m.ok==1]\nresult = m.assign(method=m.method.str.upper()).groupby('method', as_index=False).agg(revenue=('amt','sum')).sort_values('method').reset_index(drop=True)",
 "Joining raw orders to payments would count each re-loaded order twice. After a join always compare the row count with what you expected."),
A(9,"Unknown-customer share by city","M","On de-duplicated rows with a non-NULL city return `city` and `unknown_customer_pct` = 100 x share of orders with NULL customer_id, rounded to 2 decimals. Order by city.",["SUM(customer_id IS NULL) / COUNT(*).","Use 100.0 to avoid integer division."],["dirty_orders"],
 "SELECT city, ROUND(100.0*SUM(customer_id IS NULL)/COUNT(*), 2) AS unknown_customer_pct FROM dd WHERE city IS NOT NULL GROUP BY city ORDER BY city",
 "m = dd[dd.city.notna()]\nresult = m.groupby('city', as_index=False).agg(unknown_customer_pct=('customer_id', lambda s: round(100.0*s.isna().sum()/len(s), 2))).sort_values('city').reset_index(drop=True)",
 "NULL ids are a data-capture problem, not a customer. Measure them per segment to see where tracking breaks."),
A(10,"Orders pointing to missing customers","M","On de-duplicated rows with non-NULL customer_id, return one row: `orphan_orders` (orders whose customer_id is not in `dirty_customers`) and `orphan_customers` (distinct such ids).",["Anti-join; NOT EXISTS is safe with NULLs.","dirty_customers has ids 1 to 7800."],["dirty_orders","dirty_customers"],
 "SELECT COUNT(*) AS orphan_orders, COUNT(DISTINCT customer_id) AS orphan_customers FROM dd WHERE customer_id IS NOT NULL AND NOT EXISTS (SELECT 1 FROM dirty_customers c WHERE c.customer_id = dd.customer_id)",
 "m = dd[dd.customer_id.notna() & ~dd.customer_id.isin(dirty_customers.customer_id)]\nresult = pd.DataFrame({'orphan_orders': [len(m)], 'orphan_customers': [int(m.customer_id.nunique())]})",
 "Referential integrity is not enforced in raw loads. Orphans silently vanish from inner joins."),
A(11,"Customers whose first order was in January","M","On de-duplicated rows with non-NULL customer_id and status not 'cancelled', return one row `jan_first_customers`: customers whose earliest order date is in 2024-01.",["MIN(date) per customer, then filter.","Date strings in YYYY-MM-DD sort correctly."],["dirty_orders"],
 "SELECT COUNT(*) AS jan_first_customers FROM (SELECT customer_id, MIN(dt) AS first_dt FROM dd WHERE customer_id IS NOT NULL AND status <> 'cancelled' GROUP BY customer_id) WHERE first_dt < '2024-02-01'",
 "m = dd[dd.customer_id.notna() & (dd.status!='cancelled')].groupby('customer_id').dt.min()\nresult = pd.DataFrame({'jan_first_customers': [int((m < '2024-02-01').sum())]})",
 "MIN on raw 'DD/MM/YYYY' text would compare days first and give nonsense. Normalise dates before any MIN, MAX or ORDER BY."),
A(12,"AVG ignores NULL","M","On de-duplicated rows with non-NULL city return `city`, `avg_parsed` (average of parsed amounts, NULLs ignored, rounded to 2) and `avg_nulls_as_zero` (NULL amounts counted as 0, rounded to 2). Order by city.",["AVG skips NULLs; COALESCE(amt,0) does not.","Round both."],["dirty_orders"],
 "SELECT city, ROUND(AVG(amt),2) AS avg_parsed, ROUND(AVG(COALESCE(amt,0)),2) AS avg_nulls_as_zero FROM dd WHERE city IS NOT NULL GROUP BY city ORDER BY city",
 "m = dd[dd.city.notna()]\nresult = m.groupby('city', as_index=False).agg(avg_parsed=('amt', lambda s: round(s.mean(), 2)), avg_nulls_as_zero=('amt', lambda s: round(s.fillna(0).mean(), 2))).sort_values('city').reset_index(drop=True)",
 "How you treat NULL changes the KPI. State the choice: 'average of known amounts' and 'average including unknowns as zero' answer different questions."),
A(13,"Cumulative monthly revenue","A","Using the same rows as the monthly revenue question (de-duplicated, delivered, parsed amount, qty > 0) return `month`, `revenue` and `cumulative` (running total). Order by month.",["SUM(revenue) OVER (ORDER BY month).","pandas: cumsum()."],["dirty_orders"],
 "SELECT month, revenue, SUM(revenue) OVER (ORDER BY month) AS cumulative FROM (SELECT SUBSTR(dt,1,7) AS month, SUM(amt) AS revenue FROM dd WHERE status='delivered' AND amt IS NOT NULL AND qty>0 GROUP BY SUBSTR(dt,1,7)) ORDER BY month",
 "m = dd[(dd.status=='delivered') & dd.amt.notna() & (dd.qty>0)]\nr = m.assign(month=m.dt.str[:7]).groupby('month', as_index=False).agg(revenue=('amt','sum')).sort_values('month').reset_index(drop=True)\nr['cumulative'] = r.revenue.cumsum()\nresult = r",
 "Aggregate to the month first, then run the window over the months."),
A(14,"Repeat customers","M","On de-duplicated rows with non-NULL customer_id and status not 'cancelled', return one row `repeat_customers`: customers with at least 2 orders.",["GROUP BY customer, HAVING COUNT(*) >= 2."],["dirty_orders"],
 "SELECT COUNT(*) AS repeat_customers FROM (SELECT customer_id FROM dd WHERE customer_id IS NOT NULL AND status <> 'cancelled' GROUP BY customer_id HAVING COUNT(*) >= 2)",
 "m = dd[dd.customer_id.notna() & (dd.status!='cancelled')].groupby('customer_id').size()\nresult = pd.DataFrame({'repeat_customers': [int((m >= 2).sum())]})",
 "Repeat rate depends on de-duplication: re-loaded rows would turn single orders into fake repeats."),
A(15,"Return rate by city","M","On de-duplicated rows with non-NULL city return `city`, `orders` and `return_rate` = returned orders / orders rounded to 4 decimals. Order by city.",["Cast to float before dividing.","status == 'returned' after cleaning."],["dirty_orders"],
 "SELECT city, COUNT(*) AS orders, ROUND(1.0*SUM(status='returned')/COUNT(*), 4) AS return_rate FROM dd WHERE city IS NOT NULL GROUP BY city ORDER BY city",
 "m = dd[dd.city.notna()]\nresult = m.groupby('city', as_index=False).agg(orders=('status','size'), return_rate=('status', lambda s: round((s=='returned').sum()/len(s), 4))).sort_values('city').reset_index(drop=True)",
 "A rate needs a stated denominator. Here: all de-duplicated orders in the city."),
A(16,"Revenue lost to invalid quantities","M","On de-duplicated delivered rows with a parsed amount return one row: `revenue_all` (sum of amount), `revenue_valid` (only qty > 0) and `excluded` (the difference).",["Conditional sum: SUM(CASE WHEN qty>0 THEN amt END)."],["dirty_orders"],
 "SELECT SUM(amt) AS revenue_all, SUM(CASE WHEN qty>0 THEN amt END) AS revenue_valid, SUM(amt) - SUM(CASE WHEN qty>0 THEN amt END) AS excluded FROM dd WHERE status='delivered' AND amt IS NOT NULL",
 "m = dd[(dd.status=='delivered') & dd.amt.notna()]\nra = m.amt.sum(); rv = m[m.qty>0].amt.sum()\nresult = pd.DataFrame({'revenue_all': [ra], 'revenue_valid': [rv], 'excluded': [ra - rv]})",
 "Quantify what each filter removes. 'We excluded bad rows' is not an answer; 'we excluded Rs X, Y%' is."),
A(17,"Three busiest days","M","On de-duplicated rows return the 3 dates with the most orders: `dt` and `orders`. Break ties by the earlier date. Order by orders desc, dt.",["ORDER BY orders DESC, dt LIMIT 3.","Both date formats must be normalised first."],["dirty_orders"],
 "SELECT dt, COUNT(*) AS orders FROM dd GROUP BY dt ORDER BY orders DESC, dt LIMIT 3",
 "result = dd.groupby('dt', as_index=False).size().rename(columns={'size': 'orders'}).sort_values(['orders','dt'], ascending=[False, True]).head(3).reset_index(drop=True)",
 "Always add a tiebreaker to LIMIT questions: many days share the same count."),
A(18,"Orders-per-customer histogram","A","On de-duplicated rows with non-NULL customer_id return `orders_per_customer` and `customers` (how many customers have exactly that many orders). Order by orders_per_customer.",["Two-level group by: per customer, then per count."],["dirty_orders"],
 "SELECT n AS orders_per_customer, COUNT(*) AS customers FROM (SELECT customer_id, COUNT(*) AS n FROM dd WHERE customer_id IS NOT NULL GROUP BY customer_id) GROUP BY n ORDER BY n",
 "n = dd[dd.customer_id.notna()].groupby('customer_id').size()\nresult = n.value_counts().rename_axis('orders_per_customer').reset_index(name='customers').sort_values('orders_per_customer').reset_index(drop=True)",
 "The shape of the distribution matters more than the mean: look at the histogram before quoting an average."),
A(19,"Payment failure rate by method","M","From `dirty_payments` return `method` (inspect the values: spelling variants of one method must be one group; show it upper-cased), `attempts` and `failure_pct` = 100 x failed (ok = 0) / attempts rounded to 2. Order by method.",["List DISTINCT method values first.","Check row counts after grouping."],["dirty_payments"],
 "SELECT UPPER(method) AS method, COUNT(*) AS attempts, ROUND(100.0*SUM(ok=0)/COUNT(*), 2) AS failure_pct FROM dirty_payments GROUP BY UPPER(method) ORDER BY method",
 "p = dirty_payments.assign(method=dirty_payments.method.str.upper())\nresult = p.groupby('method', as_index=False).agg(attempts=('ok','size'), failure_pct=('ok', lambda s: round(100.0*(s==0).sum()/len(s), 2))).sort_values('method').reset_index(drop=True)",
 "Without normalising case UPI looks like two methods with half the volume each, which hides which one is failing."),
A(20,"Customers who signed up after their first order","A","Clean `signup_date` ('DD-MM-YYYY' to YYYY-MM-DD). On de-duplicated, non-cancelled rows find each customer's first order date, and return one row `anomalies`: customers in `dirty_customers` whose signup date is later than their first order date.",["Detect the format with SUBSTR(signup_date,3,1) = '-'.","Join customers to their first order date."],["dirty_orders","dirty_customers"],
 "SELECT COUNT(*) AS anomalies FROM (SELECT c.customer_id, CASE WHEN SUBSTR(c.signup_date,3,1)='-' THEN SUBSTR(c.signup_date,7,4)||'-'||SUBSTR(c.signup_date,4,2)||'-'||SUBSTR(c.signup_date,1,2) ELSE c.signup_date END AS sd, f.first_dt FROM dirty_customers c JOIN (SELECT customer_id, MIN(dt) AS first_dt FROM dd WHERE customer_id IS NOT NULL AND status <> 'cancelled' GROUP BY customer_id) f ON f.customer_id = c.customer_id) WHERE sd > first_dt",
 "c = dirty_customers.copy()\nc['sd'] = np.where(c.signup_date.str[2] == '-', c.signup_date.str[6:10] + '-' + c.signup_date.str[3:5] + '-' + c.signup_date.str[0:2], c.signup_date)\nf = dd[dd.customer_id.notna() & (dd.status!='cancelled')].groupby('customer_id', as_index=False).agg(first_dt=('dt','min'))\nm = c.merge(f, on='customer_id')\nresult = pd.DataFrame({'anomalies': [int((m.sd > m.first_dt).sum())]})",
 "An order before the account existed means a data problem (a guest checkout later linked, or a timestamp bug). Check logical order of dates."),
A(21,"Revenue from second orders by city","A","On de-duplicated rows with non-NULL customer_id, non-NULL city, a parsed amount and status 'delivered': number each customer's orders by (dt, order_id). Return `city` and `second_order_revenue` (sum of amount of the 2nd order rows) and `customers` (how many). Order by city.",["ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY dt, order_id).","Filter rn = 2 after numbering."],["dirty_orders"],
 "SELECT city, SUM(amt) AS second_order_revenue, COUNT(*) AS customers FROM (SELECT *, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY dt, order_id) AS rn FROM dd WHERE customer_id IS NOT NULL AND city IS NOT NULL AND amt IS NOT NULL AND status='delivered') WHERE rn = 2 GROUP BY city ORDER BY city",
 "m = dd[dd.customer_id.notna() & dd.city.notna() & dd.amt.notna() & (dd.status=='delivered')].sort_values(['customer_id','dt','order_id'])\nm = m.assign(rn=m.groupby('customer_id').cumcount()+1)\nresult = m[m.rn==2].groupby('city', as_index=False).agg(second_order_revenue=('amt','sum'), customers=('amt','size')).sort_values('city').reset_index(drop=True)",
 "Filter first, then number: the filters decide which order counts as the 'second'."),
A(22,"Average days between first and second order","A","On de-duplicated rows with non-NULL customer_id and status 'delivered', number each customer's orders by (dt, order_id). For customers with at least 2 orders, return one row `avg_days_to_second` = average days between first and second order, rounded to 2.",["julianday(d2) - julianday(d1) in SQLite.","pandas: pd.to_datetime then subtract."],["dirty_orders"],
 "SELECT ROUND(AVG(julianday(b.dt) - julianday(a.dt)), 2) AS avg_days_to_second FROM (SELECT customer_id, dt, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY dt, order_id) AS rn FROM dd WHERE customer_id IS NOT NULL AND status='delivered') a JOIN (SELECT customer_id, dt, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY dt, order_id) AS rn FROM dd WHERE customer_id IS NOT NULL AND status='delivered') b ON a.customer_id = b.customer_id AND a.rn = 1 AND b.rn = 2",
 "m = dd[dd.customer_id.notna() & (dd.status=='delivered')].sort_values(['customer_id','dt','order_id'])\nm = m.assign(rn=m.groupby('customer_id').cumcount()+1)\na = m[m.rn==1][['customer_id','dt']]; b = m[m.rn==2][['customer_id','dt']]\nj = a.merge(b, on='customer_id', suffixes=('_1','_2'))\nresult = pd.DataFrame({'avg_days_to_second': [round(float((pd.to_datetime(j.dt_2) - pd.to_datetime(j.dt_1)).dt.days.mean()), 2)]})",
 "Time-to-second-order is a standard retention metric. Both orders come from the same numbered list, joined by rank."),
A(23,"Month-over-month revenue change","A","Using de-duplicated delivered rows with a parsed amount and qty > 0 return `month`, `revenue` and `change` (this month's revenue minus last month's; NULL for the first month). Order by month.",["LAG(revenue) OVER (ORDER BY month).","First month has no previous."],["dirty_orders"],
 "SELECT month, revenue, revenue - LAG(revenue) OVER (ORDER BY month) AS change FROM (SELECT SUBSTR(dt,1,7) AS month, SUM(amt) AS revenue FROM dd WHERE status='delivered' AND amt IS NOT NULL AND qty>0 GROUP BY SUBSTR(dt,1,7)) ORDER BY month",
 "m = dd[(dd.status=='delivered') & dd.amt.notna() & (dd.qty>0)]\nr = m.assign(month=m.dt.str[:7]).groupby('month', as_index=False).agg(revenue=('amt','sum')).sort_values('month').reset_index(drop=True)\nr['change'] = r.revenue.diff()\nresult = r",
 "LAG gives each row its predecessor. The first row has no previous month, so its change is NULL, not 0."),
A(24,"Top city per month","A","Using de-duplicated delivered rows with a non-NULL city, a parsed amount and qty > 0, return for each `month` the city with the highest revenue: `month`, `city`, `revenue`. Break ties by city name. Order by month.",["Aggregate by (month, city), then rank within month.","ROW_NUMBER with revenue DESC, city."],["dirty_orders"],
 "SELECT month, city, revenue FROM (SELECT SUBSTR(dt,1,7) AS month, city, SUM(amt) AS revenue, ROW_NUMBER() OVER (PARTITION BY SUBSTR(dt,1,7) ORDER BY SUM(amt) DESC, city) AS rn FROM dd WHERE status='delivered' AND amt IS NOT NULL AND qty>0 AND city IS NOT NULL GROUP BY SUBSTR(dt,1,7), city) WHERE rn = 1 ORDER BY month",
 "m = dd[(dd.status=='delivered') & dd.amt.notna() & (dd.qty>0) & dd.city.notna()]\ng = m.assign(month=m.dt.str[:7]).groupby(['month','city'], as_index=False).agg(revenue=('amt','sum'))\nresult = g.sort_values(['month','revenue','city'], ascending=[True, False, True]).groupby('month').head(1).reset_index(drop=True)",
 "Top-1 per group again, now on cleaned and filtered data. Check that the filters match the other questions so the numbers reconcile."),
]
