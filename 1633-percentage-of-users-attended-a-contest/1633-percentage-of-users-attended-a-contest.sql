# Write your MySQL query statement below
Select R.contest_id
,round(    ( count(*)/(select count(*) from Users) )*100    ,2) as percentage 
from Register R  group by R.contest_id
order by percentage desc,R.contest_id asc;