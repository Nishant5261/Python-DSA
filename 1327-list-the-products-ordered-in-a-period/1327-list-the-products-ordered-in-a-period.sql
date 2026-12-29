# Write your MySQL query statement below
with list as (
    select product_id,sum(unit) as unit
    from Orders
    where extract(month from order_date)=2 and extract(year from order_date)=2020
    group by product_id
    having sum(unit)>=100
)
select p.product_name,l.unit
from Products p,list l
where p.product_id=l.product_id;

-- Synced seamlessly with LeetHub Pro
-- Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
-- Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna